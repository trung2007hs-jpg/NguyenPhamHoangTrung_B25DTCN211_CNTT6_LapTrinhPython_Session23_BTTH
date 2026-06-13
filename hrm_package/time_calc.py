from datetime import datetime

def evaluate_flex_time(attendance_book):
    print("\n--- ĐÁNH GIÁ VI PHẠM (FLEX-TIME) ---")
    time_format = "%H:%M"
    limit_in = datetime.strptime("10:00", time_format)
    
    for item in attendance_book:
        emp_id = item["id"]
        name = item["name"]
        time_in_str = item["times"][0]
        time_out_str = item["times"][1]
        
        if time_out_str is None:
            print(f"{emp_id} - {name}: [Đang làm việc] Chưa đủ dữ liệu để đánh giá.")
            continue
            
        t_in = datetime.strptime(time_in_str, time_format)
        t_out = datetime.strptime(time_out_str, time_format)
        
        if t_in > limit_in:
            print(f"{emp_id} - {name} - Vi phạm: Đến muộn quá 90 phút (Vào lúc {time_in_str}).")
        else:
            work_duration = t_out - t_in
            hours_worked = work_duration.total_seconds() / 3600
            
            if hours_worked < 9.0:
                print(f"{emp_id} - {name} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ (Làm được {hours_worked:.2f}h).")
            else:
                print(f"{emp_id} - {name} - Hợp lệ: Hoàn thành ca làm việc ({hours_worked:.2f}h).")