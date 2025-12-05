# app.py
from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG, SECRET_KEY
from datetime import datetime

app = Flask(__name__)
app.secret_key = SECRET_KEY

def get_db_connection():
    conn = mysql.connector.connect(**DB_CONFIG)
    return conn

# --- Home ---
@app.route('/')
def home():
    return render_template('home.html')

# -------------------------
# Patients CRUD
# -------------------------
@app.route('/patients')
def list_patients():
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM Patient")
    patients = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('patients/list.html', patients=patients)

@app.route('/patients/add', methods=['GET', 'POST'])
def add_patient():
    if request.method == 'POST':
        pid = request.form['Patient_id'].strip()
        first = request.form['Pa_First_name'].strip()
        last = request.form['Pa_Last_name'].strip()
        age = request.form['Age']
        disease = request.form['Disease'].strip()
        phone = request.form['Phone_number'].strip()
        addr = request.form['Address'].strip()

        conn = get_db_connection()
        cur = conn.cursor()
        try:
            cur.execute("""
                INSERT INTO Patient (Patient_id, Pa_First_name, Pa_Last_name, Age, Disease, Phone_number, Address)
                VALUES (%s,%s,%s,%s,%s,%s,%s)
            """, (pid, first, last, age, disease, phone, addr))
            conn.commit()
            flash('Patient added successfully.', 'success')
            return redirect(url_for('list_patients'))
        except Error as e:
            conn.rollback()
            flash(f'Error adding patient: {e}', 'danger')
        finally:
            cur.close()
            conn.close()

    return render_template('patients/add_edit.html', action="Add", patient=None)

@app.route('/patients/edit/<patient_id>', methods=['GET', 'POST'])
def edit_patient(patient_id):
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    if request.method == 'POST':
        first = request.form['Pa_First_name'].strip()
        last = request.form['Pa_Last_name'].strip()
        age = request.form['Age']
        disease = request.form['Disease'].strip()
        phone = request.form['Phone_number'].strip()
        addr = request.form['Address'].strip()
        try:
            cur.execute("""
                UPDATE Patient SET Pa_First_name=%s, Pa_Last_name=%s, Age=%s, Disease=%s, Phone_number=%s, Address=%s
                WHERE Patient_id=%s
            """, (first, last, age, disease, phone, addr, patient_id))
            conn.commit()
            flash('Patient updated successfully.', 'success')
            return redirect(url_for('list_patients'))
        except Error as e:
            conn.rollback()
            flash(f'Error updating patient: {e}', 'danger')
    # GET
    cur.execute("SELECT * FROM Patient WHERE Patient_id=%s", (patient_id,))
    patient = cur.fetchone()
    cur.close()
    conn.close()
    return render_template('patients/add_edit.html', action="Edit", patient=patient)

@app.route('/patients/view/<patient_id>')
def view_patient(patient_id):
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM Patient WHERE Patient_id=%s", (patient_id,))
    patient = cur.fetchone()
    cur.close()
    conn.close()
    return render_template('patients/view.html', patient=patient)

@app.route('/patients/delete/<patient_id>', methods=['POST'])
def delete_patient(patient_id):
    conn = get_db_connection()
    cur = conn.cursor()
    try:
        cur.execute("DELETE FROM Patient WHERE Patient_id=%s", (patient_id,))
        conn.commit()
        flash('Patient deleted.', 'success')
    except Error as e:
        conn.rollback()
        flash(f'Error deleting patient: {e}', 'danger')
    finally:
        cur.close()
        conn.close()
    return redirect(url_for('list_patients'))

# -------------------------
# Doctors CRUD
# -------------------------
@app.route('/doctors')
def list_doctors():
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM Doctor")
    doctors = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('doctors/list.html', doctors=doctors)

