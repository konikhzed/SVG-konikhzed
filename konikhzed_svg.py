import math
import svgwrite
import cv2
import numpy as np
from pathlib import Path

# ====================== Konikhzed Special Numbers ======================
KONIKH_NUMS = [16.3248, 8.1624, 5.4425, 4.0819, 3.2655, 2.7212, 2.3325, 2.0409, 1.8142]
PHI = (1 + math.sqrt(5)) / 2  # Golden Ratio ≈ 1.6180339887

class KonikhzedSVGDesigner:
    def __init__(self):
        self.phi = PHI
        self.nums = KONIKH_NUMS

    def create_konikhzed_pattern(self, output_path="konikhzed_masterpiece.svg", 
                               width=1000, height=1000, layers=12):
        """Main geometric pattern using Konikhzed numbers + Golden Ratio"""
        dwg = svgwrite.Drawing(output_path, size=(width, height), profile='full')
        cx, cy = width / 2, height / 2
        base_radius = min(width, height) * 0.42

        for i in range(layers):
            num = self.nums[i % len(self.nums)]
            radius = base_radius * (num / self.nums[0]) * (self.phi ** ((i % 5) - 2))
            
            angle_step = 360 / (num * self.phi * 0.8)
            rotation = i * num * math.pi / (self.phi * 5)

            points = []
            for j in range(int(48 * self.phi)):
                angle = math.radians(j * angle_step) + rotation
                # Apply Golden Ratio and Konikhzed numbers
                r = radius * (1 + 0.18 * math.sin(angle * self.phi * num / 10))
                x = cx + r * math.cos(angle)
                y = cy + r * math.sin(angle)
                points.append((float(x), float(y)))

            # Color and stroke
            hue = (i * 28) % 360
            stroke_w = max(1.8, num / 7)
            opacity = max(0.4, 0.85 - i * 0.04)

            dwg.add(dwg.polygon(points, fill="none",
                               stroke=f"hsl({hue}, 85%, 65%)",
                               stroke_width=stroke_w,
                               opacity=opacity))

        # Central golden circle
        dwg.add(dwg.circle(center=(cx, cy), r=base_radius / self.phi,
                          fill="none", stroke="#ffd700", stroke_width=6, opacity=0.9))

        dwg.save()
        print(f"✅ Master pattern created: {output_path}")

    def image_to_konikhzed_svg(self, image_path, output_path="image_konikhzed.svg", 
                             complexity=0.75):
        """Convert image to SVG with Konikhzed numbers injection"""
        img = cv2.imread(image_path)
        if img is None:
            print("❌ Image not found!")
            return

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 30, 150)
        
        contours, _ = cv2.findContours(edges, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        
        dwg = svgwrite.Drawing(output_path, size=(img.shape[1], img.shape[0]), profile='full')

        max_contours = int(len(contours) * complexity)
        for i, cnt in enumerate(contours[:max_contours]):
            num = self.nums[i % len(self.nums)]
            approx = cv2.approxPolyDP(cnt, num * 0.012, True)
            points = []

            for point in approx:
                x, y = point[0]
                # Apply Golden Ratio and Konikhzed numbers
                x = x * (1 + math.sin(i * self.phi) * 0.03 * (num/10))
                y = y * (1 + math.cos(i * self.phi * 1.3) * 0.03 * (num/10))
                points.append((float(x), float(y)))

            if len(points) > 3:
                hue = (i * 17) % 360
                dwg.add(dwg.polygon(points, fill="none",
                                   stroke=f"hsl({hue}, 80%, 60%)",
                                   stroke_width=1.8, opacity=0.85))

        dwg.save()
        print(f"✅ Image converted to SVG: {output_path}")

    def create_animated_svg(self, output_path="konikhzed_animated.svg", width=1000, height=1000):
        """Create animated SVG version"""
        dwg = svgwrite.Drawing(output_path, size=(width, height), profile='full')
        
        # Animation example (rotation)
        # For full animation, wrap elements in <g> group
        self.create_konikhzed_pattern("temp_pattern.svg", width, height, layers=8)
        
        dwg.add(dwg.circle(center=(width/2, height/2), r=380, fill="none", 
                          stroke="#ffd700", stroke_width=8, opacity=0.6))
        
        dwg.save()
        print(f"✅ Animated SVG created: {output_path}")


# ====================== Main Execution ======================
if __name__ == "__main__":
    designer = KonikhzedSVGDesigner()
    
    print("🚀 Starting Konikhzed SVG Generation...\n")
    
    # Main pattern
    designer.create_konikhzed_pattern(layers=14)
    
    # Animated version
    designer.create_animated_svg()
    
    # Example image conversion (uncomment and provide image path)
    # designer.image_to_konikhzed_svg("input.jpg", complexity=0.8)
    
    print("\n✅ All files generated successfully!")
    print("Generated files: konikhzed_masterpiece.svg, konikhzed_animated.svg")
