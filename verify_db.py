import sqlite3

def verify_database():
    conn = sqlite3.connect('college.db')
    cur = conn.cursor()
    
    checks = [
        # FEES
        ("complete fee details", "For complete and detailed fee information, students are requested to visit the college campus or contact the college through the official website."),
        ("per semester fee", "The per semester fee for all departments is ₹39,000."),
        ("hostel fees", "Hostel fee details can be checked directly at the Admission Block of the college."),
        ("installment", "Fee installment details can be clarified by visiting the college or contacting the admission office directly."),
        ("payment methods", "Fee payment facilities are available through cash, debit card, credit card, and UPI transactions."),
        
        # DEPARTMENTS
        ("departments", "The college offers the following Arts and Science departments: Dean, Department of Biochemistry, Department of Biotechnology, Department of Microbiology, Department of Chemistry, Department of Physics, Department of Mathematics, Department of Computer Applications, Department of Computer Science, Department of Computer Technology, Department of Commerce, Department of Management, and Department of Languages."),
        ("department details", "For detailed information about each department, students are advised to visit the official Karpagam college website."),
        ("hod details", "Head of Department details can be found on the official website by visiting the Academic Zone and searching with the department name and “HOD”."),
        
        # COURSES
        ("ug courses", "The college offers various undergraduate courses in Arts, Science, Commerce, Computer Applications, and Management streams."),
        ("pg courses", "Yes, postgraduate courses are available in selected departments. Details can be checked on the official college website."),
        ("engineering courses", "This chatbot currently provides information mainly for Arts, Science, and related programs. For engineering course details, please visit the official college website."),
        ("mba", "The MBA program focuses on management skills, leadership, and business knowledge. Detailed information is available on the official website."),
        
        # HOSTEL
        ("hostel facility", "Yes, hostel facilities are available for both boys and girls with compact and essential amenities."),
        ("boys hostel", "Separate hostel facilities are provided for boys with dedicated rooms, canteen facilities, and basic services."),
        
        # PLACEMENTS
        ("placement cell", "Yes, the Placement Cell is available and functions as a main department of the college."),
        ("highest package", "The highest placement package offered to students ranges from 8 to 10 LPA, depending on the company and role."),
        ("internship", "Yes, internship opportunities are available to help students gain practical industry experience."),
        ("placement support", "The college provides 100% placement support to students. For detailed information about rounds and support, please visit the placement section of the official college website."),
        
        # CAMPUS
        ("campus facilities", "The college provides well-maintained and fully functional facilities to support academic, sports, and student life activities."),
        ("library", "Library facilities are available on campus to support students’ academic and learning needs."),
        ("campus wifi", "WiFi connectivity is available across the campus for students and staff."),
        
        # FACULTY
        ("faculty information", "Faculty details for each department, including contact information, are available on the official college website."),
        ("faculty contact details", "Faculty contact details can be found department-wise on the official college website."),
        
        # EXAMINATIONS
        ("semester exams", "Semester examinations are conducted as per the academic calendar announced by the college."),
        ("exam rules", "All examination rules and regulations are strictly followed by students."),
        ("exam discipline", "Strict discipline is maintained during examinations to ensure fairness and transparency."),
        
        # EXAM RESULTS
        ("result publication", "Examination results are announced after evaluation through official college communication."),
        ("online results", "Yes, results can be checked online through the official college email ID or website."),
        ("marksheet", "Mark sheets are issued after result publication through the examination office."),
        
        # EXTRA-CURRICULAR
        ("extra curricular", "The college encourages students to participate in various extra-curricular activities for overall development."),
        ("cultural events", "Cultural events are organized regularly to showcase students’ talents and creativity.")
    ]
    
    all_passed = True
    print(f"Checking {len(checks)} items...")
    
    for q, expected_a in checks:
        # print(f"Checking: {q}")
        cur.execute("SELECT answer FROM faqs WHERE question = ?", (q,))
        row = cur.fetchone()
        
        if row:
            actual_a = row[0]
            if actual_a == expected_a:
                print(f"[PASS] {q}")
            else:
                print(f"[FAIL] {q}")
                print(f"Expected: {expected_a}")
                print(f"Actual:   {actual_a}")
                all_passed = False
        else:
            print(f"[FAIL] {q} - Not found in database")
            all_passed = False
            
    conn.close()
    
    if all_passed:
        print("\nAll verification checks passed!")
    else:
        print("\nSome checks failed.")

if __name__ == "__main__":
    verify_database()
