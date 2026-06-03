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

def display_students(student_list):
    if len(student_list) == 0:
        print("Danh sách học viên hiện đang trống")
    else:
        for index, student in enumerate(student_list):
            print(f"{index + 1}. Mã: {student['student_id']} | Tên: {student['name']} | Toán: {student['math_score']} | Anh: {student['english_score']}")

def find_student_by_id(student_id, list_student):
    for i in list_student:
        if student_id == i["student_id"]:
            return True
    return False

def validate_score(score_input):
    if score_input.replace(".", "").isdigit() == True:
        score = float(score_input)
        if score >= 0 and score <= 10:
            return True
    print("Điểm không hợp lệ, phải là số từ 0 đến 10")
    return False

def add_student(student_list):
    while True:
        student_id = input("Nhập mã học viên: ").strip().upper()
        if find_student_by_id(student_id, student_list) == True:
            print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
            continue
        name_new = input("Nhập tên học viên mới: ").strip().title()
        if name_new == "":
            print("Tên học viên không được để trống, vui lòng nhập lại!")
            continue
        while True:
            math_new = input("Nhập điểm Toán: ")
            if validate_score(math_new) == False:
                continue
            eng_new = input("Nhập điểm Tiếng Anh: ")
            if validate_score(eng_new) == False:
                continue
            student_list.append({
                "student_id": student_id,
                "name": name_new,
                "math_score": float(math_new),
                "english_score": float(eng_new)
            })
            print("Đã thêm thành công học viên mới")
            break
        break

def find_student_by_id_1(student_list, student_id):
    for i in range(len(student_list)):
            if student_list[i]["student_id"] == student_id:
                return i
    return -1
def update_score(student_list):
    student_id = input("Nhập mã học viên cần cập nhật: ").strip().upper()
    index = find_student_by_id(student_list, student_id)
    if index == -1:
        print(f"Không tìm thấy học viên mang mã {student_id}!")
        return
    while True:
        math_score = input("Nhập điểm Toán mới: ")
        if validate_score(math_score):
            math_score = float(math_score)
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")

    while True:
        english_score = input("Nhập điểm Anh mới: ")
        if validate_score(english_score):
            english_score = float(english_score)
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")
    student_list[index]["math_score"] = math_score
    student_list[index]["english_score"] = english_score
    print("Cập nhật điểm thành công!")

def get_rank(average_score):
    if average_score >= 8.0:
        return "Giỏi"
    elif average_score >= 6.5 and average_score < 8.0:
        return "Khá"
    elif average_score >= 5.0 and average_score < 6.5:
        return "Trung bình"
    else:
        return "Yếu"

def evaluate_students(student_list):
    if len(student_list) == 0:
        print("Danh sách học viên hiện đang trống")
    else:
        for student in student_list:
            avg = (student["math_score"] + student["english_score"]) / 2
            rank = get_rank(avg)
            print(f"Mã: {student['student_id']} | Tên: {student['name']} | ĐTB: {avg:.2f} | Xếp loại: {rank}")

def main():
    while True:
        print("""
===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====
1. Hiển thị danh sách học viên
2. Thêm học viên mới
3. Cập nhật điểm thi theo mã học viên
4. Đánh giá học lực của toàn bộ học viên
5. Thoát chương trình
        """)
        choice = input("Mời bạn nhập lựa chọn (1-5): ")
        if choice.isdigit() == False:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
            continue
        choice = int(choice)
        match choice:
            case 1:
                display_students(students)
            case 2:
                add_student(students)
            case 3:
                update_score(students)
            case 4:
                evaluate_students(students)
            case 5:
                print("Cảm ơn bạn đã sử dụng hệ thống!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

main()