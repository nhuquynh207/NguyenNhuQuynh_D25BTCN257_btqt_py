
danh_sach_sv = [
    {
        "id": "SV001",
        "ten": "Nguyen Van A",
        "diem_toan": 8.5,
        "diem_ly": 7.0,
        "diem_hoa": 9.0,
        "diem_tb": 8.17,
        "xep_loai": "Gioi"
    }
]

def tinh_xep_loai(diem_tb):
    if diem_tb >= 8.0:
        return "Gioi"
    elif diem_tb >= 6.5:
        return "Kha"
    elif diem_tb >= 5.0:
        return "Trung binh"
    else:
        return "Yeu"

def in_danh_sach():
    if not danh_sach_sv:
        print("Danh sách sinh viên hiện đang trống.")
        return
    print("\n--- DANH SÁCH SINH VIÊN ---")
    print(f"{'Mã SV (id)':<10} | {'Họ và Tên':<20} | {'Toán':<5} | {'Lý':<5} | {'Hóa':<5} | {'Điểm TB':<8} | {'Xếp loại'}")
    print("-" * 75)
    for sv in danh_sach_sv:
        print(f"{sv['id']:<10} | {sv['ten']:<20} | {sv['diem_toan']:<5.1f} | {sv['diem_ly']:<5.1f} | {sv['diem_hoa']:<5.1f} | {sv['diem_tb']:<8.2f} | {sv['xep_loai']}")
    print("-" * 75)

def them_sinh_vien():
    print("\n--- THÊM MỚI SINH VIÊN ---")
    while True:
        ma_sv = input("Nhập Mã SV (id): ").strip()
        trung_ma = False
        for sv in danh_sach_sv:
            if sv['id'] == ma_sv:
                trung_ma = True
                break
        if trung_ma:
            print("Mã SV này đã tồn tại! Vui lòng nhập lại.")
        else:
            break
            
    ten = input("Nhập Tên sinh viên: ")
    
    while True:
        try:
            toan = float(input("Nhập điểm Toán: "))
            ly = float(input("Nhập điểm Lý: "))
            hoa = float(input("Nhập điểm Hóa: "))
            if 0 <= toan <= 10 and 0 <= ly <= 10 and 0 <= hoa <= 10:
                break
            else:
                print("Điểm phải nằm trong khoảng từ 0 đến 10!")
        except ValueError:
            print("Điểm phải là số! Vui lòng nhập lại.")
            
    diem_tb = round((toan + ly + hoa) / 3, 2)
    xep_loai = tinh_xep_loai(diem_tb)
    
    sinh_vien_moi = {
        "id": ma_sv,
        "ten": ten,
        "diem_toan": toan,
        "diem_ly": ly,
        "diem_hoa": hoa,
        "diem_tb": diem_tb,
        "xep_loai": xep_loai
    }
    danh_sach_sv.append(sinh_vien_moi)
    print("Thêm sinh viên mới thành công!")

def cap_nhat_sinh_vien():
    print("\n--- CẬP NHẬT THÔNG TIN SINH VIÊN ---")
    ma_can_sua = input("Nhập Mã SV (id) cần sửa: ").strip()
    
    tim_thay = False
    for sv in danh_sach_sv:
        if sv['id'] == ma_can_sua:
            tim_thay = True
            print(f"Tìm thấy sinh viên: {sv['ten']}")
            
            while True:
                try:
                    sv['diem_toan'] = float(input("Nhập điểm Toán mới: "))
                    sv['diem_ly'] = float(input("Nhập điểm Lý mới: "))
                    sv['diem_hoa'] = float(input("Nhập điểm Hóa mới: "))
                    if 0 <= sv['diem_toan'] <= 10 and 0 <= sv['diem_ly'] <= 10 and 0 <= sv['diem_hoa'] <= 10:
                        break
                    else:
                        print("Điểm phải nằm trong khoảng từ 0 đến 10!")
                except ValueError:
                    print("Điểm phải là số!")
            
            sv['diem_tb'] = round((sv['diem_toan'] + sv['diem_ly'] + sv['diem_hoa']) / 3, 2)
            sv['xep_loai'] = tinh_xep_loai(sv['diem_tb'])
            print("Cập nhật thông tin thành công!")
            break
            
    if not tim_thay:
        print("Không tìm thấy sinh viên có mã vừa nhập.")

def xoa_sinh_vien():
    print("\n--- XÓA SINH VIÊN ---")
    ma_can_xoa = input("Nhập Mã SV (id) cần xóa: ").strip()
    
    tim_thay = False
    for sv in danh_sach_sv:
        if sv['id'] == ma_can_xoa:
            tim_thay = True
            print(f"Tìm thấy sinh viên: {sv['ten']}")
            xac_nhan = input("Bạn có chắc muốn xóa? (C/K): ").strip().upper()
            if xac_nhan == "C" or xac_nhan == "Y":
                danh_sach_sv.remove(sv)
                print("Đã xóa sinh viên thành công.")
            else:
                print("Hủy thao tác xóa.")
            break
            
    if not tim_thay:
        print("Không tìm thấy sinh viên có mã vừa nhập.")

