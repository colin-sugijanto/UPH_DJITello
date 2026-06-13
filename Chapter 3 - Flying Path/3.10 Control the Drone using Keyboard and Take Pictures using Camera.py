from djitellopy import Tello
import cv2
import time

tello = Tello()
tello.connect()

tello.streamon()
frame_read = tello.get_frame_read()

count = 0 #Count the number of screenshot

tello.takeoff()

while True:

    img = frame_read.frame
    cv2.imshow("drone", img)

    key = cv2.waitKey(1) & 0xff

    if key == 27: # ESC
        break
    elif key == ord('p'):
        cv2.imwrite("Screenshot " + str(count) + ".png", img)
        count += 1

    elif key == ord('w'):
        tello.move_forward(20)
    elif key == ord('s'):
        tello.move_back(20)
    elif key == ord('a'):
        tello.move_left(20)
    elif key == ord('d'):
        tello.move_right(20)
    elif key == ord('l'):
        tello.rotate_clockwise(30)
    elif key == ord('j'):
        tello.rotate_counter_clockwise(30)
    elif key == ord('i'):
        tello.move_up(50)
    elif key == ord('k'):
        tello.move_down(20)
    elif key == ord('f'):
        tello.flip_back()
        time.sleep(1)

tello.end()
tello.land()
