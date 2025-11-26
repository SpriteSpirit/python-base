class MyClass:

    def __init__(self, value):
        self.value = value

    @staticmethod
    def greet_static(name):
        # Просто функция, не затрагивает класс и объекты
        return f"Hello, {name}"

    @classmethod
    def create_with_default(cls):
        # Создает объект с каким-то дефолтным параметром
        return cls("default")

    def show(self):
        return f"Value is {self.value}"


# Вызовы:
print(MyClass.greet_static("Alice"))  # "Hello, Alice"
obj = MyClass.create_with_default()  # создали объект с value = "default"
print(obj.show())  # "Value is default"