def tim_kiem_sinh_vien():
    print("\n--- TÌM KIẾM SINH VIÊN ---")
    print("1. Tìm theo Tên (gần đúng)")
    print("2. Tìm theo Mã SV (id)")
    chon = input("Chọn cách tìm (1 hoặc 2): ")
    
    ket_qua = []
    match chon:
        case "1":
            tu_khoa = input("Nhập tên cần tìm: ").strip().lower()
            for sv in danh_sach_sv:
                if tu_khoa in sv['ten'].lower():
                    ket_qua.append(sv)
        case "2":
            tu_khoa = input("Nhập mã SV cần tìm: ").strip().lower()
            for sv in danh_sach_sv:
                if tu_khoa == sv['id'].lower():
                    ket_qua.append(sv)
        case _:
            print("Lựa chọn không hợp lệ.")
            return

    if ket_qua:
        print(f"\nTìm thấy {len(ket_qua)} kết quả:")
        for sv in ket_qua:
            print(f"[{sv['id']}] {sv['ten']} - Điểm TB: {sv['diem_tb']} - Xếp loại: {sv['xep_loai']}")
    else:
        print("Không tìm thấy sinh viên nào phù hợp.")

def sap_xep_sinh_vien():
    print("\n--- SẮP XẾP DANH SÁCH ---")
    print("1. Sắp xếp theo Điểm TB giảm dần")
    print("2. Sắp xếp theo Tên tăng dần (A-Z)")
    chon = input("Chọn kiểu sắp xếp (1 hoặc 2): ")
    
    n = len(danh_sach_sv)
    match chon:
        case "1":
            for i in range(n):
                for j in range(0, n-i-1):
                    if danh_sach_sv[j]['diem_tb'] < danh_sach_sv[j+1]['diem_tb']:
                        danh_sach_sv[j], danh_sach_sv[j+1] = danh_sach_sv[j+1], danh_sach_sv[j]
            print("Đã sắp xếp theo Điểm TB giảm dần!")
            in_danh_sach()
        case "2":
            for i in range(n):
                for j in range(0, n-i-1):
                    if danh_sach_sv[j]['ten'] > danh_sach_sv[j+1]['ten']:
                        danh_sach_sv[j], danh_sach_sv[j+1] = danh_sach_sv[j+1], danh_sach_sv[j]
            print("Đã sắp xếp theo Tên tăng dần (A-Z)!")
            in_danh_sach()
        case _:
            print("Lựa chọn không hợp lệ.")

def thong_ke_diem():
    print("\n--- THỐNG KÊ ĐIỂM TB ---")
    if not danh_sach_sv:
        print("Không có dữ liệu để thống kê.")
        return
        
    tong_diem = 0
    for sv in danh_sach_sv:
        tong_diem += sv['diem_tb']
        
    diem_tb_lop = round(tong_diem / len(danh_sach_sv), 2)
    print(f"Tổng số sinh viên: {len(danh_sach_sv)}")
    print(f"Điểm trung bình chung của cả lớp: {diem_tb_lop}")

def tim_max_min_diem():
    print("\n--- SV CÓ ĐIỂM TB CAO NHẤT / THẤP NHẤT ---")
    if not danh_sach_sv:
        print("Danh sách trống.")
        return
        
    sv_max = danh_sach_sv[0]
    sv_min = danh_sach_sv[0]
    
    for sv in danh_sach_sv:
        if sv['diem_tb'] > sv_max['diem_tb']:
            sv_max = sv
        if sv['diem_tb'] < sv_min['diem_tb']:
            sv_min = sv
            
    print(f"Sinh viên điểm TB CAO nhất: {sv_max['ten']} ({sv_max['diem_tb']} điểm)")
    print(f"Sinh viên điểm TB THẤP nhất: {sv_min['ten']} ({sv_min['diem_tb']} điểm)")

def phan_loai_hoc_luc():
    print("\n--- PHÂN LOẠI HỌC LỰC SINH VIÊN ---")
    gioi, kha, tb, yeu = 0, 0, 0, 0
    
    for sv in danh_sach_sv:
        match sv['xep_loai']:
            case "Gioi": gioi += 1
            case "Kha": kha += 1
            case "Trung binh": tb += 1
            case "Yeu": yeu += 1
                
    print(f"Số lượng sinh viên loại Giỏi: {gioi}")
    print(f"Số lượng sinh viên loại Khá: {kha}")
    print(f"Số lượng sinh viên loại Trung bình: {tb}")
    print(f"Số lượng sinh viên loại Yếu: {yeu}")

def menu():
    while True:
        print("\n================ HACKATHON MENU ================")
        print("1. Hiển thị danh sách sinh viên")
        print("2. Thêm mới sinh viên")
        print("3. Cập nhật thông tin sinh viên")
        print("4. Xóa sinh viên")
        print("5. Tìm kiếm sinh viên")
        print("6. Sắp xếp danh sách sinh viên")
        print("7. Thống kê điểm TB")
        print("8. Liệt kê sinh viên có điểm TB cao nhất / thấp nhất")
        print("9. Phân loại học lực sinh viên")
        print("0. Thoát chương trình")
        print("================================================")
        
        chon = input("Nhập số để chọn chức năng (0-9): ").strip()
        
        match chon:
            case "1": in_danh_sach()
            case "2": them_sinh_vien()
            case "3": cap_nhat_sinh_vien()
            case "4": xoa_sinh_vien()
            case "5": tim_kiem_sinh_vien()
            case "6": sap_xep_sinh_vien()
            case "7": thong_ke_diem()
            case "8": tim_max_min_diem()
            case "9": phan_loai_hoc_luc()
            case "0":
                print("Tạm biệt!")
                break
            case _:
                print("Lựa chọn sai rồi! Vui lòng nhập lại từ 0 đến 9.")

if __name__ == "__main__":
    menu()