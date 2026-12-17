import pandas as pd
from pathlib import Path
from datetime import datetime

BASE = Path(__file__).parent
PATIENTS = BASE / 'patients.csv'
DOCTORS = BASE / 'doctors.csv'
APPOINTMENTS = BASE / 'appointments.csv'

# Create CSV files automatically when the program runs for the first time.
for file, columns in {
    PATIENTS: ['patient_id', 'name', 'age', 'phone'],
    DOCTORS: ['doctor_id', 'name', 'specialization'],
    APPOINTMENTS: ['appointment_id', 'patient_id', 'doctor_id', 'date', 'time', 'status']
}.items():
    if not file.exists():
        pd.DataFrame(columns=columns).to_csv(file, index=False)


def read_data(file):
    return pd.read_csv(file, dtype=str, keep_default_na=False)


def save_data(data, file):
    data.to_csv(file, index=False)


def next_id(prefix, ids):
    nums = [int(x[len(prefix):]) for x in ids
            if x.upper().startswith(prefix) and x[len(prefix):].isdigit()]
    return f'{prefix}{max(nums, default=0) + 1:03d}'


def patient_exists(patient_id):
    data = read_data(PATIENTS)
    return (data.patient_id.str.upper() == patient_id.upper()).any()


def doctor_exists(doctor_id):
    data = read_data(DOCTORS)
    return (data.doctor_id.str.upper() == doctor_id.upper()).any()


def add_patient():
    data = read_data(PATIENTS)
    name = input('Patient name: ').strip()
    age = input('Patient age: ').strip()
    phone = input('Phone number: ').strip()
    if not name or not age.isdigit() or not phone or not 1 <= int(age) <= 120:
        print('Enter a name, a valid age (1-120), and a phone number.')
        return
    pid = next_id('P', data.patient_id)
    row = pd.DataFrame([[pid, name, age, phone]], columns=data.columns)
    save_data(pd.concat([data, row], ignore_index=True), PATIENTS)
    print('Patient registered. Patient ID:', pid)


def show_patients():
    data = read_data(PATIENTS)
    print(data.to_string(index=False) if not data.empty else 'No patients found.')


def add_doctor():
    data = read_data(DOCTORS)
    name = input('Doctor name: ').strip()
    specialty = input('Specialization: ').strip()
    if not name or not specialty:
        print('Please complete all fields.')
        return
    did = next_id('D', data.doctor_id)
    row = pd.DataFrame([[did, name, specialty]], columns=data.columns)
    save_data(pd.concat([data, row], ignore_index=True), DOCTORS)
    print('Doctor added. Doctor ID:', did)


def show_doctors():
    data = read_data(DOCTORS)
    print(data.to_string(index=False) if not data.empty else 'No doctors found.')


def book_appointment():
    if read_data(PATIENTS).empty or read_data(DOCTORS).empty:
        print('Please register a patient and add a doctor first.')
        return
    pid = input('Patient ID: ').strip().upper()
    did = input('Doctor ID: ').strip().upper()
    if not patient_exists(pid):
        print('Patient ID not found.')
        return
    if not doctor_exists(did):
        print('Doctor ID not found.')
        return
    day = input('Appointment date (YYYY-MM-DD): ').strip()
    clock = input('Appointment time (HH:MM, 24-hour): ').strip()
    try:
        datetime.strptime(day, '%Y-%m-%d')
        datetime.strptime(clock, '%H:%M')
    except ValueError:
        print('Invalid date or time format.')
        return

    data = read_data(APPOINTMENTS)
    busy = ((data.doctor_id.str.upper() == did) & (data.date == day) &
            (data.time == clock) & (data.status == 'Booked'))
    if busy.any():
        print('This doctor already has a booked appointment at that time.')
        return
    aid = next_id('A', data.appointment_id)
    row = pd.DataFrame([[aid, pid, did, day, clock, 'Booked']], columns=data.columns)
    save_data(pd.concat([data, row], ignore_index=True), APPOINTMENTS)
    print('Appointment booked. Appointment ID:', aid)


def show_appointments():
    appointments = read_data(APPOINTMENTS)
    if appointments.empty:
        print('No appointments found.')
        return
    patients = read_data(PATIENTS)[['patient_id', 'name']].rename(columns={'name': 'patient_name'})
    doctors = read_data(DOCTORS)[['doctor_id', 'name']].rename(columns={'name': 'doctor_name'})
    report = appointments.merge(patients, on='patient_id', how='left')
    report = report.merge(doctors, on='doctor_id', how='left')
    print(report.to_string(index=False))


def cancel_appointment():
    data = read_data(APPOINTMENTS)
    if data.empty:
        print('No appointments found.')
        return
    aid = input('Appointment ID to cancel: ').strip().upper()
    match = data.appointment_id.str.upper() == aid
    if not match.any():
        print('Appointment ID not found.')
        return
    if (data.loc[match, 'status'] == 'Cancelled').all():
        print('Appointment is already cancelled.')
        return
    data.loc[match, 'status'] = 'Cancelled'
    save_data(data, APPOINTMENTS)
    print('Appointment cancelled.')


def main():
    while True:
        print('\n========== HOSPITAL MANAGEMENT SYSTEM ==========')
        print('1. Register patient')
        print('2. Show patients')
        print('3. Add doctor')
        print('4. Show doctors')
        print('5. Book appointment')
        print('6. Show appointments')
        print('7. Cancel appointment')
        print('8. Exit')
        choice = input('Choose (1-8): ').strip()
        if choice == '1':
            add_patient()
        elif choice == '2':
            show_patients()
        elif choice == '3':
            add_doctor()
        elif choice == '4':
            show_doctors()
        elif choice == '5':
            book_appointment()
        elif choice == '6':
            show_appointments()
        elif choice == '7':
            cancel_appointment()
        elif choice == '8':
            print('Thank you for using the system.')
            break
        else:
            print('Invalid choice. Select 1 to 8.')


if __name__ == '__main__':
    main()
