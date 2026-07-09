from app.models import create_table
from app.crud import (
    create_student,
    get_all_students,
    get_student_by_id,
    update_student,
    delete_student
)


if __name__ == "__main__":
    create_table()

    print("\n" + "="*60)
    print("STUDENT ENTRY SYSTEM - DEMO".center(60))
    print("="*60)

    
    print("\n[1] Creating students...")
    student_id_1 = create_student(
        "Supratim Dey",
        "supratim.dey@qba45.com",
        "CS2024001",
        "Computer Science",
        2
    )
    student_id_2 = create_student(
        "Souvik Chatterjee",
        "souvik.chatterjee@qba32.com",
        "ME2024001",
        "Computer AIML science",
        3
    )
    create_student(
        "Debolina Chatterjee",
        "debolina.chatterjee@qba15.com",
        "EE2024001",
        "Computer Cyber Security",
        1
    )

    
    print("\n[2] Retrieving all students...")
    get_all_students()

    
    print("\n[3] Retrieving student by ID...")
    get_student_by_id(student_id_1)


    print("\n[4] Updating student...")
    update_student(student_id_1, new_name="Supratim Dey Updated", new_year=3)
    get_all_students()

    
    print("\n[5] Deleting a student...")
    delete_student(student_id_2)
    get_all_students()

    print("\n" + "="*60)
    print("DEMO COMPLETED".center(60))
    print("="*60 + "\n")