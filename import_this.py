class Dog:
    def __init__(self, name='dog'):
        self.__age = 10
        self.__name = name

    def set_name(self, name):
        self.__name = name

    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    def __str__(self):
        return "dog name: {} ".format(self.get_name()) + "dog age: {}".format(self.get_age())