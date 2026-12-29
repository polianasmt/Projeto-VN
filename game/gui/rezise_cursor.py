from PIL import Image

img = Image.open("cursor.png").convert("RGBA")
img.thumbnail((36, 36), Image.Resampling.LANCZOS)
img.save("cursor.png")