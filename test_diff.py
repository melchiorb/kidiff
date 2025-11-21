from PIL import Image, ImageDraw
from kidiff.diff import diff_images

def create_test_images():
    # Image 1: Circle
    img1 = Image.new("L", (200, 200), 255)
    draw1 = ImageDraw.Draw(img1)
    draw1.ellipse((50, 50, 150, 150), outline=0, width=2)
    img1.save("test_old.png")
    
    # Image 2: Square
    img2 = Image.new("L", (200, 200), 255)
    draw2 = ImageDraw.Draw(img2)
    draw2.rectangle((50, 50, 150, 150), outline=0, width=2)
    img2.save("test_new.png")
    
    print("Created test images.")

def test_diff():
    create_test_images()
    diff = diff_images("test_old.png", "test_new.png")
    diff.save("test_diff.png")
    print("Created test_diff.png")

if __name__ == "__main__":
    test_diff()
