from flask import Flask, render_template, request, redirect, url_for
from config import get_db_connection

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

# -------------------- ADD PATIENT --------------------
@app.route('/add_patient', methods=['GET', 'POST'])
def add_patient():
    if request.method == 'POST':
        # Split full name into first and last name
        full_name = request.form['name'].strip().split(' ', 1)
        first_name = full_name[0]
        last_name = full_name[1] if len(full_name) > 1 else ''
        
        data = (
            request.form['Patient_id'], 
            request.form['Pa_First_name'],
            request.form['Pa_Last_name'],
            request.form['Age'],
            request.form['Disease'],
            request.form['Phone_number'],
            request.form['Address']  
        )
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO Patient (Patient_id, Pa_First_name, Pa_Last_name, Age, Disease, Phone_number, Address)
            VALUES (%s,%s,%s,%s,%s,%s,%s)
        """, data)
        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for('view_patients'))
    return render_template('add_patient.html')

# -------------------- VIEW PATIENTS --------------------
@app.route('/view_patients')
def view_patients():
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM Patient")
    patients = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('view_patients.html', patients=patients)

# -------------------- DELETE PATIENT --------------------
@app.route('/delete_patient/<patient_id>')
def delete_patient(patient_id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM Patient WHERE Patient_id = %s", (patient_id,))
    conn.commit()
    cur.close()
    conn.close()
    return redirect(url_for('view_patients'))

# -------------------- EDIT PATIENT --------------------
@app.route('/edit_patient/<patient_id>', methods=['GET', 'POST'])
def edit_patient(patient_id):
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    
    if request.method == 'POST':        
        data = (
            # request.form['Patient_id'],  
            request.form['Pa_First_name'],
            request.form['Pa_Last_name'],
            request.form['Age'],
            request.form['Disease'],
            request.form['Phone_number'],
            request.form['Address'],
            patient_id  
        )
        cur.execute("""
        UPDATE Patient
        SET Pa_First_name=%s, Pa_Last_name=%s, Age=%s, Disease=%s, Phone_number=%s, Address=%s
        WHERE Patient_id=%s
            """, data)
        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for('view_patients'))
    
    # GET request, fetch patient details
    cur.execute("SELECT * FROM Patient WHERE Patient_id=%s", (patient_id,))
    patient = cur.fetchone()
    cur.close()
    conn.close()
    return render_template('edit_patient.html', patient=patient)



# -------------------- ADD DOCTOR --------------------
@app.route('/add_doctor', methods=['GET', 'POST'])
def add_doctor():
    if request.method == 'POST':
        data = (
            request.form['Doctor_id'],
            request.form['Dr_First_name'],
            request.form['Dr_Last_name'],
            request.form['Age'],
            request.form['Qualifications'],
            request.form['Specialization'],
            request.form['Location'],
            request.form['Fee'],
            request.form['Mobile_number'],
            request.form['Address']
        )
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO Doctor (Doctor_id, Dr_First_name, Dr_Last_name, Age, Qualifications, Specialization, Location, Fee, Mobile_number, Address)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """, data)
        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for('view_doctors'))
    return render_template('add_doctor.html')

# -------------------- VIEW DOCTORS --------------------
@app.route('/view_doctors')
def view_doctors():
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM Doctor")
    doctors = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('view_doctors.html', doctors=doctors)

# -------------------- DELETE DOCTOR --------------------
@app.route('/delete_doctor/<doctor_id>')
def delete_doctor(doctor_id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM Doctor WHERE Doctor_id = %s", (doctor_id,))
    conn.commit()
    cur.close()
    conn.close()
    return redirect(url_for('view_doctors'))

# -------------------- EDIT DOCTOR --------------------
@app.route('/edit_doctor/<doctor_id>', methods=['GET', 'POST'])
def edit_doctor(doctor_id):
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)

    # POST request: update doctor
    if request.method == 'POST':
        data = (
            request.form['Dr_First_name'],
            request.form['Dr_Last_name'],
            request.form['Age'],
            request.form['Qualifications'],
            request.form['Specialization'],
            request.form['Location'],
            request.form['Fee'],
            request.form['Mobile_number'],
            request.form['Address'],
            doctor_id  # old ID for WHERE clause
        )
        cur.execute("""
            UPDATE Doctor
            SET Dr_First_name=%s, Dr_Last_name=%s, Age=%s, Qualifications=%s, 
                Specialization=%s, Location=%s, Fee=%s, Mobile_number=%s, Address=%s
            WHERE Doctor_id=%s
        """, data)
        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for('view_doctors'))

    # GET request: fetch doctor data
    cur.execute("SELECT * FROM Doctor WHERE Doctor_id=%s", (doctor_id,))
    doctor = cur.fetchone()
    cur.close()
    conn.close()
    return render_template('edit_doctor.html', doctor=doctor)



