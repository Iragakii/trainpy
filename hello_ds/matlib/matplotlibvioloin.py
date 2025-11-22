import os
import cv2
import numpy as np
from PIL import Image

# Load image
img_path = "D:/destop/VS/py/hello_ds/testtrainsize/cafe6.jpg"
bgr = cv2.imread(img_path)
rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)

# --- CONFIGURATION ---
# Assuming 1 pixel = approximately 0.1mm (adjust based on your camera setup)
PIXELS_PER_MM = 10  # Change this based on your actual camera calibration
MIN_SPACING_MM = 1  # Minimum 1mm spacing between cherries
MIN_SPACING_PIXELS = MIN_SPACING_MM * PIXELS_PER_MM

# --- STEP 1: Create focus/sharpness map ---
def create_focus_mask(image, threshold=15):
    """Create mask of sharp (in-focus) regions"""
    gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
    laplacian = cv2.Laplacian(gray, cv2.CV_64F)
    laplacian = np.absolute(laplacian).astype(np.uint8)
    laplacian_blur = cv2.GaussianBlur(laplacian, (21, 21), 0)
    _, focus_mask = cv2.threshold(laplacian_blur, threshold, 255, cv2.THRESH_BINARY)
    return focus_mask

focus_mask = create_focus_mask(rgb, threshold=15)

# --- STEP 2: HSV color detection ---
hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)

# Red cherries (deep red/dark red - RIPE)
lower_red1 = np.array([0, 100, 80])
upper_red1 = np.array([10, 255, 255])
lower_red2 = np.array([165, 100, 80])
upper_red2 = np.array([180, 255, 255])

mask_red1 = cv2.inRange(hsv, lower_red1, upper_red1)
mask_red2 = cv2.inRange(hsv, lower_red2, upper_red2)
mask_red = cv2.bitwise_or(mask_red1, mask_red2)

# Yellow/Orange cherries
lower_yellow = np.array([18, 100, 100])
upper_yellow = np.array([35, 255, 255])
mask_yellow = cv2.inRange(hsv, lower_yellow, upper_yellow)

# Green cherries
lower_green = np.array([40, 50, 40])
upper_green = np.array([85, 255, 200])
mask_green = cv2.inRange(hsv, lower_green, upper_green)

# Apply focus mask
mask_red = cv2.bitwise_and(mask_red, focus_mask)
mask_yellow = cv2.bitwise_and(mask_yellow, focus_mask)
mask_green = cv2.bitwise_and(mask_green, focus_mask)

# --- STEP 3: Clean up masks ---
kernel = np.ones((3,3), np.uint8)
mask_red = cv2.morphologyEx(mask_red, cv2.MORPH_OPEN, kernel)
mask_red = cv2.morphologyEx(mask_red, cv2.MORPH_CLOSE, kernel, iterations=2)

mask_yellow = cv2.morphologyEx(mask_yellow, cv2.MORPH_OPEN, kernel)
mask_yellow = cv2.morphologyEx(mask_yellow, cv2.MORPH_CLOSE, kernel, iterations=2)

mask_green = cv2.morphologyEx(mask_green, cv2.MORPH_OPEN, kernel)
mask_green = cv2.morphologyEx(mask_green, cv2.MORPH_CLOSE, kernel, iterations=2)

# --- STEP 4: Extract boxes ---
def extract_boxes(mask, min_area=200, max_area=1500, min_size=20, max_size=45):
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    boxes = []
    
    for c in contours:
        area = cv2.contourArea(c)
        if min_area < area < max_area:
            x, y, w, h = cv2.boundingRect(c)
            
            # Make square box
            side = max(w, h)
            side = min(side, max_size)
            side = max(side, min_size)
            
            cx, cy = x + w // 2, y + h // 2
            x1 = max(0, int(cx - side / 2))
            y1 = max(0, int(cy - side / 2))
            x2 = min(rgb.shape[1] - 1, int(cx + side / 2))
            y2 = min(rgb.shape[0] - 1, int(cy + side / 2))
            
            boxes.append([x1, y1, x2, y2, cx, cy, area])  # Include center and area
    
    return boxes

# --- STEP 5: Calculate distance between box borders ---
def calculate_min_border_distance(box1, box2):
    """Calculate minimum distance between box borders"""
    x1_1, y1_1, x2_1, y2_1 = box1[:4]
    x1_2, y1_2, x2_2, y2_2 = box2[:4]
    
    # Horizontal distance
    if x2_1 < x1_2:
        dx = x1_2 - x2_1
    elif x2_2 < x1_1:
        dx = x1_1 - x2_2
    else:
        dx = 0
    
    # Vertical distance
    if y2_1 < y1_2:
        dy = y1_2 - y2_1
    elif y2_2 < y1_1:
        dy = y1_1 - y2_2
    else:
        dy = 0
    
    return np.sqrt(dx**2 + dy**2)

# --- STEP 6: Check if boxes overlap or too close ---
def boxes_overlap_or_too_close(box1, box2, min_spacing):
    """Check if two boxes overlap or are too close"""
    x1_1, y1_1, x2_1, y2_1 = box1[:4]
    x1_2, y1_2, x2_2, y2_2 = box2[:4]
    
    # Check if boxes overlap
    if not (x2_1 < x1_2 or x2_2 < x1_1 or y2_1 < y1_2 or y2_2 < y1_1):
        return True  # Overlap
    
    # Check if too close
    dist = calculate_min_border_distance(box1, box2)
    return dist < min_spacing

