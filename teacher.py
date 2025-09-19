class Person:
    def __init__(self, name='Shooki', age=20):
        self.__name = name

        self.__age = age

    def say(self):
        return "Hi :)"

    def __str__(self):
        return "Person {} is {} years old". \
            format(self.__name, self.__age)

    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    def set_name(self, name):
        self.__name = name

    def set_age(self, age):
        self.__age = age


class Teacher(Person):

    def __init__(self, name, age, salary):
        super(Teacher, self).__init__(name, age)
        self.__salary = salary

class Student(Person):

    def __init__(self,name,age,average= 100):
        super(Student,self).__init__(name,age)
        self.__average=100
    def get_average(self):
        return self.__average
    def set_average(self, new):
        self.__average=new

def main():
    teacher = Teacher("joe", 20, 100)
    print(teacher)
    stud = Student("jeff",12)
    stud._Student__average= 19
    print(stud.get_average())


if __name__ == "__main__":
    main()
