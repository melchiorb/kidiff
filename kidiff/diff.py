from PIL import Image, ImageOps
from pathlib import Path

def create_diffs(old_images, new_images, output_dir):
    """
    Compares lists of images and generates diffs.
    old_images/new_images are lists of (name, path).
    """
    # Create a dictionary for easy lookup
    old_dict = {name: path for name, path in old_images}
    new_dict = {name: path for name, path in new_images}
    
    all_names = set(old_dict.keys()) | set(new_dict.keys())
    
    for name in all_names:
        old_path = old_dict.get(name)
        new_path = new_dict.get(name)
        
        if old_path and new_path:
            # Diff
            try:
                diff_image = diff_images(old_path, new_path)
                diff_output = output_dir / f"diff_{name}.png"
                diff_image.save(diff_output)
                print(f"Created diff: {diff_output}")
            except Exception as e:
                print(f"Error diffing {name}: {e}")
        elif old_path:
            print(f"Only in old: {name}")
            # Copy old to output as "deleted"?
        elif new_path:
            print(f"Only in new: {name}")
            # Copy new to output as "added"?

def diff_images(path1, path2):
    """
    Creates a visual diff of two images.
    Returns a PIL Image.
    """
    img1 = Image.open(path1).convert("L") # Old
    img2 = Image.open(path2).convert("L") # New
    
    # Resize to match largest dimensions
    w1, h1 = img1.size
    w2, h2 = img2.size
    
    max_w = max(w1, w2)
    max_h = max(h1, h2)
    
    if (w1, h1) != (max_w, max_h):
        img1_new = Image.new("L", (max_w, max_h), 255) # White background
        img1_new.paste(img1, (0, 0))
        img1 = img1_new
        
    if (w2, h2) != (max_w, max_h):
        img2_new = Image.new("L", (max_w, max_h), 255)
        img2_new.paste(img2, (0, 0))
        img2 = img2_new
        
    # Invert images (Lines become white, bg becomes black)
    img1_inv = ImageOps.invert(img1)
    img2_inv = ImageOps.invert(img2)
    
    # Create RGB image
    # Red = New (img2)
    # Green = Old (img1)
    # Blue = Common (min of both? or just 0?)
    
    # If we want:
    # Common = Yellow (R+G)
    # Added = Red (R)
    # Deleted = Green (G)
    
    g = img2_inv
    b = Image.new("L", (max_w, max_h), 0)
    r = img1_inv
    
    diff = Image.merge("RGB", (r, g, b))
    return diff
