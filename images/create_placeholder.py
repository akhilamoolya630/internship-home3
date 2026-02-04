from PIL import Image, ImageDraw, ImageFont
import random

def create_workspace_image(filename, title, seed):
    random.seed(seed)
    
    # Create image with gradient background
    img = Image.new('RGB', (400, 300), color=(random.randint(20, 40), random.randint(25, 45), random.randint(30, 50)))
    draw = ImageDraw.Draw(img)
    
    # Add gradient effect
    for y in range(300):
        color_val = int(30 + (y / 300) * 20)
        draw.rectangle([(0, y), (400, y+1)], fill=(color_val, color_val+5, color_val+10))
    
    # Add some rectangles to simulate laptop/desk items
    # Laptop screen
    draw.rectangle([(50, 80), (350, 220)], fill=(10, 15, 20), outline=(100, 120, 140), width=3)
    
    # Code lines
    colors = [(100, 200, 255), (255, 200, 100), (200, 100, 255), (100, 255, 150)]
    for i in range(6):
        color = random.choice(colors)
        width = random.randint(100, 250)
        draw.rectangle([(70, 100 + i*15), (70 + width, 108 + i*15)], fill=color)
    
    # Add overlay text
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)
    except:
        font = ImageFont.load_default()
    
    # Add semi-transparent overlay
    overlay = Image.new('RGBA', (400, 300), (0, 0, 0, 180))
    img.paste(overlay, (0, 0), overlay)
    
    # Add title
    draw = ImageDraw.Draw(img)
    text_bbox = draw.textbbox((0, 0), title, font=font)
    text_width = text_bbox[2] - text_bbox[0]
    text_height = text_bbox[3] - text_bbox[1]
    x = (400 - text_width) // 2
    y = (300 - text_height) // 2
    draw.text((x, y), title, fill=(255, 255, 255), font=font)
    
    img.save(filename)

# Create images
create_workspace_image('feature-dsa.jpg', 'DSA Patterns', 1)
create_workspace_image('feature-system-design.jpg', 'System Design', 2)
create_workspace_image('feature-interviews.jpg', 'Interviews', 3)
create_workspace_image('feature-low-level.jpg', 'Low-Level Design', 4)
create_workspace_image('feature-behavioral.jpg', 'Behavioral Skills', 5)
create_workspace_image('feature-blogs.jpg', 'Tech Blogs', 6)

print("Images created successfully")