# -------------------- ADD ADMIN --------------------
@app.route('/add_admin', methods=['GET', 'POST'])
def add_admin():
    if request.method == 'POST':
        data = (
            request.form['Admin_id'],
            request.form['Admin_First_name'],
            request.form['Admin_Last_name'],
            request.form['Age'],
            request.form['Email'],
            request.form['Mobile_number'],
            request.form['Address']
        )
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO Admin (Admin_id, Admin_First_name, Admin_Last_name, Age, Email, Mobile_number, Address)
            VALUES (%s,%s,%s,%s,%s,%s,%s)
        """, data)
        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for('view_admins'))
    return render_template('add_admin.html')

# -------------------- VIEW ADMINS --------------------
@app.route('/view_admins')
def view_admins():
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM Admin")
    admins = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('view_admins.html', admins=admins)

# -------------------- DELETE ADMINS --------------------
@app.route('/delete_admin/<admin_id>')
def delete_admin(admin_id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM Admin WHERE Admin_id = %s", (admin_id,))
    conn.commit()
    cur.close()
    conn.close()
    return redirect(url_for('view_admins'))

@app.route('/edit_admin/<admin_id>', methods=['GET', 'POST'])
def edit_admin(admin_id):
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)

    if request.method == 'POST':
        data = (
            request.form['Admin_First_name'],
            request.form['Admin_Last_name'],
            request.form['Age'],
            request.form['Email'],
            request.form['Mobile_number'],
            request.form['Address'],
            admin_id  # WHERE clause
        )
        cur.execute("""
            UPDATE Admin
            SET Admin_First_name=%s, Admin_Last_name=%s, Age=%s, Email=%s, Mobile_number=%s, Address=%s
            WHERE Admin_id=%s
        """, data)
        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for('view_admins'))

    # GET request: fetch admin data
    cur.execute("SELECT * FROM Admin WHERE Admin_id=%s", (admin_id,))
    admin = cur.fetchone()
    cur.close()
    conn.close()
    return render_template('edit_admin.html', admin=admin)


# -------------------- ADD APPOINTMENT --------------------
@app.route('/add_appointment', methods=['GET', 'POST'])
def add_appointment():
    if request.method == 'POST':
        data = (
            request.form['Appointment_id'],
            request.form['Appointment_date'],
            request.form['Appointment_time'],
            request.form['Appointment_location'],
            request.form['Appointment_status'] 
        )
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("""
    INSERT INTO Appointment 
    (Appointment_id, Appointment_date, Appointment_time, Appointment_location, Appointment_status)
    VALUES (%s,%s,%s,%s,%s)
    """, data)
        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for('view_appointments'))
    return render_template('add_appointment.html')

# -------------------- VIEW APPOINTMENTS --------------------
@app.route('/view_appointments')
def view_appointments():
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM Appointment")
    appointments = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('view_appointments.html', appointments=appointments)

# -------------------- DELETE APPOINTMENT --------------------
@app.route('/delete_appointment/<appointment_id>')
def delete_appointment(appointment_id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM Appointment WHERE Appointment_id = %s", (appointment_id,))
    conn.commit()
    cur.close()
    conn.close()
    return redirect(url_for('view_appointments'))

# -------------------- EDIT APPOINTMENT --------------------
@app.route('/edit_appointment/<appointment_id>', methods=['GET', 'POST'])
def edit_appointment(appointment_id):
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)

    # POST request: update appointment
    if request.method == 'POST':
        data = (
            request.form['Appointment_date'],
            request.form['Appointment_time'],
            request.form['Appointment_location'],
            request.form['Appointment_status'],
            appointment_id  # old ID for WHERE clause
        )
        cur.execute("""
            UPDATE Appointment
            SET Appointment_date=%s, Appointment_time=%s, Appointment_location=%s, Appointment_status=%s
            WHERE Appointment_id=%s
        """, data)
        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for('view_appointments'))

    # GET request: fetch appointment data
    cur.execute("SELECT * FROM Appointment WHERE Appointment_id=%s", (appointment_id,))
    appointment = cur.fetchone()
    cur.close()
    conn.close()
    return render_template('edit_appointment.html', appointment=appointment)



# -------------------- ADD PAYMENT --------------------
@app.route('/add_payment', methods=['GET', 'POST'])
def add_payment():
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)

    # Fetch all appointments for the dropdown
    cur.execute("SELECT * FROM Appointment")
    appointments = cur.fetchall()

    if request.method == 'POST':
        # Safely get Appointment_id
        appointment_id = request.form.get('Appointment_id')
        if not appointment_id:
            cur.close()
            conn.close()
            return "Please select an appointment", 400

        data = (
            request.form['Payment_id'],
            appointment_id,
            request.form['Amount'],
            request.form['Payment_method'],
            request.form['Payment_date'],
            request.form['Payment_status']
        )

        cur.execute("""
    INSERT INTO Payment
    (Payment_id, Appointment_id, Amount, Payment_method, Payment_date, Payment_status)
    VALUES (%s,%s,%s,%s,%s,%s)
    """, data)
        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for('view_payments'))

    # GET request: render form with appointments
    cur.close()
    conn.close()
    return render_template('add_payment.html', appointments=appointments)

# -------------------- VIEW PAYMENTS --------------------
@app.route('/view_payments')
def view_payments():
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM Payment")
    payments = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('view_payments.html', payments=payments)

# -------------------- DELETE PAYMENTS --------------------
@app.route('/delete_payment/<payment_id>')
def delete_payment(payment_id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM Payment WHERE Payment_id = %s", (payment_id,))
    conn.commit()
    cur.close()
    conn.close()
    return redirect(url_for('view_payments'))

# -------------------- EDIT PAYMENTS --------------------
@app.route('/edit_payment/<payment_id>', methods=['GET', 'POST'])
def edit_payment(payment_id):
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)

    if request.method == 'POST':
        data = (
            request.form['Amount'],
            request.form['Payment_method'],
            request.form['Payment_date'],
            request.form['Payment_status'],
            payment_id  # WHERE clause
        )
        cur.execute("""
            UPDATE Payment
            SET Amount=%s, Payment_method=%s, Payment_date=%s, Payment_status=%s
            WHERE Payment_id=%s
        """, data)
        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for('view_payments'))

    # GET request: fetch payment data
    cur.execute("SELECT * FROM Payment WHERE Payment_id=%s", (payment_id,))
    payment = cur.fetchone()
    cur.close()
    conn.close()
    return render_template('edit_payment.html', payment=payment)


# -------------------- ADD SCHEDULE --------------------
@app.route('/add_schedule', methods=['GET', 'POST'])
def add_schedule():
    if request.method == 'POST':
        data = (
            request.form['schedule_id'],
            request.form['doctor_id'],
            request.form['schedule_date'],
            request.form['schedule_start_time'],
            request.form['schedule_end_time']
        )
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO Doctor_schedule_time 
            (Schedule_id, Doctor_id, Schedule_date, Schedule_start_time, Schedule_end_time)
            VALUES (%s, %s, %s, %s, %s)
        """, data)
        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for('view_schedules'))
    
    return render_template('add_schedule.html')

