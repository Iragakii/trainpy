from pillow3cut import *
from imgtool import *
from PIL import Image

input_dir = "D:/destop/VS/py/hello_ds/tescut"

paste_img = "D:/destop/VS/py/hello_ds/testtrainsize"
save_dir = 'D:/destop/VS/py/hello_ds/testpaste'

imgs = get_image_list(paste_img)


for img in imgs :
    paste_positions = (100, 100, 200, 200)
    img.paste(cropped_img, paste_positions)
    



for i, img in enumerate(imgs[:6]):  # take first 6
    if img is None: # lay ra het
        continue
    
    save_path = os.path.join(save_dir, f"pasted_image{i+1}.jpg")
    if ( save_path == save_path):
        print("already exist")
        break
    img.save(save_path)
    print(f"✅ Saved {save_path}")