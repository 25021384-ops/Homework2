x = int(input("nhap so giay: "))
gio = x // 3600
giay_con_thua = x % 3600
phut = giay_con_thua // 60
giay = giay_con_thua % 60
print(f"thoi gian quy doi ra la: {gio} gio, {phut}phut, {giay}giay")