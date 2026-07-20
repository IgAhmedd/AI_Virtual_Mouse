import cv2
import mediapipe as mp
import math


class HandDetector:

    def __init__(self,
                 mode=False,
                 maxHands=1,
                 detectionCon=0.5,
                 trackCon=0.5):

        self.mpHands = mp.solutions.hands

        self.hands = self.mpHands.Hands(
            static_image_mode=mode,
            max_num_hands=maxHands,
            min_detection_confidence=detectionCon,
            min_tracking_confidence=trackCon
        )

        self.mpDraw = mp.solutions.drawing_utils
        self.results = None
        self.lmList = []

    def findHands(self, img, draw=True):

        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        self.results = self.hands.process(imgRGB)

        if self.results.multi_hand_landmarks:

            for handLms in self.results.multi_hand_landmarks:

                if draw:
                    self.mpDraw.draw_landmarks(
                        img,
                        handLms,
                        self.mpHands.HAND_CONNECTIONS
                    )

        return img

    def findPosition(self, img, handNo=0, draw=True):

        self.lmList = []

        if self.results and self.results.multi_hand_landmarks:

            myHand = self.results.multi_hand_landmarks[handNo]

            h, w, c = img.shape

            for id, lm in enumerate(myHand.landmark):

                cx = int(lm.x * w)
                cy = int(lm.y * h)

                self.lmList.append([id, cx, cy])

                if draw:
                    cv2.circle(img, (cx, cy), 6, (255, 0, 255), cv2.FILLED)

        return self.lmList

    def findDistance(self, p1, p2, img, draw=True):

        if len(self.lmList) <= max(p1, p2):
            return 0, img

        x1, y1 = self.lmList[p1][1], self.lmList[p1][2]
        x2, y2 = self.lmList[p2][1], self.lmList[p2][2]

        cx = (x1 + x2) // 2
        cy = (y1 + y2) // 2

        if draw:
            cv2.line(img, (x1, y1), (x2, y2), (255, 0, 255), 3)
            cv2.circle(img, (x1, y1), 8, (255, 0, 255), cv2.FILLED)
            cv2.circle(img, (x2, y2), 8, (255, 0, 255), cv2.FILLED)
            cv2.circle(img, (cx, cy), 8, (0, 255, 0), cv2.FILLED)

        length = math.hypot(x2 - x1, y2 - y1)

        return length, img

    def fingersUp(self):

        fingers = []

        if len(self.lmList) == 0:
            return []

        # Thumb
        if self.lmList[4][1] > self.lmList[3][1]:
            fingers.append(1)
        else:
            fingers.append(0)

        # Index, Middle, Ring, Pinky
        tipIds = [8, 12, 16, 20]

        for tip in tipIds:

            if self.lmList[tip][2] < self.lmList[tip - 2][2]:
                fingers.append(1)
            else:
                fingers.append(0)

        return fingers