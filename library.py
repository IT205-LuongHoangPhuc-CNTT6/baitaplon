class Library:
    def __init__(self):
        self.books = []
        self.students = []

    def add_book(self, book):
        self.books.append(book)

    def view_books(self):
        for book in self.books:
            print(book.show_info())

    def search_book(self, book_id):
        for book in self.books:
            if book.id == book_id:
                return book
        return None

    def delete_book(self, book_id):
        book = self.search_book(book_id)
        if book:
            self.books.remove(book)
            return True
        return False

    def add_student(self, student):
        self.students.append(student)

    def view_students(self):
        for student in self.students:
            print(student.show_info())

    def search_student(self, student_id):
        for student in self.students:
            if student.id == student_id:
                return student
        return None

    def delete_student(self, student_id):
        student = self.search_student(student_id)
        if student:
            self.students.remove(student)
            return True
        return False

    def borrow_book(self, book_id):
        book = self.search_book(book_id)
        if not book:
            raise Exception("Book not found")
        if book.get_quantity() <= 0:
            raise Exception("Số lượng âm")
        book.set_quantity(book.get_quantity() - 1)

    def return_book(self, book_id):
        book = self.search_book(book_id)
        if not book:
            raise Exception("Book not found")
        book.set_quantity(book.get_quantity() + 1)