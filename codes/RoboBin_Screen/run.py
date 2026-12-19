import argparse, json, time
from pathlib import Path
import serial, threading, dashboard
import garbage_cycle as arm
clock=time.monotonic
root=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('mode',choices=['check','preview','run'])
parser.add_argument('--uno',default='/dev/ttyACM0')
parser.add_argument('--arm',default='/dev/ttyUSB0')
parser.add_argument('--cam',type=int,default=0)
parser.add_argument('--bottle-only',action='store_true')
parser.add_argument('--arm-only',action='store_true',help='stationary run, Arduino disconnected')
parser.add_argument('--wave',action='store_true',help='detect a wave in the litter camera feed')
a=parser.parse_args()
data=json.loads(arm.FILE.read_text())
for name in ['home','pickup','bin']:arm.check(data[name])
uno=link=None
def connect(port):
    s=serial.Serial(None,115200,timeout=.25,write_timeout=.25,exclusive=True)
    if port==a.arm:s.timeout=s.write_timeout=1
    s.dtr=s.rts=False
    s.port=port
    s.open()
    return s

previous=None
def command(go=False):
    global previous
    if uno is None:
        if a.mode!='preview':dashboard.update('HOLD')
        return 'HOLD'
    uno.reset_input_buffer()
    pending=dashboard.pause.is_set()
    if pending:dashboard.pause.clear()
    uno.write(b'P' if pending else b'D' if go else b'H')
    status=uno.readline().strip().decode('ascii')
    if status!=previous:
        print('Wheels',status,flush=True)
        previous=status
    if status=='DISABLED':
        raise RuntimeError('Uno wheels disabled for bench testing')
    allowed=['BUTTON','BLOCKED','DRIVE' if go else 'HOLD']
    if status not in allowed: raise RuntimeError('UNO did not confirm command: '+repr(status))
    if pending and status!='BUTTON':raise RuntimeError('Pause not acknowledged')
    dashboard.update(status)
    return status

class Wheels:
    # The existing Uno requires D at least every 450 ms.
    def __init__(self):
        self.lock=threading.Lock()
        self.end=threading.Event()
        self.until=0
        self.fault=None
        self.status='HOLD'
        self.worker=threading.Thread(target=self.refresh,daemon=True)
        self.worker.start()

    def refresh(self):
        while not self.end.wait(.1):
            with self.lock:
                try:
                    if dashboard.shutdown.is_set() or (self.until and clock()>=self.until):
                        command(False)
                        raise RuntimeError('Camera loop stalled. Drive stopped.')
                    self.status=command(bool(self.until))
                except Exception as e:
                    self.until=0
                    self.fault=e
                    if uno:uno.write(b'H')
                    return

    def drive(self):
        with self.lock:
            if self.fault:raise self.fault
            if not self.until:
                self.status=command(True)
                print('START requested:',self.status,flush=True)
            self.until=clock()+1.8
            return self.status

    def stop(self):
        with self.lock:
            self.until=0
            self.status=command(False)
            print('STOP confirmed:',self.status,flush=True)
            if self.fault:raise self.fault

    def close(self):
        self.end.set()
        self.worker.join()
        if uno:uno.write(b'H')

def feedback():
    q=arm.read(link,inspect=True)
    print('Voltage',link.last_voltage,'V. Torque off:',link.off,'Pose:',q)
    if link.off:raise RuntimeError('Enable torque using arm controls before running.')
    return q

def check_home():
    if arm.error(arm.read(link),data['home'][:3]+[arm.OPEN])>.08:
        raise RuntimeError('Home with open claw not confirmed')

