

def add_reward_points(total_points,points_earned):
    # Cố gắng lấy tổng điểm cũ cộng thêm điểm mới
    total_points = total_points + points_earned
    return  total_points 
    print("Đã cộng thêm", points_earned, "điểm.")

total_points = 100
total_points=add_reward_points(total_points,50)

print("Tổng điểm hiện tại của khách hàng:", total_points)
#  lỗi code cũ là có biên global nhưng ở trong hàm lại dùng phép gán nên python hiểu đó là biến cục bộ mà cục bộ chưa có giá trị