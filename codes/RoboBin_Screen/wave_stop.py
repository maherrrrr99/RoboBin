"""One open hand moving sideways and back requests a visitor pause."""
from pathlib import Path
import math


class Wave:
    def __init__(self):
        self.last = -10
        self.cooldown = 0
        self.anchor = None

    def update(self, now, point):
        if now < self.cooldown:
            return False
        if point is None or now-self.last > .45:
            self.anchor = None
        if point is None:
            return False
        self.last = now
        x, y = point
        if self.anchor is None or now-self.start > 1.8 or abs(y-self.anchor[1]) > .19:
            self.anchor = point
            self.start = now
            self.direction = 0
            return False
        dx = x-self.anchor[0]
        if not self.direction and abs(dx) >= .12:
            self.direction = 1 if dx > 0 else -1
            self.turn = x
        elif self.direction:
            if self.direction*(x-self.turn) > 0:
                self.turn = x
            if self.direction*(self.turn-x) >= .12 and now-self.start >= .25:
                self.cooldown = now+3
                self.anchor = None
                return True
        return False


class HandCamera:
    def __init__(self):
        import mediapipe as mp
        self.mp = mp
        vision = mp.tasks.vision
        path = Path(__file__).with_name('hand_landmarker.task')
        self.model = vision.HandLandmarker.create_from_options(
            vision.HandLandmarkerOptions(
                base_options=mp.tasks.BaseOptions(model_asset_buffer=path.read_bytes()),
                running_mode=vision.RunningMode.VIDEO, num_hands=2))
        self.wave = Wave()
        self.stamp = -1

    def detect(self, frame, now):
        import cv2
        self.stamp = max(self.stamp+1, int(now*1000))
        image = self.mp.Image(image_format=self.mp.ImageFormat.SRGB,
                              data=cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        hands = self.model.detect_for_video(image, self.stamp).hand_landmarks
        palms = []
        for hand in hands:
            def radius(i):
                return math.hypot(hand[i].x-hand[0].x, hand[i].y-hand[0].y)
            if sum(radius(i)>1.15*radius(i-2) for i in (8,12,16,20)) >= 3:
                palms.append((hand[9].x, hand[9].y))
        return self.wave.update(now, palms[0] if len(palms)==1 else None)

    def close(self):
        self.model.close()
