  
class Appliance:
    def read(self):
        print("------ Smart Washing Machine Setup ------")
        self.brand=input("Enter the appliance brand : ")
        self.power_rating=int(input("Enter power rating (W) : "))
        self.capacity=float(input("Enter capacity (in KG) : "))
        self.status='OFF'
        print('\n---- Menu ----\n1. Turn ON\n2. Turn OFF\n3. Set Wash Mode\n4. Start Washing\n5. Show Appliance Info\n6.Exit')
        print("bleeeh")
        
    def turn_on(self):
        self.status='ON'
        print(f"{self.brand} appliance is now {self.status}")
        
    def turn_off(self):
        self.status='OFF'
        print(f"{self.brand} appliance is now {self.status}")
        
    def show_info(self):
        print(f"Brand : {self.brand}\nPower Rating : {self.power_rating}\nCapacity : {self.capacity}\nStatus : {self.status} ")
        
class WashingMachine(Appliance):

    def set_mode(self):
        self.mode=input('Enter Wash Mode : ')
        print(f"Wash Mode Set To '{self.mode}'")
        
    def start_wash(self):
        if self.status=='ON':
            print(f"Washing {self.capacity}KG load using '{self.mode}' mode....")
        else:
            print(f"Please Turn ON the {self.brand} Appliance")

wash=WashingMachine()
wash.read()

i=True
while i:
    c=int(input('\nEnter Your Choice (1-6) : '))
    if c==1:
        wash.turn_on()
    elif c==2:
        wash.turn_off()
    elif c==3:
        wash.set_mode()
    elif c==4:
        wash.start_wash()
    elif c==5:
        wash.show_info()
    elif c==6:
        print("Exiting Program. Thank you!..")
        i=False
    else:
        print("Invalid Choice")
