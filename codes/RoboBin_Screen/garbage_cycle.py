"""Waveshare RoArm-M2-S standard clamp, pyserial."""
import json, math, time
from pathlib import Path
import serial


FILE = Path(__file__).with_name('roarm_poses.json')
NAMES = {'1':'home','2':'pickup','3':'bin'}
LIMITS = [(-math.pi, math.pi),(-math.pi/2,math.pi/2),(0,math.pi),(1.08,math.pi)]

def check(p,feedback=False):
    if not isinstance(p,list) or len(p)!=4 or any(type(x) not in (float,int) or not lo-.01<=x<=hi+(.03 if feedback and hi==math.pi else .01) for x,(lo,hi) in zip(p,LIMITS)):
        raise ValueError('Invalid pose or outside M2-S clamp limits. Check model and position.')
    return [max(lo,min(hi,x)) for x,(lo,hi) in zip(p,LIMITS)]

def send(s,cmd):
    s.write((json.dumps(cmd)+'\n').encode())

def read(s,inspect=False):
    s.reset_input_buffer()
    retry=0
    end=time.monotonic()+2
    while time.monotonic()<end:
        if time.monotonic()>=retry:
            send(s,{'T':105})
            retry=time.monotonic()+.5
        try:
            d=json.loads(s.readline())
        except (ValueError,UnicodeError):
            continue
        if isinstance(d,dict) and d.get('T')==1051 and all(k in d for k in 'bset'):
            v=d.get('v')
            if type(v) not in (float,int) or not 700<=v<=1260:
                raise RuntimeError(f'Supply reading {v} (hundredths of a volt). Check external power before use.')
            s.last_voltage=v/100
            flags=[d.get('torswitch'+k) for k in 'BSEH']
            if any(f not in (0,1) for f in flags):
                raise RuntimeError('Incomplete torque status. Check firmware.')
            s.off=[name for name,f in zip(('base','shoulder','elbow','claw'),flags) if f==0]
            if s.off and not inspect:
                raise RuntimeError('Torque off: '+', '.join(s.off))
            s.last_load=d.get('torH','unknown')
            return check([d[k] for k in 'bset'],feedback=True)
    raise RuntimeError('No valid T1051 feedback. Check arm power, serial port and firmware.')

def error(a,b):
    return max(abs(x-y) for x,y in zip(a,b))

def move(s,p):
    p=check(p)
    read(s)
    send(s,dict(T=102,base=p[0],shoulder=p[1],elbow=p[2],hand=p[3],spd=180,acc=5))
    end=time.monotonic()+28
    good=0
    while time.monotonic()<end:
        time.sleep(.12)
        good=good+1 if error(read(s),p)<.055 else 0
        if good>=3:return
    raise RuntimeError('Target not reached. No further steps sent.')

def claw(s,angle):
    send(s,dict(T=101,joint=4,rad=angle,spd=180,acc=5))
    end=time.monotonic()+9
    while time.monotonic()<end:
        time.sleep(.15)
        actual=read(s)[3]
        if abs(actual-angle)<.035:
            return
    raise RuntimeError('Claw did not reach target.')

def prepare(s,data):
    pose=read(s,inspect=True)
    if not s.off:
        return True
    print('Torque OFF:', ', '.join(s.off))
    if error(pose[:3],check(data['home'])[:3])>.08:
        print('Outside Home. Use the controller to return to Home before retrying. Do not force joints.')
        return False
    print('Torque ON can move the arm or claw. Secure the arm, clear the area and keep power cutoff accessible.')
    if input('Type ENABLE to turn torque on, or Enter to cancel > ').strip()!='ENABLE':
        return False
    if error(read(s,inspect=True),pose)>.035:
        raise RuntimeError('Position changed. Recheck before enabling.')
    if s.off:
        send(s,{'T':210,'cmd':1})
        time.sleep(.6)
    read(s)
    print('All joints report torque ON.')
    return True

OPEN, CLOSED = 1.35, 3.10

def close_once(s,pickup):
    start=read(s)
    if error(start,pickup+[OPEN])>.06:
        raise RuntimeError('Expected open claw at pickup.')
    send(s,dict(T=101,joint=4,rad=CLOSED,spd=180,acc=5))
    samples=[]
    end=time.monotonic()+10
    while time.monotonic()<end:
        time.sleep(.12)
        pose=read(s)
        if error(pose[:3],pickup)>.08:
            raise RuntimeError('Arm shifted during grip.')
        angle=pose[3]
        if abs(angle-CLOSED)<.035:
            return CLOSED
        samples=(samples+[angle])[-4:]
        if len(samples)==4 and max(samples)-min(samples)<.015:
            # Stop demanding full closure when the fingers meet resistance.
            hold=min(angle+.015,CLOSED)
            send(s,dict(T=101,joint=4,rad=hold,spd=180,acc=5))
            if angle<OPEN+.10:
                raise RuntimeError('Claw blocked near open. Inspect before retrying.')
            print('Partial closure. Contact detected by position only, grip unverified.')
            time.sleep(.25)
            if error(read(s),pickup+[hold])>.06:
                raise RuntimeError('Grip changed.')
            return hold
    raise RuntimeError('Claw did not settle.')

def cycle(s,data):
    home,pickup,bin_pose=[check(data[k])[:3] for k in ('home','pickup','bin')]
    if error(read(s)[:3],home)>.08:
        print('Start at saved Home. No motion sent.')
        return
    print('1 Home - opening')
    claw(s,OPEN)
    move(s,home+[OPEN])
    print('2 Pickup - open')
    move(s,pickup+[OPEN])
    print('Closing')
    grip=close_once(s,pickup)
    print('3 Bin - holding')
    move(s,bin_pose+[grip])
    print('Releasing')
    claw(s,OPEN)
    time.sleep(.45)
    print('Returning home - open')
    move(s,home+[OPEN])
    print('Complete')
