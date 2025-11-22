import os
import cv2
import numpy as np
from PIL import Image

# Load image
img_path = "D:/destop/VS/py/hello_ds/testtrainsize/cafe2.jpg"
bgr = cv2.imread(img_path)
rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)

# --- STEP 1: Define color ranges (in RGB) ---
# Red/Dark red cherries (ripe)
lower_red1 = np.array([80, 10, 10])
upper_red1 = np.array([255, 100, 100])

# Yellow/Orange cherries (ripening)
lower_yellow = np.array([100, 80, 20])
upper_yellow = np.array([255, 255, 120])

# Green cherries (unripe)
lower_green = np.array([20, 60, 20])
upper_green = np.array([150, 200, 100])

# --- STEP 2: Create masks for each color ---
mask_red = cv2.inRange(rgb, lower_red1, upper_red1)
mask_yellow = cv2.inRange(rgb, lower_yellow, upper_yellow)
mask_green = cv2.inRange(rgb, lower_green, upper_green)

# --- STEP 3: Clean up masks ---
kernel = np.ones((3,3), np.uint8)  # Smaller kernel for finer details

for mask in [mask_red, mask_yellow, mask_green]:
    mask = cv2.medianBlur(mask, 5)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=1)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel, iterations=2)

# --- STEP 4: Find contours & draw boxes ---
output = rgb.copy()

def draw_cherry_boxes(mask, color, label, min_area=200, max_area=2000):
    """Draw bounding boxes around detected cherries"""
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    count = 0
    
    for c in contours:
        area = cv2.contourArea(c)
        
        # More flexible area range
        if min_area < area < max_area:
            # Get bounding rectangle
            x, y, w, h = cv2.boundingRect(c)
            
            # Make it square
            side = max(w, h)
            cx, cy = x + w // 2, y + h // 2
            x1 = max(0, int(cx - side / 2))
            y1 = max(0, int(cy - side / 2))
            x2 = min(output.shape[1] - 1, int(cx + side / 2))
            y2 = min(output.shape[0] - 1, int(cy + side / 2))
            
            # Draw square box
            cv2.rectangle(output, (x1, y1), (x2, y2), color, 2)
            
            # Optional: draw contour for debugging
            # cv2.drawContours(output, [c], -1, color, 1)
            
            count += 1
    
    return count

# Draw detections for each ripeness stage
red_count = draw_cherry_boxes(mask_red, (255, 0, 0), "Ripe", min_area=200, max_area=2000)
yellow_count = draw_cherry_boxes(mask_yellow, (255, 255, 0), "Ripening", min_area=200, max_area=2000)
green_count = draw_cherry_boxes(mask_green, (0, 255, 0), "Unripe", min_area=200, max_area=2000)

# --- STEP 5: Add text overlay with counts ---
cv2.putText(output, f"Red (Ripe): {red_count}", (10, 30), 
            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)
cv2.putText(output, f"Yellow (Ripening): {yellow_count}", (10, 60), 
            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
cv2.putText(output, f"Green (Unripe): {green_count}", (10, 90), 
            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
cv2.putText(output, f"Total: {red_count + yellow_count + green_count}", (10, 120), 
            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

# --- STEP 6: Show and save results ---
Image.fromarray(output).show()

save_path = "D:/destop/VS/py/hello_ds/testtrainsize/output_detected.jpg"
cv2.imwrite(save_path, cv2.cvtColor(output, cv2.COLOR_RGB2BGR))
print(f"✅ Saved output to: {save_path}")
print(f"📊 Detection Summary:")
print(f"   Red (Ripe): {red_count}")
print(f"   Yellow (Ripening): {yellow_count}")
print(f"   Green (Unripe): {green_count}")
print(f"   Total detected: {red_count + yellow_count + green_count}")