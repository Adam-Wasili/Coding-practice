class Coffe:
    def __init__(self):
        self.bill = 0
        self.available_tea = {
            "1. Green tea  =k":12,
            "2. Brown tea  =k":15,
            "3. Coffe      =k":12
        }
    def show_menu(self):
        for key, value in self.available_tea.items():
            print(f"{key} : {value}")


    def place_order(self,tea):
        if tea in self.available_tea:
            self.bill += self.available_tea[tea]
            print(" order is placed ")
            print(" Your bill now", self.bill)
        else:
            print(" tea not found")
Hotel = Coffe()
print(" <--Menu:-->")
print(" 1. place your order \n 2. Exit")
while True:
    choice=input(" Enter your choice: ")
    if choice == "1":
        Hotel.show_menu()
        tea=input(" Enter input (1, 2, 3): ")
        if tea == "1":
            Hotel.place_order("Green tea")
        elif tea == "2":
            Hotel.place_order("Brown")
        elif tea == "3":
            Hotel.place_order("Coffe")
        else:
            print("sorry please choose between (1, 2, 3)")
    elif choice == "2":
        print(" Good bye sir have a nice day")
        break
    else:
        print("please choose between (1 and 2)")