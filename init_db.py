import sqlite3
from werkzeug.security import generate_password_hash

DB = 'college.db'

sample_faqs = [
    ("What courses does the college offer?", "We offer Computer Science, Mechanical Engineering, ECE, Civil Engineering, AI-DS, and Chemical Engineering.", "Courses"),
    ("How much is the fees?", "Fee structure varies by course. Example: Computer Science is 50,000/year.", "Fees"),
    ("How to apply for admission?", "You can apply online via the Admissions portal or visit the admissions office with required documents.", "Admissions"),
    ("Is hostel facility available?", "Yes, hostel accommodation is available for both boys and girls. Mess facility is provided.", "Facilities"),
    ("What are the college timings?", "College timings are from 9 AM to 4 PM, Monday to Friday.", "General"),
    ("Who can I contact for queries?", "Email: info@college.edu | Phone: 123-456-7890", "Contact"),
    ("Does the college conduct cultural activities?", "Yes, we conduct annual fests, clubs, and regular cultural & sports events.", "Activities"),
    ("What is the cutoff mark for admissions?", "Last year cutoff for Computer Science was 185.", "Admissions"),
    ("Show fee structure", "Course-wise fees: CSE - 50,000/year, ECE - 48,000/year, Mechanical - 47,000/year.", "Fees"),
    ("List available courses", "CSE, ECE, Mechanical, Civil, AI-DS, Chemical Engineering.", "Courses"),
    ("Exam timetable", "Semester exams start Dec 10. Detailed timetable is on the student portal.", "Exams"),
    ("Hostel details", "Separate hostels for boys and girls. Rooms are furnished; mess available.", "Facilities"),
    ("Bus routes", "College buses run from major city points. See the transport office for full list.", "Transport")
]

def init_db():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    # Run schema
    with open('schema.sql', 'r', encoding='utf-8') as f:
        schema_sql = f.read()
    cur.executescript(schema_sql)

    # Create or update admin user with a hashed password
    admin_user = 'admin'
    admin_pass = 'admin'  # change this after initial setup if you want
    hashed = generate_password_hash(admin_pass)
    cur.execute("SELECT id FROM users WHERE username = ?", (admin_user,))
    if cur.fetchone() is None:
        cur.execute("INSERT INTO users (username, password) VALUES (?, ?)", (admin_user, hashed))
    else:
        cur.execute("UPDATE users SET password = ? WHERE username = ?", (hashed, admin_user))

    # Insert sample FAQs if they don't exist
    for q, a, cat in sample_faqs:
        cur.execute("SELECT id FROM faqs WHERE question = ?", (q,))
        if cur.fetchone() is None:
            cur.execute("INSERT INTO faqs (question, answer, category) VALUES (?, ?, ?)", (q, a, cat))

    conn.commit()
    conn.close()
    print(f"Initialized database '{DB}' with admin/{admin_pass} (password hashed).")

if __name__ == "__main__":
    init_db()