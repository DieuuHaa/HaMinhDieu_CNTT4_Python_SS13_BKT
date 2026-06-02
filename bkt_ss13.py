smart_parking = []
current_id = 1
while True: 
    print('''
==============================================
    QUẢN LÝ BÃI XE - SMART PARKING 
==============================================
1. Thêm xe mới vào bãi
2. Hien thị danh sách xe trong bãi
3. Tìm kiem xe theo mã (id)
4. Xóa xe khỏi bãi (khi xe ra)
5. Thoat chương trình
==============================================
''')
    choice = input("Mời nhập vào lựa chọn của bạn (1-5): ")
    if not choice.isdigit:
        print("Lựa chọn không hợp lệ, vui lòng nhập(1-5)!")
    match choice:
        case 1:
            type_vehical = input("Mời nhập vào loại xe của bạn: ").strip()
            owner_vehical = input("Mời nhập vào chủ xe: ").strip()
            if type_vehical == "":
                print("Loại xe không được để trống")
                continue
            if vehical == "":
                print("Chủ xe không được để trống! ")
                continue
            smart_parking.append({
                "ID": current_id,
                "type": type_vehical,
                "owner": owner_vehical
            })
        case 2:
            print("---- Danh sách bãi xe ----")
            if len(smart_parking) == 0:
                print("Bãi xe hiện đang trống!")
            else:
                for i in enumerate(smart_parking):
                    print(
                        f"ID     | Loại xe    | Chủ xe   "
                        "________________________________"
                        f"{current_id} | {type_vehical}  | {owner_vehical} "
                    )
        
        case 3: 
            id_find = int(input("Nhập id cần tìm: ")).strip()
            found = False
            for index in enumerate(smart_parking):
                if id_find == current_id: 
                    print(f"id: {current_id}  | type: {type_vehical} | owner: {owner_vehical}")
                    found = True
                    break 
            if not found:
                print(f"Không tìm thấy xe có id {id_find}")
        case 4: 
            print("CHUC NANG XOA THEO ID")
            id_input = int(input("Nhap vao id can xoa: ")).strip()
            is_found = None
            for i in range(len(smart_parking)):
                if smart_parking[i]["id"] == id_delete:
                    is_found=i
                    break
            if  is_found == None:
                print(f"Không tìm thấy xe có ID {id_delete}!")
            else:
                del smart_parking[is_found]
            print(f"Đã xóa thành công xe có id: {id_delete}")
        case 5:
            print("Thoát chương trình!")
        case _:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại!")