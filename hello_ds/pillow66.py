from imgtool import *
from PIL import Image, ImageChops, ImageStat
import os

input_dir = "D:/destop/VS/py/hello_ds/testtrain"
gray_dir = "D:/destop/VS/py/hello_ds/testcolor"

imgs = get_image_list(input_dir)
grays = get_image_list(gray_dir)

def images_similar(img1, img2, tolerance=3):
    """Return True if images are visually similar within a tolerance."""
    if img1.size != img2.size:
        img2 = img2.resize(img1.size) #ep img2 ve size img1
    diff = ImageChops.difference(img1, img2) #compare
    stat = ImageStat.Stat(diff)     #chi so # pixel
    mean_diff = sum(stat.mean) / len(stat.mean)
    return mean_diff < tolerance  # smaller = more similar

for i, img in enumerate(imgs[:8]):
    if img is None:
        continue

    gray_image = img.convert("L")
    exist = False

    for z, grayi in enumerate(grays[:8]):
        if grayi is None:
            continue
        grayz = grayi.convert("L")

        if images_similar(gray_image, grayz, tolerance=1):
            print(f"Image {i+1} already exists (≈ match gray {z+1})")
            exist = True
            break

    if not exist:
        save_path = os.path.join(gray_dir, f"gray_image{i+1}.jpg")
        gray_image.save(save_path)
        print("Saved new:", save_path)
