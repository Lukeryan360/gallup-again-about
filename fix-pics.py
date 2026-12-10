from PIL import Image, ImageOps, ImageFilter
from pathlib import Path

for path in Path("assets").glob("avatar-*.png"):
    with Image.open(path) as source:
        img = ImageOps.exif_transpose(source).convert("RGB")

        img = ImageOps.fit(
            img,
            (320, 320),
            method=Image.Resampling.LANCZOS
        )

        img = img.filter(ImageFilter.UnsharpMask(
            radius=1,
            percent=80,
            threshold=3
        ))

        img.save(
            path.with_name(f"{path.stem}-optimized.png"),
            optimize=True
        )