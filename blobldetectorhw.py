import cv2
import numpy as np

img = cv2.imread("C:/Open CV/saved_images/circle.png", cv2.IMREAD_ANYCOLOR)
greyimg = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blurredimg = cv2.blur(greyimg,(3,3))




circle_detected = cv2.HoughCircles(blurredimg, cv2.HOUGH_GRADIENT,1,20,param1 = 125, param2 = 40, minRadius = 10, maxRadius = 100)
print(circle_detected)
circle_detected2 = np.uint16(np.around(circle_detected))
for i in circle_detected2[0,:]:
    x = i[0]
    y = i[1]
    r = i[2]
    print(i)
    circled_image2 = cv2.circle(img, (x,y), r, (0,0,255),2)
    circled_image2 = cv2.circle(img, (x,y), 1, (0,0,255), 1)
cv2.imshow("Circle detected image", circled_image2)
cv2.waitKey(0)

img2 = cv2.imread("C:/Open CV/lake.jpg", cv2.IMREAD_ANYCOLOR)
greyimg2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)
blurredimg2 = cv2.blur(greyimg2,(3,3))




circle_detected2 = cv2.HoughCircles(blurredimg2, cv2.HOUGH_GRADIENT,1,20,param1 = 30, param2 = 50, minRadius = 10, maxRadius = 50)
print(circle_detected2)
circle_detected2 = np.uint16(np.around(circle_detected2))
for i in circle_detected2[0,:]:
    x = i[0]
    y = i[1]
    r = i[2]
    print(i)
    circled_image2 = cv2.circle(img2, (x,y), r, (0,0,255),2)
    circled_image2 = cv2.circle(img2, (x,y), 1, (0,0,255), 1)
cv2.imshow("Circle detected image", circled_image2)
cv2.waitKey(0)
  







