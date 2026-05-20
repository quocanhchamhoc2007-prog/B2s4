tong_doanh_thu = 0 
count = 0 
for i in range(1,8) :
    doanh_thu = float(input(f"Nhập doanh thu ngày thứ {i}"))
    tong_doanh_thu += doanh_thu 
    if doanh_thu >= 5000000 :
        count +=1 

doanh_thu_tb = tong_doanh_thu / 7 
print("báo cáo doanh thu tuần rikkei")
print(f"tổng doanh thu tuần là {tong_doanh_thu}")
print(f"doanh thu trung bình {doanh_thu_tb}")
print(f"số ngày >= 5000000 {count}")