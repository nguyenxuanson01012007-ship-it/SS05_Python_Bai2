students = [
	[30, 25, 28],
	[20, 22, 18],
	[35, 32, 30]
]


for branch in range(len(students)):
    total_students=0
    for classroom in range(len(students[branch])):
        total_students+=students[branch][classroom]
    print(f'chi nhánh{branch+1}: {total_students} học viên')

#Chương trình bị sai vì biến total_students không được đặt lại về 0 sau mỗi chi nhánh.

#Do đó:
#Chi nhánh 1 đúng 83 học viên.
#Chi nhánh 2 bị cộng thêm 83 của Chi nhánh 1 nên thành 143.
#Chi nhánh 3 tiếp tục cộng dồn nên thành 240.

#Tức là hệ thống đang cộng dồn tất cả chi nhánh thay vì tính riêng từng chi nhánh.