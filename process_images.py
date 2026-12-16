from PIL import Image, ImageEnhance
import os

SRC = "raw_images"                 
DST = "test_site/static/cards"         
os.makedirs(DST, exist_ok=True)

for name in ["1.png", "2.png", "3.png", "4.png"]:
    img = Image.open(os.path.join(SRC, name)).convert("RGB")
    img = img.resize((600, 600), Image.LANCZOS)            
    img = ImageEnhance.Color(img).enhance(0.9)             
    img = ImageEnhance.Contrast(img).enhance(1.05)        
    img = ImageEnhance.Brightness(img).enhance(1.02)       
    img.save(os.path.join(DST, name), "JPEG", quality=88)  