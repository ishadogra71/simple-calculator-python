# SIMPLE CONSOLE CALCULATOR
**A command line  calculator built in Python that performs addition, multiplication , division, modulus, power operations - with input validation, safe error handling, and a session- based calculation history**

## Features
- Support **Six Operation** : Add, Subtract, Multiply, Divide, Power,Modulus
- Input Validation -- keeps asking until the valid ans should not enter
- without crashing, handle division by zero
- **Calculation history** -- keeps the track of calculation done
- Menu driven interface that run continuously until the user  chooses to exit

## Concepts Demonstrated 
- Functions with parameters and return values
- Conditionals(if, not in)
- Loops(while True , break, continue)
- Error handling(try/ except)
- Lists and the .append() method
- enumerate() (for numbering history entries)
- the if __name__ =="__main__": entry-point pattern

## How to Run
```bash
python simple_cal.py
```
## Example Usage
``````
=========> SIMPLE CALCULATOR <========
1 -> ADD
2 -> SUBTRACT
3 -> MULTIPLY
4 -> DIVIDE
5 -> MODULUS
6 -> POWER
7 -> HISTORY
8 -> EXIT
Enter your choice between (1 - 8) : 5
Enter a first number : 54
Enter a second number : 65
Result : 11.0
``````

## Viewing history
```
Enter your choice between (1 - 8) : 7
1  --> MODULUS: 54.0 % 65.0 = 11.0
```
## Project Structure
```
simple-calculator-python/
├── simple_cal.py     # Main program
└── README.md          # Project documentation
```

## Future Improvement
- Save history permanently to a file(CSV/JSON), it useful in between sessions
- Add a graphical interface(Tkinter)
- Add more advanced operations(sqrt root, trigonometry)

## Author
**Isha Dogra**

GitHub: https://github.com/ishadogra71

LinkedIn :www.linkedin.com/in/isha-dogra-680375291
