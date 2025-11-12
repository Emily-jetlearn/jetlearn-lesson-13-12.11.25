import cv2
import numpy as np
import time

raw_video = cv2.VideoCapture(r"C:\Users\olada\OneDrive\Desktop\Opencv\videos\video.mp4")
time.sleep(1)
count = 0
background = 0
for i in range(60):
    return_val,background = raw_video.read()
    if return_val == False:
        continue

background = np.flip(background, axis = 1)
while (raw_video.isOpened()):
    return_val, img = raw_video.read()
    if not return_val:
        break
    count = count + 1
    img = np.flip(img,axis = 1)

    # define red range in HSV
    lower_red1 = np.array([100,40,40])
    upper_red1 = np.array([100,255,255])

    #detecting red colour
    lower_red2 = np.array([155,40,40])
    upper_red2 = np.array([180,255,255])

    mask1 = cv2.inRange(hsv,lower_red1,upper_red1)
    mask2 = cv2.inRange(hsv,lower_red2,upper_red2)
    mask1 = mask2 + mask1
    red_mask = cv2.bitwise_or(mask1,mask2) 
    mask1 = cv2.morphologyEx(mask1, cv2.MORPH_OPEN, np.ones((3,3), np.uint8), iterations = 2)
    cv2.dilate(mask1,np.ones((3,3), np.uint8), iterations = 1)
    mask2 = cv2.bitwise_not(mask1)
    res1 = cv2.bitwise_and(background,background,mask=mask1)
    res2 = cv2.bitwise_and(img,img,mask=mask2)
    finalopt= cv2.add.weighted(res1,1,res2,2,0)
    cv2.imshow("invisible man",finalopt)

    if cv2.waitKey(10) == ord("q"):
        break


'''
bitwise_or operator - compares two binary numbers bit by bit.
If either bit is 1, the result is 1 otherwise the result will be 0.
Example: BitA       BitB        A or B
          0          0            0
          1          0            1
          0          1            1
          1          1            1
'''