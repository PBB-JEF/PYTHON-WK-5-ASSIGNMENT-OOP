# 📘 Assignment 1: Design Your Own Class (Python OOP)

## 📝 Overview
This project demonstrates **Object-Oriented Programming (OOP)** concepts in Python.  
I created a parent class `Device` and extended it into two child classes: `Smartphone` and `Laptop`.  
The project showcases:
- **Attributes & Methods**
- **Constructors (`__init__`)**
- **Inheritance**
- **Polymorphism**
- **Encapsulation**

---

## 📂 Project Structure
Assignment1/
│── app.py # Contains the class definitions and usage examples
│── README.md # Documentation



---

## ⚙️ Classes & Features

### 1. `Device` (Parent Class)
- Attributes: `brand`, `model`
- Methods: `device_info()`, `power_on()`, `power_off()`

### 2. `Smartphone` (Child Class)
- Inherits from `Device`
- Extra attributes: `os`, `storage`
- Extra method: `install_app(app_name)`
- Polymorphism: Overrides `device_info()`

### 3. `Laptop` (Child Class)
- Inherits from `Device`
- Extra attributes: `ram`, `processor`
- Extra method: `run_program(program_name)`
- Polymorphism: Overrides `device_info()`

---

## 🚀 How to Run
1. Open the project folder in your VS Code.
2. Run the Python file:
   ```bash
   python app.py
Example Output:


Samsung Galaxy S24 is powering on...
Samsung Galaxy S24 | OS: Android | Storage: 256GB
Installing WhatsApp on Samsung Galaxy S24...
Dell XPS 15 is powering on...
Dell XPS 15 | RAM: 16GB | CPU: Intel i7
Running Visual Studio Code on Dell XPS 15...
🎯 Concepts Shown
Encapsulation → Attributes grouped inside each class.

Inheritance → Smartphone and Laptop extend Device.

Polymorphism → Overriding device_info() in child classes.

Constructors → __init__ ensures each object has unique values.

👨‍💻 Author: GEOFFREY ODHIAMBO
📅 Assignment 1 – OOP in Python



