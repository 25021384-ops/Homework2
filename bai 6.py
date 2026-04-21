a = float(input("nhap a: "))
b = float(input("nhap b: "))
c = float(input("nhap c: "))
d = float(input("nhap d: "))
gia_tri_lon_nhat = a
if gia_tri_lon_nhat < b:
    gia_tri_lon_nhat = b
if gia_tri_lon_nhat < c:
    gia_tri_lon_nhat = c
if gia_tri_lon_nhat < d:
    gia_tri_lon_nhat = d
print(f"giatrilonnhattrong4so: {gia_tri_lon_nhat}")