# --- STEP 7: Remove non-red boxes too close to red boxes ---
def remove_boxes_near_priority(priority_boxes, other_boxes, min_spacing_pixels):
    """Remove other_boxes that are too close to priority_boxes"""
    if len(priority_boxes) == 0:
        return other_boxes
    if len(other_boxes) == 0:
        return []
    
    kept_boxes = []
    
    for other_box in other_boxes:
        too_close = False
        
        for priority_box in priority_boxes:
            if boxes_overlap_or_too_close(other_box, priority_box, min_spacing_pixels):
                too_close = True
                break
        
        if not too_close:
            kept_boxes.append(other_box)
    
    return kept_boxes

# --- STEP 8: Merge overlapping boxes of same color ---
def merge_overlapping_boxes(boxes, min_spacing):
    """Merge boxes that overlap or are too close (same color)"""
    if len(boxes) <= 1:
        return boxes
    
    # Sort by area (largest first)
    boxes = sorted(boxes, key=lambda x: x[6], reverse=True)
    
    merged = []
    used = [False] * len(boxes)
    
    for i in range(len(boxes)):
        if used[i]:
            continue
        
        # Find all boxes that overlap with this one
        group = [boxes[i]]
        used[i] = True
        
        for j in range(i + 1, len(boxes)):
            if used[j]:
                continue
            
            if boxes_overlap_or_too_close(boxes[i], boxes[j], min_spacing):
                group.append(boxes[j])
                used[j] = True
        
        # If multiple boxes in group, merge them
        if len(group) > 1:
            # Calculate average center
            avg_cx = sum(b[4] for b in group) / len(group)
            avg_cy = sum(b[5] for b in group) / len(group)
            
            # Use size of largest box
            max_box = group[0]
            side = max_box[2] - max_box[0]
            
            x1 = max(0, int(avg_cx - side / 2))
            y1 = max(0, int(avg_cy - side / 2))
            x2 = min(rgb.shape[1] - 1, int(avg_cx + side / 2))
            y2 = min(rgb.shape[0] - 1, int(avg_cy + side / 2))
            
            merged.append([x1, y1, x2, y2, int(avg_cx), int(avg_cy), max_box[6]])
        else:
            merged.append(group[0])
    
    return merged

# Extract boxes
red_boxes = extract_boxes(mask_red, min_area=70, max_area=1500, min_size=20, max_size=45)
yellow_boxes = extract_boxes(mask_yellow, min_area=200, max_area=1500, min_size=20, max_size=45)
green_boxes = extract_boxes(mask_green, min_area=200, max_area=1500, min_size=20, max_size=45)

# --- STEP 9: Apply spacing rules ---

# 1. Merge red boxes that overlap or too close (keep both as one merged box)
red_boxes = merge_overlapping_boxes(red_boxes, MIN_SPACING_PIXELS)

# 2. Merge yellow boxes that overlap or too close
yellow_boxes = merge_overlapping_boxes(yellow_boxes, MIN_SPACING_PIXELS)

# 3. Merge green boxes that overlap or too close
green_boxes = merge_overlapping_boxes(green_boxes, MIN_SPACING_PIXELS)

# 4. Remove yellow boxes too close to red boxes
yellow_boxes = remove_boxes_near_priority(red_boxes, yellow_boxes, MIN_SPACING_PIXELS)

# 5. Remove green boxes too close to red boxes
green_boxes = remove_boxes_near_priority(red_boxes, green_boxes, MIN_SPACING_PIXELS)

# 6. Remove green boxes too close to yellow boxes
green_boxes = remove_boxes_near_priority(yellow_boxes, green_boxes, MIN_SPACING_PIXELS)

# --- STEP 10: Draw boxes ---
output = rgb.copy()

for box in red_boxes:
    x1, y1, x2, y2 = box[:4]
    cv2.rectangle(output, (x1, y1), (x2, y2), (255, 0, 0), 2)

for box in yellow_boxes:
    x1, y1, x2, y2 = box[:4]
    cv2.rectangle(output, (x1, y1), (x2, y2), (255, 255, 0), 2)

for box in green_boxes:
    x1, y1, x2, y2 = box[:4]
    cv2.rectangle(output, (x1, y1), (x2, y2), (0, 255, 0), 2)

# --- STEP 11: Add text ---
red_count = len(red_boxes)
yellow_count = len(yellow_boxes)
green_count = len(green_boxes)

cv2.putText(output, f"Red (READY): {red_count}", (10, 30), 
            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)
cv2.putText(output, f"Yellow (Ripening): {yellow_count}", (10, 60), 
            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
cv2.putText(output, f"Green (Unripe): {green_count}", (10, 90), 
            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
cv2.putText(output, f"Total: {red_count + yellow_count + green_count}", (10, 120), 
            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
cv2.putText(output, f"Min spacing: {MIN_SPACING_MM}mm ({MIN_SPACING_PIXELS}px)", (10, 150), 
            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

# --- STEP 12: Show and save ---
Image.fromarray(output).show()

save_path = "D:/destop/VS/py/hello_ds/testtrainsize/output_detected_clean.jpg"
cv2.imwrite(save_path, cv2.cvtColor(output, cv2.COLOR_RGB2BGR))
print(f"✅ Saved output to: {save_path}")
print(f"📊 Detection Summary:")
print(f"   Red (READY for harvest): {red_count}")
print(f"   Yellow (Ripening): {yellow_count}")
print(f"   Green (Unripe): {green_count}")
print(f"   Total detected: {red_count + yellow_count + green_count}")
print(f"   Minimum spacing enforced: {MIN_SPACING_MM}mm ({MIN_SPACING_PIXELS} pixels)")