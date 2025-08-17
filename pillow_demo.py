from PIL import Image, ImageFilter
import os

image1 = Image.open('tiger.jpg')

# rotating images
image1.rotate(90).save("roated_tiger.jpg")

# coverting to bw 
image1.convert(mode='L').save('blaced_tiger.jpg')

# blurring images
image1.filter(ImageFilter.GaussianBlur(15)).save('blurred_tiger.jpg')