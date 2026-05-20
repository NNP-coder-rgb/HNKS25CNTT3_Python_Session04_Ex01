total_price = int(input('Nhập tổng tiền hóa đơn ban đầu: '))
print('--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---')

if total_price >= 500000:
    print(f'Số tiền được giảm giá: {total_price * 0.1}')
    print(f'Tổng số tiền khách phải trả: {total_price - total_price * 0.1} VND')
elif total_price < 500000:
    print(f'Khách hàng không được giảm giá')
    print(f'Tổng số tiền khách phải trả: {total_price} VND')