initial_money = int(input('Nhập tổng số tiền hóa đơn ban đầu: '))
if initial_money <=0 :
    print('Số tiền nhập vào không hợp lí !!!')
else:
    if 0 < initial_money < 500000:
        final_money = initial_money
        sale = 0
    else:
        final_money = initial_money * 0.9
        sale = initial_money * 0.1
    print('--------------- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---------------')
    print('Số tiền được giảm giá:', sale)
    print('Tổng tiền khách phải trả:', final_money)