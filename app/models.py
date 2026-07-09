from app.database import get_connection


def create_table():
    """Create the students table if it doesn't exist."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            email VARCHAR(100),
            roll_number VARCHAR(20) UNIQUE NOT NULL,
            department VARCHAR(50),
            year INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """)
    conn.commit()
    cur.close()
    conn.close()
    print("✓ Table 'students' is ready.")


def drop_table():
    """Drop the students table (use with caution!)."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DROP TABLE IF EXISTS students;")
    conn.commit()
    cur.close()
    conn.close()
    print("✓ Table 'students' has been dropped.")


def reset_table():
    """Reset the students table by dropping and recreating it."""
    drop_table()
    create_table()