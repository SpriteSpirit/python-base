# <<---------- Типы данных. Приведение типов ---------->>
# Переменные бывают 2-х видов: изменяемые (mutable) и неизменяемые (immutable)
# Неизменяемый (immutable) — нельзя изменить после создания - как надпись на камне: высекли и не меняется
# Изменяемый (mutable) — можно изменить после создания - как доска для рисования: стер и перерисовал

text = "hello world"                                            # строка - неизменяемый тип
whole_number = 2                                                # целое число - неизменяемый тип
float_number = 3.14                                             # число с десятичной точкой - неизменяемый тип
is_bool = True                                                  # булево значение (Истина/Ложь) - неизменяемый тип
fruits = ["apple", "banana", "cherry"]                          # список - изменяемый тип
gifts = ("bag", "flower", "phone")                              # кортеж - неизменяемый тип
countries = {"Russia", "USA", "Britain", "France", "Germany"}   # множество - изменяемый тип
empty = None                                                    # NoneType (отсутствие значения) - неизменяемый тип
minecraft = {                                                   # словарь - изменяемый тип
    "name": "Minecraft",
    "release": 2009,
    "main character": "Steve",
    "developer": "Mojang Studios",
    "genre": "sandbox",
}

# функция type() выводит тип переданного объекта
print(type(text))           # <class 'str'>
print(type(whole_number))   # <class 'int'>
print(type(float_number))   # <class 'float'>
print(type(is_bool))        # <class 'bool'>
print(type(fruits))         # <class 'list'>
print(type(gifts))          # <class 'tuple'>
print(type(countries))      # <class 'set'>
print(type(empty))          # <class 'NoneType'>
print(type(minecraft))      # <class 'dict'>

# функции для преобразования типов: строку превратить в число и наоборот
str()
int()
float()
bool()
list()
tuple()
set()
dict()

text_number = "5"                   # '5' - строка/текст
int_number = int(text_number)       # 5 - целое число
float_number = float(text_number)   # 5.0 - число с плавающей точкой

is_open = True
print(bool(is_open))        # 1

is_open = False
print(bool(is_open))        # 0

python_label = "Python"
print(list(python_label))   # ['P', 'y', 't', 'h', 'o', 'n']


# округление и вывод чисел с десятичной точкой (пример: 2 знака после точки)
from decimal import Decimal, ROUND_DOWN


float_dot_number = 2.369

# <<------------- Варианты с округлением ------------->
print('{:.2f}'.format(float_dot_number))        # 2.37
print(round(float_dot_number, 2))               # 2.37
print(f"{float_dot_number:.2f}")                # 2.37

# <<------------- Варианты без округления ------------->
# математический вариант
print(f"{int(float_dot_number * 100) / 100}")   # 2.36

# вариант со строками
str_float = str(float_dot_number)
cut_float = ""
dot = str_float.find(".")

if dot != -1:
    cut_float = str_float[:dot + 3]             # точка + 2 цифры
else:
    cut_float = str_float

print(f"{cut_float}")                           # 2.36

# при помощи класса Decimal
by_decimal = Decimal(float_dot_number).quantize(Decimal('0.00'), rounding=ROUND_DOWN)
print(by_decimal)                               # 2.36
