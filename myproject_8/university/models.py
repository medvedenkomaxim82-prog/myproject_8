from django.db import models

# 1️⃣ Група студента
class StudentGroup(models.Model):
    group_number = models.CharField(max_length=10, unique=True, verbose_name="Номер групи")
    motto = models.CharField(max_length=100, blank=True, verbose_name="Гасло групи")
    meeting_room = models.CharField(max_length=50, blank=True, verbose_name="Кабінет зборів")
    curator_name = models.CharField(max_length=100, blank=True, verbose_name="Куратор групи")

    def __str__(self):
        return f"Група {self.group_number}"

# 2️⃣ Студент
class Student(models.Model):
    first_name = models.CharField(max_length=50, verbose_name="Ім'я")
    last_name = models.CharField(max_length=50, verbose_name="Прізвище")
    student_card_number = models.CharField(max_length=20, unique=True, verbose_name="Номер студентської карти")
    email = models.EmailField(unique=True, verbose_name="Електронна пошта")
    date_of_birth = models.DateField(null=True, blank=True, verbose_name="Дата народження")
    group = models.ForeignKey(StudentGroup, on_delete=models.SET_NULL, null=True, related_name="students", verbose_name="Група")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

# 3️⃣ Карта бібліотеки
class LibraryCard(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE, related_name="library_card", verbose_name="Студент")
    issue_date = models.DateField(verbose_name="Дата видачі")
    expiration_date = models.DateField(verbose_name="Дата закінчення")
    price = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="Ціна")
    status = models.CharField(max_length=20, default="active", verbose_name="Статус карти")

    def __str__(self):
        return f"Карта №{self.id} ({self.student.last_name})"

# 4️⃣ Література бібліотеки
class Literature(models.Model):
    title = models.CharField(max_length=150, verbose_name="Назва")
    genre = models.CharField(max_length=50, verbose_name="Жанр")
    author = models.CharField(max_length=100, verbose_name="Автор")
    publish_date = models.DateField(verbose_name="Дата видання")
    year = models.IntegerField(verbose_name="Рік видання")
    available_copies = models.IntegerField(default=1, verbose_name="Кількість примірників")
    isbn = models.CharField(max_length=20, unique=True, verbose_name="ISBN")

    def __str__(self):
        return f"{self.title} ({self.author})"

# 5️⃣ Процес взяття книги
class BookBorrowing(models.Model):
    library_card = models.ForeignKey(LibraryCard, on_delete=models.CASCADE, related_name="borrowings", verbose_name="Карта бібліотеки")
    literature = models.ForeignKey(Literature, on_delete=models.CASCADE, related_name="borrowed_books", verbose_name="Література")
    borrow_date = models.DateField(auto_now_add=True, verbose_name="Дата взяття книги")
    return_date = models.DateField(null=True, blank=True, verbose_name="Дата повернення")
    librarian_name = models.CharField(max_length=100, verbose_name="ПІБ бібліотекаря")

    def __str__(self):
        return f"{self.literature.title} — {self.library_card.student.last_name}"
