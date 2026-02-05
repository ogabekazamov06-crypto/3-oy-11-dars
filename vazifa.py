#Topshiriq_1
# from abc import ABC, abstractmethod

# class Order(ABC):
#     def __init__(self, order_id, price):
#         self.__order_id = order_id
#         self.__price = price

#     @property
#     def order_id(self):
#         return self.__order_id

#     @order_id.setter
#     def order_id(self, value):
#         if not isinstance(value, int):
#             raise ValueError("Order ID butun son bolishi kerak!")
#         self.__order_id = value

#     @order_id.deleter
#     def order_id(self):
#         print(f"Order ID {self.__order_id} ochirildi.")
#         self.__order_id = None

#     # --- price property ---
#     @property
#     def price(self):
#         return self.__price

#     @price.setter
#     def price(self, value):
#         if value < 0:
#             raise ValueError("Narx manfiy bolishi mumkin emas!")
#         self.__price = value

#     @price.deleter
#     def price(self):
#         print(f"Price {self.__price} ochirildi.")
#         self.__price = None

#     @abstractmethod
#     def calculate_total(self):
#         pass

#     def get_order_info(self):
#         return f"Order #{self.order_id} - Total: {self.calculate_total()}"


# class FoodOrder(Order):
#     def __init__(self, order_id, price, service_fee):
#         super().__init__(order_id, price)
#         self.__service_fee = service_fee

#     def calculate_total(self):
#         return self.price + self.__service_fee


# class ElectronicsOrder(Order):
#     def __init__(self, order_id, price, tax_rate):
#         super().__init__(order_id, price)
#         self.__tax_rate = tax_rate

#     def calculate_total(self):
#         return int(self.price * (1 + self.__tax_rate))

# orders = [
#     FoodOrder(101, 120000, 15000),          
#     ElectronicsOrder(102, 2_000_000, 0.225) 
# ]

# for i in orders:
#     print(i.get_order_info())

# orders[0].order_id = 201
# orders[0].price = 200000
# print(orders[0].get_order_info())  
# del orders[0].order_id
# del orders[0].price



#Topsiriq_2

from abc import ABC, abstractmethod

class  Character(ABC):
    def __init__(self,name,health):
        self.__name=name
        self.__health=health
    @property
    def name(self):
        return self.__name
    
    @name.setter
    def name(self,value):
        if isinstance(value,str):
           raise ValueError("Ism matnli blishi kerak talmo")
        self.__name=value
    
    @name.deleter
    def name(self):
         self.__name=None
    
    @property
    def health(self):
        return self.__health
    @health.setter
    def health(self,value):
        if value<0:
            raise ValueError("health manfiy bolmasligi kerak!!!!")
        self.__health=value
    
    @health.deleter
    def health(self):
        self.__health=None
    
    @abstractmethod
    def attack(self):
        pass
    def get_status(self):
       return f"{self.name}ning sogligi {self.health}"
    
class Warrior(Character):
    def attack(self):
        print(f"Warrior {self.name} attacks with sword!")


class Mage(Character):
    def attack(self):
        print(f"Mage {self.name} casts a spell!")


class Archer(Character):
    def attack(self):
        print(f"Archer {self.name} shoots an arrow!")



characters = [
    Warrior("Ali", 100),
    Mage("Vali", 80),
    Archer("Hasan", 90)
]
for char in characters:
    char.attack()
 
            
       
 
        