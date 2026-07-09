from app.database import get_connection


def create_student(name, email, roll_number, department, year):
    """
    Insert a new student or update if roll_number already exists.
    Returns the student ID.
    """
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO students (name, email, roll_number, department, year)
        VALUES (%s, %s, %s, %s, %s)
        ON CONFLICT (roll_number) 
        DO UPDATE SET 
            name = EXCLUDED.name,
            email = EXCLUDED.email,
            department = EXCLUDED.department,
            year = EXCLUDED.year
        RETURNING id;
        """,
        (name, email, roll_number, department, year)
    )
    student_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()
    print(f"✓ Student created/updated with id={student_id}")
    return student_id


def get_all_students():
    """Retrieve and display all students."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM students;")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    
    print("\n" + "="*60)
    print("ALL STUDENTS".center(60))
    print("="*60)
    print(f"{'ID':<5} {'Name':<25} {'Roll No':<10} {'Dept':<10} {'Year':<5}")
    print("-"*60)
    for row in rows:
        print(f"{row[0]:<5} {row[1]:<25} {row[2]:<10} {row[3]:<10} {row[4]:<5}")
    print("="*60 + "\n")
    return rows


def get_student_by_id(student_id):
    """Retrieve a single student by ID."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM students WHERE id=%s;", (student_id,))
    student = cur.fetchone()
    cur.close()
    conn.close()
    
    if student:
        print(f"\n✓ Found Student: ID={student[0]}, Name={student[1]}, Roll No={student[2]}, Dept={student[3]}, Year={student[4]}")
    else:
        print(f"\n✗ No student found with id={student_id}")
    return student


def update_student(student_id, new_name=None, new_email=None, new_department=None, new_year=None):
    """
    Update student details. Only fields provided will be updated.
    """
    conn = get_connection()
    cur = conn.cursor()
    

    updates = []
    values = []
    
    if new_name:
        updates.append("name = %s")
        values.append(new_name)
    if new_email:
        updates.append("email = %s")
        values.append(new_email)
    if new_department:
        updates.append("department = %s")
        values.append(new_department)
    if new_year:
        updates.append("year = %s")
        values.append(new_year)
    
    if not updates:
        print("✗ No fields provided for update")
        return
    
    query = f"UPDATE students SET {', '.join(updates)} WHERE id=%s;"
    values.append(student_id)
    
    cur.execute(query, values)
    conn.commit()
    cur.close()
    conn.close()
    print(f"✓ Updated student id={student_id}")


def delete_student(student_id):
    """Delete a student by ID."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM students WHERE id=%s;", (student_id,))
    conn.commit()
    affected_rows = cur.rowcount
    cur.close()
    conn.close()
    
    if affected_rows > 0:
        print(f"✓ Deleted student id={student_id}")
    else:
        print(f"✗ No student found with id={student_id}")