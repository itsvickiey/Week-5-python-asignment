# Base Class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def device_info(self):
        return f"{self.brand} {self.model}"

# Inherited Class
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)  # Inheriting attributes from Device
        self.storage = storage
        self.battery = battery

    def call(self, number):
        print(f"📞 Calling {number} from {self.brand} {self.model}...")

    def charge(self):
        print(f"🔋 Charging {self.brand} {self.model}... Battery at {self.battery}%")

# Create Smartphone objects
phone1 = Smartphone("Samsung", "Galaxy S23", "256GB", 85)
phone2 = Smartphone("Apple", "iPhone 14", "128GB", 50)

# Use methods
print(phone1.device_info())
phone1.call("0712345678")
phone2.charge()
