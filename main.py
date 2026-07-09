from rembg import remove
from PIL import Image

input_path = 'image.jpg'
output_path = 'image_bgcleaned.png'

inp = Image.open(input_path)
output = remove(inp)
output.save(output_path)

Image.open("image_bgcleaned.png")

# source code --> clcoding.com