# Hospital Management System

A small academic project made with Python and Pandas using procedural programming (functions). It does not use classes, objects or OOP.

## Features
1. Register patients (IDs such as P001).
2. Show patient records.
3. Add doctors and their specializations (IDs such as D001).
4. Show doctor records.
5. Book appointments (IDs such as A001).
6. Show appointments with patient and doctor names.
7. Cancel an appointment.
8. Exit.

## Project files
- `main.py` - Python program
- `patients.csv` - patient name, age and phone
- `doctors.csv` - doctor name and specialization
- `appointments.csv` - patient, doctor, date, time and appointment status
- `requirements.txt` - Pandas requirement

The program creates the CSV files automatically if they do not exist. Records are saved and remain after closing the program.

## Run in VS Code
1. Extract the ZIP file.
2. Open the `Hospital_Management_System` folder in VS Code.
3. Open Terminal > New Terminal.
4. Install Pandas: `python -m pip install -r requirements.txt`
5. Run: `python main.py`

On Windows, use `py main.py` if `python main.py` does not work.

## Quick test
1. Select 1 and add a patient. First patient ID: `P001`.
2. Select 3 and add a doctor. First doctor ID: `D001`.
3. Select 5 and book an appointment using `P001` and `D001`.
4. Select 6 to view the appointment.
5. Select 7 and enter the appointment ID (for example `A001`) to cancel it.
6. Select 8 to exit.

The system accepts IDs in uppercase or lowercase and prevents two booked appointments for the same doctor at the same date and time.

## Programming concepts
Python functions, variables, input, if/elif/else, loops, Pandas DataFrames and CSV reading/writing.

## Important note
This is a learning/demo project, not a real hospital information system. Use fake sample details only. Do not enter real patients' private or medical information. It does not provide medical advice or diagnosis.
