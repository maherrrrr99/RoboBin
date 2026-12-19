"""Offline checks. No serial devices, camera, or motors required."""
import sys
import unittest
from unittest.mock import patch, Mock

with patch.object(sys, 'argv', ['run.py','preview']):
    import run
import dashboard
from wave_stop import Wave


class Tests(unittest.TestCase):
    def test_wave(self):
        wave = Wave()
        self.assertEqual([wave.update(i*.15,(x,.5)) for i,x in enumerate(
            [.3,.31,.5,.35,.6,.3])], [False,False,False,True,False,False])

    def test_no_wave(self):
        for points in [[(.5,.4)]*8,[(.1,.5),(.3,.5),(.45,.5)],
                       [(.1,.4),(.5,.4),None,(.1,.4)]]:
            wave=Wave()
            self.assertFalse(any(wave.update(i*.2,p) for i,p in enumerate(points)))

    def test_controller(self):
        port=Mock()
        with patch.object(run,'uno',port):
            for reply,cmd,screen in [('DRIVE',b'D','moving'),('BUTTON',b'P','stopped'),
                                     ('BLOCKED',b'D','stopped'),('HOLD',b'H','stopped')]:
                if cmd==b'P':
                    dashboard.pause.set()
                port.readline.return_value=reply.encode()
                run.command(cmd!=b'H')
                port.write.assert_called_with(cmd)
                self.assertEqual(dashboard.snapshot(),screen)
            port.readline.return_value=b'DISABLED'
            with self.assertRaises(RuntimeError):
                run.command(True)

if __name__=='__main__':
    unittest.main()