def main():
    global uno,link
    if a.mode!='preview':
        if not a.arm_only:
            uno=connect(a.uno)
            time.sleep(3)
            uno.reset_input_buffer()
            uno.write(b'V')
            if uno.readline().strip()!=b'LIVE30':
                raise RuntimeError('Upload the RoboBin_Live Uno sketch and close Serial Monitor.')
            command()
        link=connect(a.arm)
        time.sleep(3)
        feedback()
        if a.mode=='check':return
    import cv2,torch
    from ultralytics import YOLO
    torch.set_num_threads(3)
    model=YOLO(str(root/'festival_best.pt'))
    classes=[i for i,n in model.names.items() if n=='Plastic Bottle'] if a.bottle_only else None
    if classes==[]:raise RuntimeError('Bottle label missing')
    hands=None
    if a.wave:
        from wave_stop import HandCamera
        hands=HandCamera()
    wave_until=0
    print(model.names)
    cap=cv2.VideoCapture(a.cam,cv2.CAP_V4L2)
    cap.set(cv2.CAP_PROP_BUFFERSIZE,1)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH,640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT,480)
    title='RoboBin'
    cv2.namedWindow(title)
    def stopkey(k):
        return k in (27,ord('t'),ord('T'),ord('q')) or cv2.getWindowProperty(title,cv2.WND_PROP_VISIBLE)<1
    def motion(home):
        wheels.stop()
        if wheels.status in ('BUTTON','BLOCKED'):return False
        dashboard.phase='arm'
        time.sleep(.5)
        original=arm.send
        def guarded(s,c):
            if dashboard.shutdown.is_set():raise RuntimeError('Operator exit')
            if wheels.fault:raise wheels.fault
            if wheels.status in ('BUTTON','BLOCKED') or dashboard.pause.is_set():
                raise RuntimeError('Stop input during arm motion')
            if stopkey(cv2.waitKey(2)&255):
                raise RuntimeError('Stop requested during arm motion')
            original(s,c)
        arm.send=guarded
        try:
            if home:
                q=feedback()
                arm.move(link,data['home'][:3]+[q[3]])
                arm.claw(link,arm.OPEN)
            else:
                check_home()
                arm.cycle(link,data)
            check_home()
        finally:arm.send=original
        dashboard.phase='idle'
        return True
    confirming=False
    active=False
    hits=0
    anchor=None
    clear=0
    latched=False
    last_frame=0
    last_check=0
    if a.mode=='run' or a.wave:dashboard.start()
    wheels=Wheels()
    try:
        while True:
            if dashboard.shutdown.is_set():raise RuntimeError('Operator exit')
            if wheels.fault:raise wheels.fault
            started=clock()
            ok,f=cap.read()
            if not ok:raise RuntimeError('Camera unavailable')
            if hands and hands.detect(f,clock()):
                wave_until=clock()+(10 if a.mode=="preview" else 2)
                print('Wave detected',flush=True)
                if uno:dashboard.pause.set()
            h,w=f.shape[:2]
            r=model.predict(f,imgsz=320,device='cpu',classes=classes,conf=.55,verbose=False)[0]
            boxes=r.boxes.data.tolist()
            f=r.plot()
            x1,y1,x2,y2=int(.35*w),int(.35*h),int(.65*w),int(.65*h)
            cv2.rectangle(f,(x1,y1),(x2,y2),(0,255,255),2)
            targets=[((x+u)/2,(y+v)/2,int(i)) for x,y,u,v,score,i in boxes
                     if x1<(x+u)/2<x2 and y1<(y+v)/2<y2]
            now=clock()
            fresh=now-started<1.5
            if now-last_frame>1.5 or not fresh:hits=clear=0
            last_frame=now
            if not targets and fresh:clear+=1
            else:clear=0
            if clear>=5:latched=False
            status='PREVIEW' if link is None else 'S start (moves home)'
            if hands and a.mode=='preview':
                if dashboard.pause.is_set():
                    dashboard.pause.clear()
                    wave_until=clock()+10
                dashboard.update('BUTTON' if clock()<wave_until else 'DRIVE')
            if active:
                if targets and not latched and not confirming:
                    dashboard.phase="confirm"
                    wheels.stop()
                    confirming=True
                    hits=0
                    clear=0
                    print('Stopped for target confirmation')
                if confirming and clear>=3:
                    confirming=False
                    dashboard.phase="idle"
                if now-last_check>1:
                    # Driving expires automatically if feedback stalls.
                    check_home()
                    last_check=clock()
                if not fresh:
                    raise RuntimeError('Camera too slow. Stopping.')
                status='Confirming target' if confirming else wheels.drive()
                if latched:status+=' | pickup locked'
                if len(targets)==1 and not latched and wheels.status not in ('BUTTON','BLOCKED'):
                    x,y,i=targets[0]
                    if not hits or i!=anchor[2] or (x-anchor[0])**2+(y-anchor[1])**2>625:
                        anchor=(x,y,i)
                        hits=0
                        first=clock()
                    hits+=1
                else:hits=0
            cv2.putText(f,f'{status} | T quit | hits {hits}',(5,25),0,.58,(0,255,255),2)
            if clock()<wave_until:
                cv2.putText(f,'Stop preview' if a.mode=='preview' else 'Wave detected',(5,55),0,.65,(0,220,255),2)
            cv2.imshow(title,f)
            key=cv2.waitKey(10)&255
            if stopkey(key):break
            if link and not active and fresh:
                dashboard.ready_until=clock()+1.6
            if link and not active and fresh and (key in (83,115) or (dashboard.start_request and 0<=clock()-dashboard.start_request<1.6)):
                dashboard.start_request=dashboard.ready_until=0
                if not motion(True):continue
                active=True
                if not targets:wheels.drive()
                cap.read()
            elif hits>=5 and clock()-first>=1:
                if not motion(False):
                    hits=0
                    continue
                wheels.drive()
                confirming=False
                latched=True
                hits=clear=0
                cap.read()
    finally:
        wheels.close()
        cap.release()
        if hands:hands.close()
        cv2.destroyAllWindows()
if __name__=='__main__':
    try:main()
    except KeyboardInterrupt:
        print('Exited. Check for any arm motion still in progress.')
    except Exception as exc:
        print('STOP:',exc,'An issued arm movement may finish. Check power and clearance.')
        raise SystemExit(1)
    finally:
        if uno:
            try:uno.write(b'H')
            finally:uno.close()
        if link:link.close()