@app.route('/doctors/add', methods=['GET','POST'])
def add_doctor():
    if request.method == 'POST':
        did = request.form['Doctor_id'].strip()
        first = request.form['Dr_First_name'].strip()
        last = request.form['Dr_Last_name'].strip()
        age = request.form['Age']
        quals = request.form['Qualifications'].strip()
        spec = request.form['Specialization'].strip()
        loc = request.form['Location'].strip()
        fee = request.form['Fee']
        mobile = request.form['Mobile_number'].strip()
        addr = request.form['Address'].strip()

        conn = get_db_connection()
        cur = conn.cursor()
        try:
            cur.execute("""INSERT INTO Doctor (Doctor_id, Dr_First_name, Dr_Last_name, Age, Qualifications, Specialization, Location, Fee, Mobile_number, Address)
                           VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
                        (did, first, last, age, quals, spec, loc, fee, mobile, addr))
            conn.commit()
            flash('Doctor added successfully.', 'success')
            return redirect(url_for('list_doctors'))
        except Error as e:
            conn.rollback()
            flash(f'Error adding doctor: {e}', 'danger')
        finally:
            cur.close()
            conn.close()

    return render_template('doctors/add_edit.html', action="Add", doctor=None)

@app.route('/doctors/edit/<doctor_id>', methods=['GET','POST'])
def edit_doctor(doctor_id):
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    if request.method == 'POST':
        first = request.form['Dr_First_name'].strip()
        last = request.form['Dr_Last_name'].strip()
        age = request.form['Age']
        quals = request.form['Qualifications'].strip()
        spec = request.form['Specialization'].strip()
        loc = request.form['Location'].strip()
        fee = request.form['Fee']
        mobile = request.form['Mobile_number'].strip()
        addr = request.form['Address'].strip()
        try:
            cur.execute("""UPDATE Doctor SET Dr_First_name=%s, Dr_Last_name=%s, Age=%s, Qualifications=%s,
                           Specialization=%s, Location=%s, Fee=%s, Mobile_number=%s, Address=%s
                           WHERE Doctor_id=%s""",
                        (first, last, age, quals, spec, loc, fee, mobile, addr, doctor_id))
            conn.commit()
            flash('Doctor updated successfully.', 'success')
            return redirect(url_for('list_doctors'))
        except Error as e:
            conn.rollback()
            flash(f'Error updating doctor: {e}', 'danger')

    cur.execute("SELECT * FROM Doctor WHERE Doctor_id=%s", (doctor_id,))
    doctor = cur.fetchone()
    cur.close()
    conn.close()
    return render_template('doctors/add_edit.html', action="Edit", doctor=doctor)

@app.route('/doctors/view/<doctor_id>')
def view_doctor(doctor_id):
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM Doctor WHERE Doctor_id=%s", (doctor_id,))
    doctor = cur.fetchone()
    cur.close()
    conn.close()
    return render_template('doctors/view.html', doctor=doctor)

@app.route('/doctors/delete/<doctor_id>', methods=['POST'])
def delete_doctor(doctor_id):
    conn = get_db_connection()
    cur = conn.cursor()
    try:
        cur.execute("DELETE FROM Doctor WHERE Doctor_id=%s", (doctor_id,))
        conn.commit()
        flash('Doctor deleted.', 'success')
    except Error as e:
        conn.rollback()
        flash(f'Error deleting doctor: {e}', 'danger')
    finally:
        cur.close()
        conn.close()
    return redirect(url_for('list_doctors'))

# -------------------------
# Appointments CRUD
# -------------------------
@app.route('/appointments')
def list_appointments():
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("""
        SELECT a.*, p.Pa_First_name AS patient_first, p.Pa_Last_name AS patient_last,
               d.Dr_First_name AS doctor_first, d.Dr_Last_name AS doctor_last
        FROM Appointment a
        LEFT JOIN Patient p ON a.Patient_id = p.Patient_id
        LEFT JOIN Doctor d ON a.Doctor_id = d.Doctor_id
        ORDER BY a.Appointment_date DESC, a.Appointment_time DESC
    """)
    appts = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('appointments/list.html', appointments=appts)

@app.route('/appointments/add', methods=['GET','POST'])
def add_appointment():
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    # fetch patients and doctors for dropdowns
    cur.execute("SELECT Patient_id, Pa_First_name, Pa_Last_name FROM Patient")
    patients = cur.fetchall()
    cur.execute("SELECT Doctor_id, Dr_First_name, Dr_Last_name FROM Doctor")
    doctors = cur.fetchall()

    if request.method == 'POST':
        aid = request.form['Appointment_id'].strip()
        patient_id = request.form['Patient_id']
        doctor_id = request.form['Doctor_id']
        date = request.form['Appointment_date']
        time = request.form['Appointment_time']
        location = request.form['Appointment_location'].strip()
        status = request.form['Appointment_status'].strip()
        try:
            cur.execute("""INSERT INTO Appointment (Appointment_id, Patient_id, Doctor_id, Appointment_date, Appointment_time, Appointment_location, Appointment_status)
                           VALUES (%s,%s,%s,%s,%s,%s,%s)""",
                        (aid, patient_id, doctor_id, date, time, location, status))
            conn.commit()
            flash('Appointment created.', 'success')
            return redirect(url_for('list_appointments'))
        except Error as e:
            conn.rollback()
            flash(f'Error creating appointment: {e}', 'danger')

    cur.close()
    conn.close()
    return render_template('appointments/add_edit.html', action="Add", patients=patients, doctors=doctors, appt=None)

@app.route('/appointments/edit/<appointment_id>', methods=['GET','POST'])
def edit_appointment(appointment_id):
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT Patient_id, Pa_First_name, Pa_Last_name FROM Patient")
    patients = cur.fetchall()
    cur.execute("SELECT Doctor_id, Dr_First_name, Dr_Last_name FROM Doctor")
    doctors = cur.fetchall()

    if request.method == 'POST':
        patient_id = request.form['Patient_id']
        doctor_id = request.form['Doctor_id']
        date = request.form['Appointment_date']
        time = request.form['Appointment_time']
        location = request.form['Appointment_location'].strip()
        status = request.form['Appointment_status'].strip()
        try:
            cur.execute("""UPDATE Appointment SET Patient_id=%s, Doctor_id=%s, Appointment_date=%s,
                           Appointment_time=%s, Appointment_location=%s, Appointment_status=%s
                           WHERE Appointment_id=%s""",
                        (patient_id, doctor_id, date, time, location, status, appointment_id))
            conn.commit()
            flash('Appointment updated.', 'success')
            return redirect(url_for('list_appointments'))
        except Error as e:
            conn.rollback()
            flash(f'Error updating appointment: {e}', 'danger')

    cur.execute("SELECT * FROM Appointment WHERE Appointment_id=%s", (appointment_id,))
    appt = cur.fetchone()
    cur.close()
    conn.close()
    return render_template('appointments/add_edit.html', action="Edit", appt=appt, patients=patients, doctors=doctors)

@app.route('/appointments/view/<appointment_id>')
def view_appointment(appointment_id):
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("""
        SELECT a.*, p.Pa_First_name AS patient_first, p.Pa_Last_name AS patient_last,
               d.Dr_First_name AS doctor_first, d.Dr_Last_name AS doctor_last
        FROM Appointment a
        LEFT JOIN Patient p ON a.Patient_id = p.Patient_id
        LEFT JOIN Doctor d ON a.Doctor_id = d.Doctor_id
        WHERE a.Appointment_id = %s
    """, (appointment_id,))
    appt = cur.fetchone()
    cur.close()
    conn.close()
    return render_template('appointments/view.html', appt=appt)

@app.route('/appointments/delete/<appointment_id>', methods=['POST'])
def delete_appointment(appointment_id):
    conn = get_db_connection()
    cur = conn.cursor()
    try:
        cur.execute("DELETE FROM Appointment WHERE Appointment_id=%s", (appointment_id,))
        conn.commit()
        flash('Appointment deleted.', 'success')
    except Error as e:
        conn.rollback()
        flash(f'Error deleting appointment: {e}', 'danger')
    finally:
        cur.close()
        conn.close()
    return redirect(url_for('list_appointments'))

# Quick appointment status change (Scheduled -> Completed/Cancelled)
@app.route('/appointments/status/<appointment_id>', methods=['POST'])
def change_appointment_status(appointment_id):
    new_status = request.form.get('status')
    if new_status not in ('Scheduled', 'Completed', 'Cancelled'):
        flash('Invalid status.', 'danger')
        return redirect(url_for('list_appointments'))
    conn = get_db_connection()
    cur = conn.cursor()
    try:
        cur.execute("UPDATE Appointment SET Appointment_status=%s WHERE Appointment_id=%s", (new_status, appointment_id))
        conn.commit()
        flash('Appointment status updated.', 'success')
    except Error as e:
        conn.rollback()
        flash(f'Error updating status: {e}', 'danger')
    finally:
        cur.close()
        conn.close()
    return redirect(url_for('list_appointments'))

# -------------------------
# Payments CRUD
# -------------------------
@app.route('/payments')
def list_payments():
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("""
        SELECT pm.*, ap.Appointment_date, ap.Appointment_time, ap.Patient_id, ap.Doctor_id
        FROM Payment pm
        LEFT JOIN Appointment ap ON pm.Appointment_id = ap.Appointment_id
        ORDER BY pm.Payment_date DESC
    """)
    payments = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('payments/list.html', payments=payments)

@app.route('/payments/add', methods=['GET','POST'])
def add_payment():
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT Appointment_id FROM Appointment")
    appts = cur.fetchall()
    if request.method == 'POST':
        pid = request.form['Payment_id'].strip()
        apid = request.form['Appointment_id']
        amount = request.form['Amount']
        method = request.form['Payment_method']
        pdate = request.form['Payment_date'] or datetime.today().strftime('%Y-%m-%d')
        status = request.form['Payment_status']
        try:
            cur.execute("""INSERT INTO Payment (Payment_id, Appointment_id, Amount, Payment_method, Payment_date, Payment_status)
                           VALUES (%s,%s,%s,%s,%s,%s)""",
                        (pid, apid, amount, method, pdate, status))
            conn.commit()
            flash('Payment recorded.', 'success')
            return redirect(url_for('list_payments'))
        except Error as e:
            conn.rollback()
            flash(f'Error recording payment: {e}', 'danger')
    cur.close()
    conn.close()
    return render_template('payments/add_edit.html', action="Add", appts=appts, payment=None)

@app.route('/payments/edit/<payment_id>', methods=['GET','POST'])
def edit_payment(payment_id):
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT Appointment_id FROM Appointment")
    appts = cur.fetchall()
    if request.method == 'POST':
        apid = request.form['Appointment_id']
        amount = request.form['Amount']
        method = request.form['Payment_method']
        pdate = request.form['Payment_date']
        status = request.form['Payment_status']
        try:
            cur.execute("""UPDATE Payment SET Appointment_id=%s, Amount=%s, Payment_method=%s, Payment_date=%s, Payment_status=%s
                           WHERE Payment_id=%s""",
                        (apid, amount, method, pdate, status, payment_id))
            conn.commit()
            flash('Payment updated.', 'success')
            return redirect(url_for('list_payments'))
        except Error as e:
            conn.rollback()
            flash(f'Error updating payment: {e}', 'danger')

    cur.execute("SELECT * FROM Payment WHERE Payment_id=%s", (payment_id,))
    payment = cur.fetchone()
    cur.close()
    conn.close()
    return render_template('payments/add_edit.html', action="Edit", payment=payment, appts=appts)

@app.route('/payments/view/<payment_id>')
def view_payment(payment_id):
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("""
        SELECT pm.*, ap.Appointment_date, ap.Appointment_time, ap.Patient_id
        FROM Payment pm
        LEFT JOIN Appointment ap ON pm.Appointment_id = ap.Appointment_id
        WHERE pm.Payment_id=%s
    """, (payment_id,))
    payment = cur.fetchone()
    cur.close()
    conn.close()
    return render_template('payments/view.html', payment=payment)

@app.route('/payments/delete/<payment_id>', methods=['POST'])
def delete_payment(payment_id):
    conn = get_db_connection()
    cur = conn.cursor()
    try:
        cur.execute("DELETE FROM Payment WHERE Payment_id=%s", (payment_id,))
        conn.commit()
        flash('Payment deleted.', 'success')
    except Error as e:
        conn.rollback()
        flash(f'Error deleting payment: {e}', 'danger')
    finally:
        cur.close()
        conn.close()
    return redirect(url_for('list_payments'))
@app.route('/payments/status/<payment_id>', methods=['POST'])
def change_payment_status(payment_id):
    new_status = request.form.get('status')
    if new_status not in ('Pending', 'Completed', 'Failed'):
        flash('Invalid status.', 'danger')
        return redirect(url_for('list_payments'))

    conn = get_db_connection()
    cur = conn.cursor()
    try:
        cur.execute("UPDATE Payment SET Payment_status=%s WHERE Payment_id=%s", (new_status, payment_id))
        conn.commit()
        flash('Payment status updated.', 'success')
    except Error as e:
        conn.rollback()
        flash(f'Error updating payment status: {e}', 'danger')
    finally:
        cur.close()
        conn.close()
    return redirect(url_for('view_payment', payment_id=payment_id))

# -------------------------
# Admins CRUD
# -------------------------
@app.route('/admins')
def list_admins():
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM Admin")
    admins = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('admins/list.html', admins=admins)

@app.route('/admins/add', methods=['GET','POST'])
def add_admin():
    if request.method == 'POST':
        aid = request.form['Admin_id'].strip()
        first = request.form['Admin_First_name'].strip()
        last = request.form['Admin_Last_name'].strip()
        age = request.form['Age']
        email = request.form['Email'].strip()
        mobile = request.form['Mobile_number'].strip()
        addr = request.form['Address'].strip()
        conn = get_db_connection()
        cur = conn.cursor()
        try:
            cur.execute("""INSERT INTO Admin (Admin_id, Admin_First_name, Admin_Last_name, Age, Email, Mobile_number, Address)
                           VALUES (%s,%s,%s,%s,%s,%s,%s)""",
                        (aid, first, last, age, email, mobile, addr))
            conn.commit()
            flash('Admin added.', 'success')
            return redirect(url_for('list_admins'))
        except Error as e:
            conn.rollback()
            flash(f'Error adding admin: {e}', 'danger')
        finally:
            cur.close()
            conn.close()

    return render_template('admins/add_edit.html', action="Add", admin=None)

@app.route('/admins/edit/<admin_id>', methods=['GET','POST'])
def edit_admin(admin_id):
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    if request.method == 'POST':
        first = request.form['Admin_First_name'].strip()
        last = request.form['Admin_Last_name'].strip()
        age = request.form['Age']
        email = request.form['Email'].strip()
        mobile = request.form['Mobile_number'].strip()
        addr = request.form['Address'].strip()
        try:
            cur.execute("""UPDATE Admin SET Admin_First_name=%s, Admin_Last_name=%s, Age=%s, Email=%s, Mobile_number=%s, Address=%s
                           WHERE Admin_id=%s""",
                        (first, last, age, email, mobile, addr, admin_id))
            conn.commit()
            flash('Admin updated.', 'success')
            return redirect(url_for('list_admins'))
        except Error as e:
            conn.rollback()
            flash(f'Error updating admin: {e}', 'danger')

    cur.execute("SELECT * FROM Admin WHERE Admin_id=%s", (admin_id,))
    admin = cur.fetchone()
    cur.close()
    conn.close()
    return render_template('admins/add_edit.html', action="Edit", admin=admin)

@app.route('/admins/view/<admin_id>')
def view_admin(admin_id):
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM Admin WHERE Admin_id=%s", (admin_id,))
    admin = cur.fetchone()
    cur.close()
    conn.close()
    return render_template('admins/view.html', admin=admin)

@app.route('/admins/delete/<admin_id>', methods=['POST'])
def delete_admin(admin_id):
    conn = get_db_connection()
    cur = conn.cursor()
    try:
        cur.execute("DELETE FROM Admin WHERE Admin_id=%s", (admin_id,))
        conn.commit()
        flash('Admin deleted.', 'success')
    except Error as e:
        conn.rollback()
        flash(f'Error deleting admin: {e}', 'danger')
    finally:
        cur.close()
        conn.close()
    return redirect(url_for('list_admins'))

# -------------------------
# Doctor Schedule CRUD
# -------------------------
@app.route('/schedules')
def list_schedules():
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("""
        SELECT s.*, d.Dr_First_name, d.Dr_Last_name FROM Doctor_schedule_time s
        LEFT JOIN Doctor d ON s.Doctor_id = d.Doctor_id
        ORDER BY s.Schedule_date DESC, s.Schedule_start_time
    """)
    schedules = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('schedules/list.html', schedules=schedules)

@app.route('/schedules/add', methods=['GET','POST'])
def add_schedule():
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT Doctor_id, Dr_First_name, Dr_Last_name FROM Doctor")
    doctors = cur.fetchall()
    if request.method == 'POST':
        sid = request.form['Schedule_id'].strip()
        doctor_id = request.form['Doctor_id']
        date = request.form['Schedule_date']
        start = request.form['Schedule_start_time']
        end = request.form['Schedule_end_time']
        try:
            cur.execute("""INSERT INTO Doctor_schedule_time (Schedule_id, Doctor_id, Schedule_date, Schedule_start_time, Schedule_end_time)
                           VALUES (%s,%s,%s,%s,%s)""",
                        (sid, doctor_id, date, start, end))
            conn.commit()
            flash('Schedule added.', 'success')
            return redirect(url_for('list_schedules'))
        except Error as e:
            conn.rollback()
            flash(f'Error adding schedule: {e}', 'danger')
    cur.close()
    conn.close()
    return render_template('schedules/add_edit.html', action="Add", doctors=doctors, schedule=None)

@app.route('/schedules/edit/<schedule_id>', methods=['GET','POST'])
def edit_schedule(schedule_id):
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT Doctor_id, Dr_First_name, Dr_Last_name FROM Doctor")
    doctors = cur.fetchall()
    if request.method == 'POST':
        doctor_id = request.form['Doctor_id']
        date = request.form['Schedule_date']
        start = request.form['Schedule_start_time']
        end = request.form['Schedule_end_time']
        try:
            cur.execute("""UPDATE Doctor_schedule_time SET Doctor_id=%s, Schedule_date=%s, Schedule_start_time=%s, Schedule_end_time=%s
                           WHERE Schedule_id=%s""",
                        (doctor_id, date, start, end, schedule_id))
            conn.commit()
            flash('Schedule updated.', 'success')
            return redirect(url_for('list_schedules'))
        except Error as e:
            conn.rollback()
            flash(f'Error updating schedule: {e}', 'danger')

    cur.execute("SELECT * FROM Doctor_schedule_time WHERE Schedule_id=%s", (schedule_id,))
    schedule = cur.fetchone()
    cur.close()
    conn.close()
    return render_template('schedules/add_edit.html', action="Edit", doctors=doctors, schedule=schedule)

@app.route('/schedules/delete/<schedule_id>', methods=['POST'])
def delete_schedule(schedule_id):
    conn = get_db_connection()
    cur = conn.cursor()
    try:
        cur.execute("DELETE FROM Doctor_schedule_time WHERE Schedule_id=%s", (schedule_id,))
        conn.commit()
        flash('Schedule deleted.', 'success')
    except Error as e:
        conn.rollback()
        flash(f'Error deleting schedule: {e}', 'danger')
    finally:
        cur.close()
        conn.close()
    return redirect(url_for('list_schedules'))

# -------------------------
# Run
# -------------------------
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
