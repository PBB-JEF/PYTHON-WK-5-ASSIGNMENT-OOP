 🎭 Activity 2: Polymorphism Challenge (Python OOP)

## 📝 Overview
This project demonstrates the concept of **Polymorphism** in Python using **vehicles**.  
Polymorphism allows different classes to define the same method (`move()`), but each class provides its **own implementation**.

---

## 📂 Project Structure
Activity2/
│── app.py # Contains the class definitions and polymorphism demo
│── README.md # Documentation



---

## ⚙️ Classes & Features

### 1. `Vehicle` (Parent Class)
- Defines a placeholder method: `move()`

### 2. `Car` (Child Class)
- Overrides `move()` → `"🚗 The car is driving on the road!"`

### 3. `Plane` (Child Class)
- Overrides `move()` → `"✈️ The plane is flying in the sky!"`

### 4. `Boat` (Child Class)
- Overrides `move()` → `"🚤 The boat is sailing on the water!"`

### 5. `Bicycle` (Child Class)
- Overrides `move()` → `"🚴 The bicycle is being pedaled on the street!"`

---

## 🚀 How to Run
1. Open the folder in **VS Code**.  
2. Create a file called `app.py` and paste the code.  
3. Run the program using:
   ```bash
   python app.py


✅ Example Output

🚗 The car is driving on the road!
✈️ The plane is flying in the sky!
🚤 The boat is sailing on the water!
🚴 The bicycle is being pedaled on the street!
🎯 Concept Shown
Polymorphism → All child classes (Car, Plane, Boat, Bicycle) share the same method name move() but each one behaves differently.

This makes the program flexible and scalable since we can add more vehicles easily.

👨‍💻 Author: GEOFFREY ODHIAMBO
📅 Assignment – OOP in Python