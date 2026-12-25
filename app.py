
from flask import Flask, render_template, request, redirect, url_for
from model import init_db
import sqlite3

app = Flask(__name__)


# HOME PAGE
@app.route('/')
def home():
    return render_template('home.html')


# ADD STUDENT
@app.route('/add', methods=['GET', 'POST'])
def add_student():

    if request.method == 'POST':

        student_id = request.form['student_id']
        name = request.form['name']
        age = request.form['age']
        branch = request.form['branch']
        email = request.form['email']
        phone = request.form['phone']

        try:
            conn = sqlite3.connect('students.db')

            conn.execute("""
                INSERT INTO students
                (student_id, name, age, branch, email, phone)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (student_id, name, age, branch, email, phone))

            conn.commit()
            conn.close()

            return redirect(url_for('view_students'))

        except sqlite3.IntegrityError:
            return "Error: Student ID already exists!"

    return render_template('add_student.html')


# VIEW AND SEARCH STUDENTS
@app.route('/students')
def view_students():

    search = request.args.get('search', '')

    conn = sqlite3.connect('students.db')
    conn.row_factory = sqlite3.Row

    students = conn.execute("""
        SELECT * FROM students
        WHERE student_id LIKE ?
        OR name LIKE ?
        OR branch LIKE ?
    """, (
        '%' + search + '%',
        '%' + search + '%',
        '%' + search + '%'
    )).fetchall()

    conn.close()

    return render_template(
        'view_students.html',
        students=students,
        search=search
    )


# EDIT STUDENT
@app.route('/edit/<int:student_id>', methods=['GET', 'POST'])
def edit_student(student_id):

    conn = sqlite3.connect('students.db')
    conn.row_factory = sqlite3.Row

    if request.method == 'POST':

        name = request.form['name']
        age = request.form['age']
        branch = request.form['branch']
        email = request.form['email']
        phone = request.form['phone']

        conn.execute("""
            UPDATE students
            SET name=?, age=?, branch=?, email=?, phone=?
            WHERE id=?
        """, (name, age, branch, email, phone, student_id))

        conn.commit()
        conn.close()

        return redirect(url_for('view_students'))

    student = conn.execute(
        'SELECT * FROM students WHERE id=?',
        (student_id,)
    ).fetchone()

    conn.close()

    return render_template('edit_student.html', student=student)


# DELETE STUDENT
@app.route('/delete/<int:student_id>', methods=['POST'])
def delete_student(student_id):

    conn = sqlite3.connect('students.db')

    conn.execute(
        'DELETE FROM students WHERE id=?',
        (student_id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for('view_students'))


# RUN APPLICATION
if __name__ == '__main__':
    init_db()
    app.run(debug=True)
