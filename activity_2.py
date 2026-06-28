import cv2
import matplotlib.pyplot as plt

image = cv2.imread("/Users/atharva.gautam.29/Desktop/AI Python/OpenCV/Lesson_2/Walpaper.jpg")
#cv2.imshow("Idk",image)
#cv2.waitKey(0)
cropped_image = image[100:500,800:1200]
cropped_rgb = cv2.cvtColor(cropped_image,cv2.COLOR_BGR2RGB)
plt.imshow(cropped_rgb)
plt.title("Cropped Image")
plt.show()