# Python OOP – 10 Programs Using For Loops


# Task 1: Student Management System

class Student:

    institute = "GantaSoft"

    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def display_details(self):
        print("Institute:", Student.institute)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)


n = int(input("Enter number of students: "))

for i in range(n):
    input_name = input("Enter name: ")
    input_age = int(input("Enter age: "))
    input_course = input("Enter course: ")

    s = Student(input_name, input_age, input_course)
    s.display_details()
    print()


# Task 2: Bank Account

class BankAccount:

    bank_name = "Indian Bank"

    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance")

    def display_balance(self):
        print("Bank:", BankAccount.bank_name)
        print("Account Holder:", self.account_holder)
        print("Balance:", self.balance)


n = int(input("Enter number of accounts: "))

for i in range(n):
    input_name = input("Enter account holder name: ")
    input_balance = float(input("Enter balance: "))

    s = BankAccount(input_name, input_balance)

    deposit_amount = float(input("Enter deposit amount: "))
    s.deposit(deposit_amount)

    withdraw_amount = float(input("Enter withdrawal amount: "))
    s.withdraw(withdraw_amount)

    s.display_balance()
    print()


# Task 3: Employee Salary Management

class Employee:

    company_name = "ABC Company"

    def __init__(self, name, salary, department):
        self.name = name
        self.salary = salary
        self.department = department

    def calculate_annual_salary(self):
        bonus = 10000
        annual_salary = (self.salary * 12) + bonus
        return annual_salary

    def display_details(self):
        print("Company:", Employee.company_name)
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("Department:", self.department)
        print("Annual Salary:", self.calculate_annual_salary())


n = int(input("Enter number of employees: "))

for i in range(n):
    input_name = input("Enter employee name: ")
    input_salary = float(input("Enter salary: "))
    input_department = input("Enter department: ")

    s = Employee(input_name, input_salary, input_department)
    s.display_details()
    print()


# Task 4: E-Commerce Product

class Product:

    store_name = "Amazon"

    def __init__(self, product_name, price, quantity):
        self.product_name = product_name
        self.price = price
        self.quantity = quantity

    def display_product(self):
        print("Store:", Product.store_name)
        print("Product:", self.product_name)
        print("Price:", self.price)
        print("Quantity:", self.quantity)

    def calculate_total_price(self):
        total = self.price * self.quantity
        print("Total Price:", total)


n = int(input("Enter number of products: "))

for i in range(n):
    input_name = input("Enter product name: ")
    input_price = float(input("Enter price: "))
    input_quantity = int(input("Enter quantity: "))

    s = Product(input_name, input_price, input_quantity)

    s.display_product()
    s.calculate_total_price()
    print()


# Task 5: Hospital Patient Management

class Patient:

    hospital_name = "Apollo Hospital"

    def __init__(self, patient_name, age, disease):
        self.patient_name = patient_name
        self.age = age
        self.disease = disease

    def display_patient(self):
        print("Hospital:", Patient.hospital_name)
        print("Patient Name:", self.patient_name)
        print("Age:", self.age)
        print("Disease:", self.disease)


n = int(input("Enter number of patients: "))

for i in range(n):
    input_name = input("Enter patient name: ")
    input_age = int(input("Enter age: "))
    input_disease = input("Enter disease: ")

    s = Patient(input_name, input_age, input_disease)

    s.display_patient()
    print()


# Task 6: Library Management

class Book:

    library_name = "City Library"

    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def display_book(self):
        print("Library:", Book.library_name)
        print("Title:", self.title)
        print("Author:", self.author)
        print("Price:", self.price)

    def discount_price(self):
        discount = 10
        final_price = self.price - (self.price * discount / 100)
        print("Final Price:", final_price)


n = int(input("Enter number of books: "))

for i in range(n):
    input_title = input("Enter book title: ")
    input_author = input("Enter author name: ")
    input_price = float(input("Enter book price: "))

    s = Book(input_title, input_author, input_price)

    s.display_book()
    s.discount_price()
    print()


# Task 7: Food Delivery Application

class FoodOrder:

    delivery_app = "Swiggy"

    def __init__(self, customer_name, food_item, price):
        self.customer_name = customer_name
        self.food_item = food_item
        self.price = price

    def display_order(self):
        print("Delivery App:", FoodOrder.delivery_app)
        print("Customer:", self.customer_name)
        print("Food Item:", self.food_item)
        print("Price:", self.price)

    def calculate_bill(self):
        delivery_charges = 40
        total_bill = self.price + delivery_charges
        print("Delivery Charges:", delivery_charges)
        print("Total Bill:", total_bill)


n = int(input("Enter number of orders: "))

for i in range(n):
    input_name = input("Enter customer name: ")
    input_food = input("Enter food item: ")
    input_price = float(input("Enter food price: "))

    s = FoodOrder(input_name, input_food, input_price)

    s.display_order()
    s.calculate_bill()
    print()


# Task 8: Vehicle Management

class Vehicle:

    showroom_name = "Hyderabad Motors"

    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def display_vehicle(self):
        print("Showroom:", Vehicle.showroom_name)
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Price:", self.price)


n = int(input("Enter number of vehicles: "))

for i in range(n):
    input_brand = input("Enter brand: ")
    input_model = input("Enter model: ")
    input_price = float(input("Enter price: "))

    s = Vehicle(input_brand, input_model, input_price)

    s.display_vehicle()
    print()


# Task 9: Course Enrollment System

class Course:

    institute_name = "GantaSoft"

    def __init__(self, course_name, duration, fee):
        self.course_name = course_name
        self.duration = duration
        self.fee = fee

    def display_course(self):
        print("Institute:", Course.institute_name)
        print("Course:", self.course_name)
        print("Duration:", self.duration)
        print("Fee:", self.fee)

    def calculate_discount(self):
        discount = 10
        final_fee = self.fee - (self.fee * discount / 100)
        print("Final Fee:", final_fee)


n = int(input("Enter number of courses: "))

for i in range(n):
    input_name = input("Enter course name: ")
    input_duration = input("Enter duration: ")
    input_fee = float(input("Enter fee: "))

    s = Course(input_name, input_duration, input_fee)

    s.display_course()
    s.calculate_discount()
    print()


# Task 10: ATM Machine

class ATM:

    bank_name = "Indian Bank"

    def __init__(self, customer_name, balance, pin):
        self.customer_name = customer_name
        self.balance = balance
        self.pin = pin

    def check_balance(self):
        print("Customer:", self.customer_name)
        print("Bank:", ATM.bank_name)
        print("Balance:", self.balance)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance")

    def deposit(self, amount):
        self.balance = self.balance + amount
        print("Deposited:", amount)


n = int(input("Enter number of customers: "))

for i in range(n):
    input_name = input("Enter customer name: ")
    input_balance = float(input("Enter balance: "))
    input_pin = int(input("Enter PIN: "))

    s = ATM(input_name, input_balance, input_pin)

    deposit_amount = float(input("Enter deposit amount: "))
    s.deposit(deposit_amount)

    withdraw_amount = float(input("Enter withdrawal amount: "))
    s.withdraw(withdraw_amount)

    s.check_balance()
    print()

