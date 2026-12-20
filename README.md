
# Student Grade Management and Analytics System

## Overview

A Python-based command-line application designed to manage student records and analyze academic performance across four subjects: Physics, Calculus, Programming, and Chemistry.

This project was developed individually to apply fundamental software engineering concepts, data structures, and problem-solving skills.

## Features

- Student registration and record management.
- Individual academic grade reports.
- Group average calculation.
- Highest-performing student identification.
- Passed and failed student classification.
- Average grade calculation by subject.
- Grade modification and automatic average recalculation.
- Student record deletion.
- Grade validation and duplicate record prevention.

## Technologies

- Python 3
- Python Standard Library

## Technical Concepts

- Data structures: dictionaries, lists, and tuples.
- CRUD operations (Create, Read, Update, Delete).
- Modular programming.
- Input validation.
- Data processing and statistical calculations.
- Command-line interface (CLI).
- Control flow and iterative algorithms.

## Project Structure

| File | Description |
| --- | --- |
| main.py | Application source code |
| README.md | Project documentation |

## How to Run

### Requirements

- Python 3 installed.

### Execution

Run the following command in your terminal:

```bash
python main.py
```

Select an option from the interactive menu to manage student records or analyze academic performance.


## Example Output

### Student Registration

```text
Cual es el nombre del alumno: Alex
Escribe tu calificación en orden (Física, Cálculo, Programación, Química).
Escribe tu calificacion: 90
Escribe tu calificacion: 85
Escribe tu calificacion: 100
Escribe tu calificacion: 95
```

### Individual Grade Report

```text
Física: 90.0
Cálculo: 85.0
Programación: 100.0
Química: 95.0
Promedio: 92.5 (aprobado)
```

### Average Grade by Subject

```text
Física: 90.0, Cálculo: 85.0, Programación: 100.0, Química: 95.0
```


## Current Limitations

- Student records are stored in memory.
- Data is not retained after closing the application.
- Non-numeric inputs may cause execution errors.

## Future Improvements

- Persistent data storage using JSON.
- Exception handling for invalid inputs.
- Improved data structure efficiency.
- Automated unit testing.
- Graphical user interface (GUI).

## Author

Luis Enrique Ruiz Olivarría

Computer Science and Technology Student
