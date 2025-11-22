import os 
from PIL import Image, ImageChops, ImageStat


input_folder = "D:/destop/VS/py/hello_ds/testtrainsize"   # folder with your original images
output_folder = "D:/destop/VS/py/hello_ds/testtrainsize" # folder to save resized images
target_size = (512, 512)         # target width x height in pixels

# --- Ensure output folder exists ---
os.makedirs(output_folder, exist_ok=True)

def load_image(image_path):

#doc anh tu duong dan  cho truoc va tra ve doi tuong anh 
    try:
        img = Image.open(image_path)


        return img

    except Exception as e:
        print("Error loading image:", image_path , e)
        return None

def is_image_file(file_path):
    # kiem tra dinh dang file co phai la anh khong 
    extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.gif')
    return file_path.lower().endswith(extensions)

def get_image_list(folder_path):
    # lay danh sach cac file anh trong thu muc 
    image_list = []
    if os.path.exists(folder_path) and os.path.isdir(folder_path):
#tat ca file
        filenames =  os.listdir(folder_path)
#di tung file
        for filename in filenames:
            file_path = os.path.join(folder_path, filename)
            # neu laz file va anh dung dinh dang 
            if os.path.isfile(file_path) and is_image_file(file_path):
                img = load_image(file_path)
                image_list.append(img)
    return image_list            

# --- Process each image ---
for filename in os.listdir(input_folder):
    if filename.lower().endswith((".jpg", ".jpeg", ".png", ".bmp", ".webp")):
        img_path = os.path.join(input_folder, filename)
        img = Image.open(img_path)
        print(img)
        if(target_size == img.size):
            print(f"⚠️ Skipped (already {target_size}): {filename}")
            continue
        # Resize image
        resized_img = img.resize(target_size, Image.Resampling.LANCZOS)
         
        # Save result
        output_path = os.path.join(output_folder, filename)
        resized_img.save(output_path)

        print(f"✅ Resized: {filename} → {target_size}")

def images_similar(img1, img2, tolerance=3):
    """Return True if images are visually similar within a tolerance."""
    if img1.size != img2.size:
        img2 = img2.resize(img1.size)
    diff = ImageChops.difference(img1, img2)
    stat = ImageStat.Stat(diff)
    mean_diff = sum(stat.mean) / len(stat.mean)
    return mean_diff < tolerance  # 