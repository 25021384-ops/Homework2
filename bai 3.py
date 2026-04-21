import math
a = float(input("nhap canh 1: "))
b = float(input("nhap canh 2: "))
c = float(input("nhap canh 3: "))
chu_vi_tam_giac = (a + b + c)
p = chu_vi_tam_giac / 2
dien_tich_tam_giac = math.sqrt(p * (p - a) * (p - b) * (p - c))
if a + b > c and a + c > b and b + c > a:
    if a == b == c:
       loai_tam_giac = "Deu"
    elif a == b or a == c or b == c:
       loai_tam_giac = "can"
    elif round(a**2 + b**2, 5) == round(c**2, 5) or round(a**2 + c**2, 5) == round(b**2, 5) or round(c**2 + b**2, 5) == round(a**2, 5):
       loai_tam_giac = "vuong"
    else: 
       loai_tam_giac = "thuong"
print(f"loaitamgiac: {loai_tam_giac}")
print(f"chuvi: {chu_vi_tam_giac}")
print(f"dientichtamgiac: {dien_tich_tam_giac}")
    