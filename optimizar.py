from pathlib import Path
from PIL import Image

for foto in Path("img").glob("*.jpg"):
    with Image.open(foto) as im:
        formato = im.format
        copia = im.convert("RGB")
    antes = foto.stat().st_size // 1024
    copia.thumbnail((1000, 1000))
    copia.save(foto, "JPEG", quality=82, optimize=True)
    despues = foto.stat().st_size // 1024
    print(f"{foto.name}: {formato} {antes} KB -> JPEG {despues} KB")