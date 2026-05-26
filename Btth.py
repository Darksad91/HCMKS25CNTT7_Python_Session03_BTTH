while True:
    so_luong = int(input("Nhập số lượng nhân viên: "))

    for i in range(1, so_luong + 1):
        print("\nNhân viên", i)
        
        ten = input("Tên nhân viên: ")
        so_ngay = int(input("Số ngày đi làm: "))

        print("Thông tin nhân viên:")
        print("Tên:", ten)
        print("Số ngày đi làm:", so_ngay)

        if so_ngay < 20:
            print("Cần cải thiện chuyên cần")
        else:
            print("Nhân viên chuyên cần tốt")

    tiep_tuc = input("\nTiếp tục chương trình? (y/n): ")
    
    if tiep_tuc == 'n':
        print("Chương trình kết thúc")
        break