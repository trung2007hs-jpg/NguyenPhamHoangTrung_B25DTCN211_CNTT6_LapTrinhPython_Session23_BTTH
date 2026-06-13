from tabulate import tabulate

def display_records(attendance_book):
    print("\n--- BẢNG CHẤM CÔNG ---")
    
    table_data = []
    for item in attendance_book:
        emp_id = item["id"]
        name = item["name"]
        clock_in = item["times"][0]
        clock_out = item["times"][1] if item["times"][1] is not None else "[Đang làm việc]"
        
        table_data.append([emp_id, name, clock_in, clock_out])
        
    headers = ["Mã NV", "Tên Nhân Viên", "Giờ Vào", "Giờ Ra"]
    print(tabulate(table_data, headers=headers, tablefmt="grid"))