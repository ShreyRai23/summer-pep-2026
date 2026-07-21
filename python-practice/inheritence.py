class car: 
    def __init__(self, name, model, year): 
        self.name = name 
        self.model = model 
        self.year = year 

    def display(self): 
        print("Car Name: ", self.name, "Model: ",self.model, "Year: ", self.year)
       

class electric_car(car): 
    def __init__(self, name, model, year, battery): 
        super().__init__(name, model, year) 
        self.battery = battery 

    def display(self): 
        super().display() 
        self.battery.display() 

class battery: 
    def __init__(self, battery): 
        self.battery = battery 

    def display(self): 
        print("Battery Size: ", self.battery) 
        
    def get_range(self): 
        if self.battery == 40: 
            range = 150
        elif self.battery == 60:
            range = 225
        else: 
            range = 300
        print("This car can go approximately ", range, " miles on a full charge.")                  
        
        
tesla = electric_car("Tesla", "Model S", 2020, "100 kWh")
tesla.display()  
tesla_battery = battery("100 kWh")
tesla_battery.display()    
         
        