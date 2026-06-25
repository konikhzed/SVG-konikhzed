import math
import svgwrite
import cv2
import numpy as np
from pathlib import Path

# اعداد خاص Konikhzed
KONIKH_NUMS = [16.3248, 8.1624, 5.4425, 4.0819, 3.2655, 2.7212, 2.3325, 2.0409, 1.8142]
PHI = (1 + math.sqrt(5)) / 2  # Golden Ratio

class KonikhzedSVGDesigner:
    def __init__(self):
        self.phi = PHI
        self.nums = KONIKH_NUMS
    
    def create_konikhzed_pattern(self, output_path="konikhzed_masterpiece.svg", width=1000, height=1000, layers=12):
        dwg = svgwrite.Drawing(output_path, size=(width, height), profile='full')
        center_x, center_y = width/2, height/2
        base_radius = min(width, height) * 0.45
        
        for i in range(layers):
            num = self.nums[i % len(self.nums)]
            radius = base_radius * (num / self.nums[0]) * (self.phi ** (i % 3 - 1))
            angle_step = 360 / (num * self.phi)
            rotation = (i * num * math.pi / self.phi) % (2 * math.pi)
            
            points = []
            for j in range(int(36 * self.phi)):
                angle = math.radians(j * angle_step) + rotation
                r = radius * (1 + 0.2 * math.sin(angle * self.phi) * (num / 10))
                x = center_x + r * math.cos(angle)
                y = center_y + r * math.sin(angle)
                points.append((float(x), float(y)))
            
            opacity = max(0.3, 0.85 - (i * 0.05))
            stroke_width = max(1.5, num / 8)
            
            dwg.add(dwg.polygon(points, fill="none", 
                               stroke=f"hsl({(i*37) % 360}, 85%, 65%)", 
                               stroke_width=stroke_width, 
                               opacity=opacity))
        
        # دایره مرکزی طلایی
        dwg.add(dwg.circle(center=(center_x, center_y), r=base_radius/self.phi, 
                          fill="none", stroke="#ffd700", stroke_width=6))
        dwg.save()
        print(f"✅ الگوی Konikhzed ساخته شد: {output_path}")
    
    def image_to_konikhzed_svg(self, image_path, output_path="image_konikh.svg", complexity=0.75):
        img = cv2.imread(image_path)
        if img is None:
            print("تصویر پیدا نشد!")
            return
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 50, 150)
        contours, _ = cv2.findContours(edges, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        
        dwg = svgwrite.Drawing(output_path, profile='full', size=(img.shape[1], img.shape[0]))
        
        for i, cnt in enumerate(contours[:int(len(contours)*complexity)]):
            num = self.nums[i % len(self.nums)]
            approx = cv2.approxPolyDP(cnt, num * 0.008, True)
            points = []
            for point in approx:
                x, y = point[0]
                x = x * (1 + math.sin(i * self.phi) * 0.08)
                y = y * (1 + math.cos(i * self.phi) * 0.08)
                points.append((float(x), float(y)))
            if len(points) > 2:
                dwg.add(dwg.polygon(points, fill="none", stroke="black", stroke_width=2.5))
        dwg.save()
        print(f"✅ تصویر به SVG Konikhzed تبدیل شد: {output_path}")
    
    def create_animated_svg(self, output_path="konikhzed_animated.svg", width=1000, height=1000):
        dwg = svgwrite.Drawing(output_path, size=(width, height), profile='full')
        # Group for animation
        g = dwg.g()
        # Add pattern elements here (simplified)
        dwg.add(dwg.circle(center=(width/2, height/2), r=300, fill="none", stroke="#ffd700", stroke_width=8))
        # Animation example
        animate = dwg.animateTransform("rotate", from_="0 500 500", to="360 500 500", dur="20s", repeatCount="indefinite")
        dwg.add(animate)  # Note: full animation needs proper integration
        dwg.save()
        print(f"✅ SVG انیمیشنی ساخته شد: {output_path}")

if __name__ == "__main__":
    designer = KonikhzedSVGDesigner()
    designer.create_konikhzed_pattern()
    designer.create_animated_svg()
    # designer.image_to_konikhzed_svg("input.jpg")  # مثال
