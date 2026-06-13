from datetime import datetime

def validate_time_format(time_str):
    """
    Kiểm tra chuỗi nhập vào có đúng định dạng HH:MM và hợp lệ (00:00 - 23:59) hay không
    """
    try:
        datetime.strptime(time_str, "%H:%M")
        return True
    except ValueError:
        return False

def clock_in(attendance_book):
    print("\n--- CHẤM CÔNG VÀO (CLOCK-IN) ---")
    emp_id = input("Nhập mã nhân viên: ").strip()
    if not emp_id:
        print("Thất bại: Mã nhân viên không được để trống!")
        return
    for item in attendance_book:
        if item["id"] == emp_id:
            print(f"Thất bại: Mã nhân viên {emp_id} đã tồn tại trong ngày!")
            return      
    name = input("Nhập tên nhân viên: ").strip()
    if not name:
        print("Thất bại: Tên nhân viên không được để trống!")
        return
        
    time_in = input("Nhập giờ vào (HH:MM): ").strip()
    
    if not validate_time_format(time_in):
        print("Thất bại: Giờ vào không đúng định dạng HH:MM hoặc không hợp lệ!")
        return
    
    new_record = {
        "id": emp_id,
        "name": name,
        "times": (time_in, None)
    }
    attendance_book.append(new_record)
    print(f"Thành công: Đã ghi nhận {emp_id} chấm công vào lúc {time_in}!")


def clock_out(attendance_book):
    print("\n--- CHẤM CÔNG RA (CLOCK-OUT) ---")
    emp_id = input("Nhập mã nhân viên cần chấm công ra: ").strip()
    
    found_employee = None
    for item in attendance_book:
        if item["id"] == emp_id:
            found_employee = item
            break
            
    if not found_employee:
        print(f"Thất bại: Không tìm thấy nhân viên có mã {emp_id}!")
        return
        
    time_out = input("Nhập giờ ra (HH:MM): ").strip()
    
    if not validate_time_format(time_out):
        print("Thất bại: Giờ ra không đúng định dạng HH:MM hoặc không hợp lệ!")
        return
        
    time_format = "%H:%M"
    time_in_old = found_employee["times"][0]
    t_in = datetime.strptime(time_in_old, time_format)
    t_out = datetime.strptime(time_out, time_format)
    
    if t_out <= t_in:
        print(f"Thất bại: Giờ ra ({time_out}) không thể trước hoặc bằng giờ vào ({time_in_old})!")
        return
    
    found_employee["times"] = (time_in_old, time_out)
    print(f"Thành công: Đã ghi nhận {emp_id} chấm công ra lúc {time_out}!")