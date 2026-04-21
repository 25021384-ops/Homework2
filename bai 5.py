import math
a = float(input("nhap a: "))
b = float(input("nhap b: "))
c = float(input("nhap c: "))
Delta = (b ** 2 - 4 * a * c)
if a == 0:
    if b == 0:
        if c == 0:
            print("phuong trinh co vo so nghiem")
        else:
            print("phuong trinh vo nghiem")    
elif Delta > 0:
       x1 = (-b - math.sqrt(Delta)) / (2 * a)
       x2 = (-b + math.sqrt(Delta)) / (2 * a)
       print(f"nghiem 1: {x1}")
       print(f"nghiem 2: {x2}")
elif Delta == 0:
       x1 = x2 = -b / (2 * a)
       print(f"nghiem kep: {x1}")
else:
       print("phuong trinh vo nghiem")
