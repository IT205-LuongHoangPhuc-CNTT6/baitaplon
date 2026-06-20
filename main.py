from book import Book
from student import Student
from library import Library

def main():
    lib = Library()
    while True:
        print("========== LIBRARY MANAGEMENT ==========")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Delete Book")
        print("5. Add Student")
        print("6. View Students")
        print("7. Search Student")
        print("8. Delete Student")
        print("9. Borrow Book")
        print("10. Return Book")
        print("0. Exit")
        
        choice = input()
        match choice:
            case "1":
                b_id = input()
                title = input()
                author = input()
                qty_str = input()
                
                is_valid = qty_str.isdigit() or (qty_str.startswith('-') and qty_str[1:].isdigit())
                if not is_valid:
                    raise Exception("Nhập sai kiểu dữ liệu")
                    
                qty = int(qty_str)
                if qty < 0:
                    raise Exception("Số lượng âm")
                    
                lib.add_book(Book(b_id, title, author, qty))
                
            case "2":
                lib.view_books()
                
            case "3":
                b_id = input()
                book = lib.search_book(b_id)
                if book:
                    print("Đã tìm thấy sách")
                    print(book.show_info())
                else:
                    print("Không tìm thấy thông báo!")
                    
            case "4":
                b_id = input()
                if not lib.delete_book(b_id):
                    print("Không tìm thấy thông báo!")
                    
            case "5":
                s_id = input()
                name = input()
                c_name = input()
                lib.add_student(Student(s_id, name, c_name))
                
            case "6":
                lib.view_students()
                
            case "7":
                s_id = input()
                student = lib.search_student(s_id)
                if student:
                    print(student.show_info())
                else:
                    print("Không tìm thấy thông báo!")
                    
            case "8":
                s_id = input()
                if not lib.delete_student(s_id):
                    print("Không tìm thấy sinh viên hiển thị thông báo!")
                    
            case "9":
                b_id = input()
                lib.borrow_book(b_id)
                
            case "10":
                b_id = input()
                lib.return_book(b_id)
                
            case "0":
                break
                
            case _:
                pass

if __name__ == "__main__":
    main()