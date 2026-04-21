import math
print("nhap thong tin duong tron")
x_i = float(input("nhap toa do x cua tam i: "))
y_i = float(input("nhap toa do y cua tam i: "))
R = float(input("nhap ban kinh R: "))
print("nhap thong tin diem A")
a_A = float(input("nhap thong tin toa do a cua A: "))
b_A = float(input("nhap thong tin toa do b cua A: "))
khoang_cach_so_voi_tam_duong_tron = math.sqrt((x_i - a_A)**2 + (y_i - b_A)**2)
if khoang_cach_so_voi_tam_duong_tron > R:
    print("diem nam o ngoai duong tron")
elif khoang_cach_so_voi_tam_duong_tron < R:
    print("diem nam trong duong tron")
else:
    print("diem nam tren duong tron")

