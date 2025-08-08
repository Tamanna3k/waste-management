import cv2
import numpy as np
img=cv2.imread(r"C:\Users\taman\OneDrive\Pictures\CARR CPY.jpeg")
cv2.imshow("Image",img)
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
cv2.imshow("Gray Image",gray)
blur=cv2.GaussianBlur(gray,(7,7),0)
cv2.imshow("Blurr",blur)
rgb=cv2.cvtColor(gray,cv2.COLOR_GRAY2BGR)
rgb=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
cv2.imshow("Original Color",rgb)
cv2.imwrite("gray.jpg",gray)

lo_gr=np.array([35,40,40])
up_gr=np.array([85,255,255])

rg=cv2.inRange(rgb,lo_gr,up_gr)

org=cv2.bitwise_and(img,img,mask=rg)
cv2.imshow("masked",org)

cv2.waitKey(0)
cv2.destroyAllWindows()