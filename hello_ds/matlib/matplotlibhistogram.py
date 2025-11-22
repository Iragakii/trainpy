import numpy as np
import matplotlib.pyplot as plt 
from PIL import Image 

# Load and convert image
input_folder = "D:/destop/VS/py/hello_ds/testtrainsize/cafe2.jpg"
save_path = "D:/destop/VS/py/hello_ds/testtrainsize/cafe2.png"

im = Image.open(input_folder).convert('RGB')
im.save(save_path, format='PNG') 
im.show()

# Convert to NumPy array
im_array = np.array(im)
print(im_array.shape)

# Separate RGB channels
r = im_array[:, :, 0].flatten()
g = im_array[:, :, 1].flatten()
b = im_array[:, :, 2].flatten()


# Plot histogram with different colors
plt.figure(figsize=(8, 5))
plt.hist(r, bins=128, color='red', alpha=0.5, label='Red')
plt.hist(g, bins=128, color='green', alpha=0.5, label='Green')
plt.hist(b, bins=128, color='blue', alpha=0.5, label='Blue')

plt.title("Color Histogram (RGB Channels)")
plt.xlabel("Pixel Intensity")
plt.ylabel("Frequency")
plt.legend()
plt.show()