# -------------------- VIEW SCHEDULES --------------------
@app.route('/view_schedules')
def view_schedules():
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM Doctor_schedule_time")
    schedules = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('view_schedules.html', schedules=schedules)

# -------------------- DELETE SCHEDULES --------------------
@app.route('/delete_schedule/<schedule_id>')
def delete_schedule(schedule_id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM Doctor_schedule_time WHERE Schedule_id = %s", (schedule_id,))
    conn.commit()
    cur.close()
    conn.close()
    return redirect(url_for('view_schedules'))

# -------------------- EDIT SCHEDULES ----------------------
@app.route('/edit_schedule/<schedule_id>', methods=['GET', 'POST'])
def edit_schedule(schedule_id):
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)

    # Fetch doctors for dropdown
    cur.execute("SELECT Doctor_id, Dr_First_name, Dr_Last_name FROM Doctor")
    doctors = cur.fetchall()

    if request.method == 'POST':
        data = (
            request.form['Doctor_id'],
            request.form['Schedule_date'],
            request.form['Schedule_start_time'],
            request.form['Schedule_end_time'],
            schedule_id
        )
        cur.execute("""
            UPDATE Doctor_schedule_time
            SET Doctor_id=%s, Schedule_date=%s, Schedule_start_time=%s, Schedule_end_time=%s
            WHERE Schedule_id=%s
        """, data)
        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for('view_schedules'))

    # GET request: fetch schedule details
    cur.execute("SELECT * FROM Doctor_schedule_time WHERE Schedule_id=%s", (schedule_id,))
    schedule = cur.fetchone()
    cur.close()
    conn.close()
    return render_template('edit_schedule.html', schedule=schedule, doctors=doctors)

@app.route('/view_all')
def view_all():
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)

    cur.execute("SELECT * FROM Doctor")
    doctors = cur.fetchall()

    cur.execute("SELECT * FROM Patient")
    patients = cur.fetchall()

    cur.execute("SELECT * FROM Appointment")
    appointments = cur.fetchall()

    cur.execute("SELECT * FROM Doctor_schedule_time")
    schedules = cur.fetchall()

    cur.execute("SELECT * FROM Payment")
    payments = cur.fetchall()

    cur.execute("SELECT * FROM Admin")
    admins = cur.fetchall()

    cur.close()
    conn.close()

    return render_template(
        'view_all.html',
        doctors=doctors,
        patients=patients,
        appointments=appointments,
        schedules=schedules,
        payments=payments,
        admins=admins
    )



if __name__ == '__main__':
    app.run(debug=True)
