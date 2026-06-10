from PIL import Image
import glob
import os

def remove_background(image_path, output_path):
    img = Image.open(image_path).convert("RGBA")
    width, height = img.size
    
    visited = set()
    queue = []
    
    # Add all edge pixels as starting points for flood fill
    for x in range(width):
        queue.append((x, 0))
        queue.append((x, height - 1))
    for y in range(1, height - 1):
        queue.append((0, y))
        queue.append((width - 1, y))
        
    pixels = img.load()
    
    while queue:
        x, y = queue.pop(0)
        if (x, y) in visited:
            continue
        visited.add((x, y))
        
        r, g, b, a = pixels[x, y]
        # If pixel is very close to white, make it transparent and expand to neighbors
        if r > 238 and g > 238 and b > 238:
            pixels[x, y] = (r, g, b, 0)
            
            # Check 4-connected neighbors
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nx, ny = x + dx, y + dy
                if 0 <= nx < width and 0 <= ny < height and (nx, ny) not in visited:
                    # Only queue if it's also a white-ish pixel
                    nr, ng, nb, na = pixels[nx, ny]
                    if nr > 238 and ng > 238 and nb > 238:
                        queue.append((nx, ny))
                        
    img.save(output_path, "PNG")

if __name__ == "__main__":
    assets_dir = "/Users/bhumichaudhari/Documents/vayi/assets"
    for file_path in glob.glob(os.path.join(assets_dir, "sticker_*.png")):
        print(f"Making background transparent for: {file_path}")
        remove_background(file_path, file_path)
    print("Background removal completed successfully!")
