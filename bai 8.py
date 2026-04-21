a = float(input("nhap a: "))
b = float(input("nhap b: "))
c = float(input("nhap c: "))
d = float(input("nhap d: "))
m = float(input("nhap m: "))
n = float(input("nhap n: "))
Det = (a * d - b * c)
Detx = (b * n - d * m)
Dety = (a * n - c * m)
if Det != 0:
    x = Detx / Det
    y = Dety / Det
    print(f"x la: {x:.2f}")
    print(f"y la: {y:.2f}")
else:
    if Detx == 0 and Dety == 0:
        print("he vo so nghiem")
    else:
        print("he vo nghiem")
