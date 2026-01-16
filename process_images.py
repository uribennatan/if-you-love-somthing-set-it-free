from PIL import Image, ImageDraw
import sys
import collections

def remove_background(input_path, output_path, tolerance=30):
    print(f"Processing {input_path}...")
    try:
        img = Image.open(input_path)
        img = img.convert("RGBA")
        datas = img.load()
        width, height = img.size
        
        # We will use a BFS flood fill from the corners to identify background
        # assuming the background touches the corners (likely for a "frame")
        
        queue = collections.deque()
        visited = set()
        
        # Add corners if they look black/dark
        corners = [(0, 0), (width-1, 0), (0, height-1), (width-1, height-1)]
        
        start_pixels = []
        for x, y in corners:
            r, g, b, a = datas[x, y]
            if r < tolerance and g < tolerance and b < tolerance:
                queue.append((x, y))
                visited.add((x, y))
                
        if not queue:
            print("Corners are not dark. Assuming no black frame or frame is not touching corners. Checking borders...")
            # Check entire border
            for x in range(width):
                for y in [0, height-1]:
                    if (x,y) not in visited:
                        r,g,b,a = datas[x,y]
                        if r < tolerance and g < tolerance and b < tolerance:
                            queue.append((x, y))
                            visited.add((x, y))
            for y in range(height):
                for x in [0, width-1]:
                    if (x,y) not in visited:
                        r,g,b,a = datas[x,y]
                        if r < tolerance and g < tolerance and b < tolerance:
                            queue.append((x, y))
                            visited.add((x, y))

        print(f"Starting flood fill with {len(queue)} seed points.")
        
        while queue:
            x, y = queue.popleft()
            
            # Set to transparent
            datas[x, y] = (0, 0, 0, 0)
            
            # Check neighbors
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nx, ny = x + dx, y + dy
                
                if 0 <= nx < width and 0 <= ny < height:
                    if (nx, ny) not in visited:
                        r, g, b, a = datas[nx, ny]
                        # Check if matches black background criteria
                        if r < tolerance and g < tolerance and b < tolerance:
                            visited.add((nx, ny))
                            queue.append((nx, ny))
                            
        img.save(output_path, "PNG")
        print(f"Saved to {output_path}")
        
    except Exception as e:
        print(f"Error processing {input_path}: {e}")

if __name__ == "__main__":
    # Process both images to be safe
    # Inner wings is the JPG (definitely needs it)
    remove_background("inner_wings.jpg", "inner_wings.png")
    # Outer wings is PNG (might have background or not)
    remove_background("outer_wings.png", "outer_wings_clean.png")
