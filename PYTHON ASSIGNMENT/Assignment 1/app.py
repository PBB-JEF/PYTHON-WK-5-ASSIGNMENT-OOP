# Parent Class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def device_info(self):
        return f"Device: {self.brand} {self.model}"
    
    def power_on(self):
        return f"{self.brand} {self.model} is powering on..."
    
    def power_off(self):
        return f"{self.brand} {self.model} is shutting down..."


# Child Class (Inheritance)
class Smartphone(Device):
    def __init__(self, brand, model, os, storage):
        # Call parent constructor
        super().__init__(brand, model)
        self.os = os
        self.storage = storage
    
    def install_app(self, app_name):
        return f"Installing {app_name} on {self.brand} {self.model}..."
    
    def device_info(self):
        # Polymorphism: Overriding parent method
        return f"{self.brand} {self.model} | OS: {self.os} | Storage: {self.storage}GB"
    

# Another Child Class
class Laptop(Device):
    def __init__(self, brand, model, ram, processor):
        super().__init__(brand, model)
        self.ram = ram
        self.processor = processor
    
    def run_program(self, program_name):
        return f"Running {program_name} on {self.brand} {self.model}..."
    
    def device_info(self):
        return f"{self.brand} {self.model} | RAM: {self.ram}GB | CPU: {self.processor}"


# Creating objects
phone = Smartphone("Samsung", "Galaxy S24", "Android", 256)
laptop = Laptop("Dell", "XPS 15", 16, "Intel i7")

# Using methods
print(phone.power_on())
print(phone.device_info())
print(phone.install_app("WhatsApp"))

print(laptop.power_on())
print(laptop.device_info())
print(laptop.run_program("Visual Studio Code"))