from PIL import Image

img = Image.open("assets/logo.png")

img.save(
    "assets/icon.ico",
    format="ICO",
    sizes=[(256,256)]
)

print("Icon created successfully")