students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]

def menu():
    print('===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====');
    print('1. Hiển thị danh sách học viên')
    print('2. Thêm học viên mới')
    print('3. Cập nhật điểm thi theo mã học viên')
    print('4. Đánh giá học lực của toàn bộ học viên')
    print('5. Thoát chương trình')


def display_students(student_list):
    if len(student_list) == 0 :
        print('Danh sách trống');
    print('=====Danh sách sinh viên====');
    for i in range(0,len(student_list)):
        print(f'{i+1}. Mã: {student_list[i]['student_id']} | Tên: {student_list[i]['name']} | Toán: {student_list[i]['math_score']} | Anh: {student_list[i]['english_score']}')


def add_student(student_list):
    quantity_student = int(input('Hãy nhập số lượng sinh viên cần thêm:'))
    for i in range(0,quantity_student):
        add_student_id = input('Hãy nhập mã sinh viên cần thêm:').upper().strip();
        name_student = input('Hãy nhập tên học viên:').title().strip();
        try:
            math_score = float(input('Hãy nhập điểm toán:'));
        except ValueError:
            print('Điểm phải là số');
            continue
        
        try:   
            english_score = float(input('Hãy nhập điểm tiếng anh:'));
        except ValueError:
            print('Điểm tiếng anh phải là số')
            continue

        if  english_score > 10 or english_score < 0:
            print('Nhập điểm anh không hợp lệ')
            break;
        
        if  math_score > 10 or math_score < 0:
            print('Nhập điểm toán không hợp lệ')
            break;

        else:
            new_list={
                "student_id": add_student_id,
                "name": name_student,
                "math_score": math_score,
                "english_score": english_score
            }

            student_list.append(new_list);
            
            print('Thêm thành công')

def update_score(student_list):

    flag=False;
    search_id = input('Bạn hãy nhập id cần tìm:').strip().upper();
    while True:
        try:
            math_score_update = float(input('Hãy nhập điểm toán:'));
        except ValueError:
            print('Điểm phải là số');
            continue;
    
        try:   
            english_score_update = float(input('Hãy nhập điểm tiếng anh:'));
        except ValueError:
            print('Điểm tiếng anh phải là số');
            continue;
    
        if  english_score_update > 10 or english_score_update < 0:
            print('Nhập điểm anh không hợp lệ')
            continue
        
        if  math_score_update > 10 or math_score_update < 0:
            print('Nhập điểm toán không hợp lệ')
            continue

        else:
            break;

            

    
    for i in range(0,len(student_list)):
        if(search_id == student_list[i]['student_id']):
            flag=True;
            student_list[i]['math_score'] = math_score_update
            student_list[i]['english_score'] = english_score_update
            print('Cập nhập thành công')
            break;
    
    else:
        print('Không tìm thấy')
            


        

def evaluate_students(student_list):
    rank='';
    average=0;
    print('Danh sách sau khi xếp loại')
    for i in range(0,len(student_list)):
        average =(student_list[i]['math_score'] + student_list[i]['english_score'])/2;
        if average >= 8.0:
            rank='Giỏi';
        if average >= 6.5 and average < 8.0:
            rank= 'Khá';
        if average >= 5.0 and average < 6.5:
            rank ='Trung bình';
        if average < 5:
           rank = 'Yếu'
    
        print(f'Mã : {student_list[i]['student_id']} | Tên:{student_list[i]['name']} | DTB: {average} | Xếp loại: {rank}')


while True:
    menu()
    choice = input('Hãy nhập chức năng bạn muốn chọn:');

    match choice:
        case '1':
            display_students(students);

        case '2':
            add_student(students);

        case '3':
            update_score(students);

        case '4':
            evaluate_students(students);