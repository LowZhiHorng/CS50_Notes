# Introducing Pillow library for image processing
import sys
from PIL import Image

images = []

for arg in sys.argv[1:]:
    image = Image.open(arg)
    images.append(image)

# filename, save all frames, append all image after it, setting frame duration to 200ms, set to infinity loop (discrete number stands for certain time of loop)
images[0].save(
    "costumes.gif", save_all=True, append_images=[images[1]], duration=200, loop=0
)
