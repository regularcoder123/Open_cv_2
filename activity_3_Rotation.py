import cv2
import numpy as np
import matplotlib.pyplot as plt

image = cv2.imread("/Users/atharva.gautam.29/Desktop/AI Python/OpenCV/Lesson_2/Lake.avif")
rgb_image = cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
#cv2.imshow("RGB",rgb_image)
#cv2.waitKey(0)
(h,w) = image.shape[:2]
center = (w//2,h//2)
m = cv2.getRotationMatrix2D(center,45,1.0)
rotated = cv2.warpAffine(image,m,(w,h))
rotated_rgb = cv2.cvtColor(rotated,cv2.COLOR_BGR2RGB)
plt.imshow(rotated_rgb)
plt.title("Rotated Image 45 degrees")
plt.show()