class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount

    def withdraw(self, amount):
        if self.__balance >= amount:
            self.__balance -= amount
        else:
            print("Недостаточно средств")

    def get_balance(self):
        return self.__balance


acc = BankAccount(1000)

acc.deposit(500)

acc.withdraw(200)

print(acc.get_balance()) 






class Product:
    def __init__(self, name, price):
        self.__name = name
        self.__price = price

    @property
    def name(self):
        return self.__name

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, price):
        if price >= 0:
            self.__price = price
        else:
            print("Цена не может быть отрицательной")

    def info(self):
        return f"Товар: {self.__name}, Цена: {self.__price}"


item = Product("Яблоко", 10)

item.price = -5  

item.price = 15
print(item.info())  





class User:
    def __init__(self, login, password):
        self.__login = login
        self.__password = password

    def check_password(self, password):
        return self.__password == password

    def change_password(self, old, new):
        if self.__password == old:
            self.__password = new


u = User("beks", "1234")

print(u.check_password("1234")) 

u.change_password("1234", "abcd")

print(u.check_password("abcd")) 





class Animal:
    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        return "Гав"

class Cat(Animal):
    def speak(self):
        return "Мяу"

class Cow(Animal):
    def speak(self):
        return "Муу"

animals = [Dog(), Cat(), Cow()]

for animal in animals:
    print(animal.speak())







class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


shapes = [Circle(5), Rectangle(4, 6)]

for s in shapes:
    print(s.area())




class Bird:
    def fly(self):
        print("Птица летит")

class Airplane:
    def fly(self):
        print("Самолет летит")

def make_it_fly(obj):
    obj.fly()

bird = Bird()
plane = Airplane()

make_it_fly(bird)
make_it_fly(plane)




class Payment:
    def pay(self, amount):
        pass
    
class CashPayment(Payment):
    def pay(self, amount):
        print(f"Оплата наличными {amount} сом")
    
class CardPayment(Payment):
    def pay(self, amount):
        print(f"Оплата картой {amount} сом")
    
class CryptoPayment(Payment):
    def pay(self, amount):
        print(f"Оплата криптой {amount} сом")

payments = [CashPayment(), CardPayment(), CryptoPayment()]

for payment in payments:
    payment.pay(100)

