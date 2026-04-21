a = float(input("nhap a: "))
b = float(input("nhap b: "))
if a == 0:
    if b == 0:
        print("phuong trinh co vo so nghiem")
    else:
        print("phuong trinh vo nghiem")
else: 
  x = -b / a
  print(f"nghiem la: {x}")