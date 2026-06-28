import cv2
import matplotlib.pyplot as plt
image = cv2.imread("Lesson_2/Crayons.jpg")
#convert BGR to RGB
rgb_image = cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
plt.imshow(rgb_image)
plt.title("RGB Image")
plt.show()
gray_scale = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
plt.imshow(gray_scale,cmap="gray")
plt.show()


