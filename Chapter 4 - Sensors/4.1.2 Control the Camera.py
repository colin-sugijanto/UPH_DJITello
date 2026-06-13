import cv2



tello.streamon()

# this command use to enable video stream

frame_read = tello.get_frame_read()

# this command to make a variable to get the frame that will show the picture capture by Tello’s camera

while True:

    img = frame_read.frame
    cv2.imshow("drone", img)

# these commands will show the image capture by Tello’s drone to our screen device

while True:

    img = frame_read.frame
    cv2.imwrite("drone", img)

# these commands will take a screenshot of the image captured by Tello’s drone and save it to the same folder as our code’s folder.
