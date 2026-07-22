# калькулятор
import os

# файл для записи
filename = "history.txt"

# функция сложения
def summa(a, b):
    return a + b

# функция вычитания  
def minus(a, b):
    return a - b

# функция умножения
def umnoz(a, b):
    return a * b

# функция деления
def delen(a, b):
    if b == 0:
        raise Exception("нельзя делить на 0")
    return a / b

# контекстный менеджер для записи в файл
class Writer():
    def __init__(self, name):
        self.name = name
        self.f = None
    
    def __enter__(self):
        self.f = open(self.name, "a")
        return self.f
    
    def __exit__(self, x, y, z):
        if self.f:
            self.f.close()

# главная программа
print("КАЛЬКУЛЯТОР")
print("1 - сложить")
print("2 - отнять")
print("3 - умножить")
print("4 - поделить")
print("0 - выход")

while True:
    try:
        choice = input("\nвыбор: ")
        
        if choice == "0":
            print("пока")
            break
        
        if choice not in ["1", "2", "3", "4"]:
            print("неправильный выбор!")
            continue
        
        x = input("первое число: ")
        y = input("второе число: ")
        
        # конвертируем в числа
        try:
            num1 = float(x)
            num2 = float(y)
        except:
            print("это не числа!")
            continue
        
        res = 0
        
        # делаем операцию
        if choice == "1":
            res = summa(num1, num2)
            op = "+"
        elif choice == "2":
            res = minus(num1, num2)
            op = "-"
        elif choice == "3":
            res = umnoz(num1, num2)
            op = "*"
        elif choice == "4":
            try:
                res = delen(num1, num2)
                op = "/"
            except Exception as e:
                print("ошибка:", e)
                continue
        
        # выводим результат
        result_str = str(num1) + " " + op + " " + str(num2) + " = " + str(res)
        print("результат:", result_str)
        
        # записываем в файл через контекстный менеджер
        try:
            with Writer(filename) as f:
                f.write(result_str + "\n")
        except:
            print("не получилось записать в файл")
            
    except KeyboardInterrupt:
        print("\nпрервано")
        break
    except Exception as e:
        print("какая-то ошибка:", e)

print("программа завершена")