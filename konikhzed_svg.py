import math
import svgwrite
import cv2
import numpy as np
from pathlib import Path

# اعداد خاص Konikhzed و نسبت طلایی
KONIKH_NUMS = [16.3248, 8.1624, 5.4425, 4.0819, 3.2655, 2.7212, 2.3325, 2.0409, 1.8142]
PHI = (1 + math.sqrt(5)) / 2  # Golden Ratio

class KonikhzedSVGDesigner:
    def __init__(self):
        self.phi = PHI
        self.nums = KONIKH_NUMS
    
    def create_konikhzed_pattern(self, output_path="konikhzed_masterpiece.svg", width=1000, height=1000, layers=12, color_mode="golden"):
        dwg = svgwrite.Drawing(output_path, size=(width, height), profile='full')
        
        center_x = width / 2
        center_y = height / 2
        base_radius = min(width, height) * 0.42
        
        for i in range(layers):
            num = self.nums[i % len(self.nums)]
            radius = base_radius * (num / self.nums[0]) * (self.phi ** (i % 4 - 1))
            
            angle_step = 360 / (num * self.phi * 0.8)
            rotation = i * num * math.pi / (self.phi * 2)
            
            points = []
            for j in range(int(48 * self.phi)):
                angle = math.radians(j * angle_step) + rotation
                r_var = radius * (1 + 0.18 * math.sin(angle * self.phi + i) * (num / 12))
                x = center_x + r_var * math.cos(angle)
                y = center_y + r_var * math.sin(angle)
                points.append((float(x), float(y)))
            
            # رنگ‌های متنوع
            hue = (i * 28 + int(num)) % 360
            if color_mode == "golden":
                stroke_color = "#ffd700" if i % 3 == 0 else f"hsl({hue}, 85%, 55%)"
            else:
                stroke_color = f"hsl({hue}, 90%, 60%)"
            
            dwg.add(dwg.polygon(points, fill="none", stroke=stroke_color, stroke_width=max(1.8, num/7), opacity=0.75 - i*0.04))
        
        # دایره مرکزی
        dwg.add(dwg.circle((center_x, center_y), r=base_radius/self.phi*0.6, fill="none", stroke="#ffaa00", stroke_width=6))
        dwg.save()
        print(f"✅ الگوی Konikhzed SVG ساخته شد: {output_path}")
    
    def image_to_konikh_pattern(self, image_path, output_path="image_konikh.svg", complexity=0.75):
        img = cv2.imread(image_path)
        if img is None:
            print("تصویر پیدا نشد")
            return
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 30, 120)
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        dwg = svgwrite.Drawing(output_path, size=(img.shape[1], img.shape[0]), profile='full')
        
        for i, cnt in enumerate(contours[:int(len(contours)*complexity)]):
            num = self.nums[i % len(self.nums)]
            approx = cv2.approxPolyDP(cnt, num * 0.012, True)
            points = []
            for pt in approx:
                x, y = pt[0]
                # اعمال نسبت طلایی و اعداد
                x = x * (1 + 0.08 * math.sin(i * self.phi))
                y = y * (1 + 0.08 * math.cos(i * self.phi))
                points.append((float(x), float(y)))
            if len(points) > 3:
                hue = (i * 33) % 360
                dwg.add(dwg.polygon(points, fill="none", stroke=f"hsl({hue}, 80%, 60%)", stroke_width=2.5))
        
        dwg.save()
        print(f"✅ تصویر به الگوی Konikhzed تبدیل شد: {output_path}")

if __name__ == "__main__":
    designer = KonikhzedSVGDesigner()
    designer.create_konikhzed_pattern(layers=15, color_mode="multi")
    # designer.image_to_konikh_pattern("input.jpg")
