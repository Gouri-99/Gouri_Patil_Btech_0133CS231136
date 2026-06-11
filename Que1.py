class Employee:
    __salary = 50000
    def increment(self):
        self.__salary +=10000

    def deduct(self):
        self.__salary -= 5000

    def get_salary(self):
        print(f"Salary of the employee is{self.__salary}")

e = Employee()
e.increment()
e.deduct()
e.get_salary()

d = Employee()
d.increment()
d.deduct()
d.get_salary()

           