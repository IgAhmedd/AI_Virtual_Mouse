import cv2
import HandTrackingModule as htm
import pyautogui
import numpy as np
import time
dragging = False
prevScrollY = 0
scrollThreshold = 20

# -----------------------------
# PyAutoGUI Settings
# -----------------------------
pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0

# -----------------------------
# Camera Settings
# -----------------------------
wCam, hCam = 640, 480
frameR = 100
smoothening = 7

cap = cv2.VideoCapture(0)
cap.set(3, wCam)
cap.set(4, hCam)

# -----------------------------
# Hand Detector
# -----------------------------
detector = htm.HandDetector(maxHands=1)

# -----------------------------
# Screen Size
# -----------------------------
screenWidth, screenHeight = pyautogui.size()

# -----------------------------
# Variables
# -----------------------------
plocX, plocY = 0, 0
clocX, clocY = 0, 0

lastClick = 0
clickDelay = 0.5

lastRightClick = 0
rightClickDelay = 0.8

lastDoubleClick = 0
doubleclickDelay = 1

pTime = 0

while True:

    success, img = cap.read()

    if not success:
        break

    img = cv2.flip(img, 1)

    # Detect Hand
    img = detector.findHands(img)

    # Get Landmark List
    lmList = detector.findPosition(img)

    # Draw Control Area
    cv2.rectangle(
        img,
        (frameR, frameR),
        (wCam - frameR, hCam - frameR),
        (255, 0, 255),
        2
    )

    if len(lmList) != 0:

        fingers = detector.fingersUp()

        # Move Mouse (Only Index Finger Up)
        if len(fingers) == 5 and fingers[1] == 1 and fingers[2] == 0:

            x1, y1 = lmList[8][1], lmList[8][2]

            x3 = np.interp(
                x1,
                (frameR, wCam - frameR),
                (0, screenWidth)
            )

            y3 = np.interp(
                y1,
                (frameR, hCam - frameR),
                (0, screenHeight)
            )

            # Smooth Cursor
            clocX = plocX + (x3 - plocX) / smoothening
            clocY = plocY + (y3 - plocY) / smoothening

            pyautogui.moveTo(clocX, clocY)

            plocX, plocY = clocX, clocY

            cv2.circle(img, (x1, y1), 10, (0, 255, 0), cv2.FILLED)

        # Left Click
        length, img = detector.findDistance(4, 8, img)

        if length < 35:

            currentTime = time.time()

            if currentTime - lastClick > clickDelay:

                pyautogui.click()

                lastClick = currentTime

                cv2.putText(
                    img,
                    "CLICK",
                    (20, 50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 255, 0),
                    3
                )

                # Right Click
                LengthRight, img = detector.findDistance(8,12,img)

                if len(fingers) == 5 :

                    if LengthRight < 35:

                        currentTime = time.time()

                        if currentTime - lastRightClick > rightClickDelay:

                            pyautogui.rightClick()

                            lastRightClick = currentTime

                            cv2.putText(
                                img,
                                "RIGHT CLICK",
                                (20, 100),
                                cv2.FONT_HERSHEY_SIMPLEX,
                                1,
                                (0, 255, 0),
                                3
                            )

                # Double Click
                LengthDouble, img = detector.findDistance(4, 12, img)

                if LengthDouble < 35:

                    currentTime = time.time()

                    if currentTime - lastDoubleClick > doubleclickDelay:

                        pyautogui.doubleClick()

                        lastDoubleClick = currentTime

                        cv2.putText(
                            img,
                            "DOUBLE CLICK",
                            (20, 200),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1,
                            (0, 0, 255),
                            3
                        )

                # Drag & Drop
                lengthDrag, img = detector.findDistance(4, 8, img)

                if lengthDrag < 35 and fingers[1] == 1 and fingers[2] == 1:

                    if not dragging:
                        pyautogui.mouseDown()
                        dragging = True
                        cv2.putText(
                            img,
                            "DRAGGING",
                            (20, 250),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1,
                            (0, 255, 255),
                            3
                        )
                    else:

                        if dragging:
                            pyautogui.mouseUp()
                            dragging = False

                #-------------scroll---------------

                if len(fingers) == 5:

                # Index and Middle fingers are up
                 if fingers[1] == 1 and fingers[2] == 1 and fingers[3] == 0 and fingers[4] == 0:

                    y = lmList[8][2]

                    if prevScrollY != 0:

                        if y < prevScrollY - scrollThreshold:

        
                            pyautogui.scroll(120)
                            cv2.putText(
                                img,
                                "SCROLL UP",
                                (20, 300),
                                cv2.FONT_HERSHEY_SIMPLEX,
                                1,
                                (255, 255, 0),
                                3
                            )

                    elif y > prevScrollY + scrollThreshold:
                        pyautogui.scroll(-120)
                        cv2.putText(
                            img,
                            "SCROLL DOWN",
                            (20, 300),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1,
                            (255, 255, 0),
                            3
                        )
                        prevScrollY = y

    # FPS
    cTime = time.time()

    fps = 1 / (cTime - pTime)

    pTime = cTime

    cv2.putText(
        img,
        f"FPS : {int(fps)}",
        (20, 100),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 0, 255),
        2
    )

    cv2.imshow("AI Virtual Mouse", img)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('q') or key == 27:
        break

cap.release()
cv2.destroyAllWindows()