from PIL import Image 
from imgtool import *
import os
input_dir = "D:/destop/VS/py/hello_ds/testtrainsize"
output_dir = "D:/destop/VS/py/hello_ds/tescut"

# make sure output directory exists

os.makedirs(output_dir, exist_ok=True)

# get list of image objects
imgs = get_image_list(input_dir)

# crop region (left, upper, right, lower)
region = (100, 100, 200, 200)
for i , img in enumerate(imgs):
    if img.size[0] < region[2] or img.size[1] < region[3]:
        print(f"⚠️ Skipped (too small): Image {i+1} size {img.size}")
    
for i, img in enumerate(imgs[:6]):  # take first 6
    if img is None: # lay ra het
        continue
     #cut tat ca cac anh da lay ra
    
    cropped_img = img.crop(region)

    # build unique filename
    output_path = os.path.join(output_dir, f"cropped_{i+1}.jpg")

    if ( output_path == output_path):
        print("already exist")
        break
    # save cropped image
    cropped_img.save(output_path)
    print(f"✅ Saved {output_path}")
    cropped_img.show()

print("🎉 Done cropping 6 images!")