import cv2
print("OpenCV version:", cv2.__version__)

img = cv2.imread("test.jpg")
cv2.imshow("Test Image", img)
cv2.waitKey(0)
