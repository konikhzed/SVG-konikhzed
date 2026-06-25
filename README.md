# SVG-konikhzed

پروژه تبدیل تصویر به SVG و طراحی الگوهای هندسی بر اساس **نسبت طلایی** و **اعداد خاص Konikhzed**.

## اعداد استفاده شده
16.3248, 8.1624, 5.4425, 4.0819, 3.2655, 2.7212, 2.3325, 2.0409, 1.8142

## قابلیت‌ها
- طراحی الگوی هندسی لایه‌ای با زوایای طلایی
- تبدیل عکس به SVG با تزریق اعداد Konikhzed
- تولید SVG انیمیشنی
- نسخه‌های رنگی مختلف

## نصب
```bash
pip install svgwrite opencv-python numpy
```

## اجرا
```bash
python konikhzed_svg.py
```

## مثال استفاده
```python
from konikhzed_svg import KonikhzedSVGDesigner

designer = KonikhzedSVGDesigner()
designer.create_konikhzed_pattern(layers=15)
```

پروژه کاملاً عمومی و آزاد است.