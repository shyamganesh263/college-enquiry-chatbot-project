import sqlite3

def update_database():
    conn = sqlite3.connect('college.db')
    cur = conn.cursor()
    
    # Define updates as (question, answer, category)
    updates = [
        # FEES
        ("complete fee details", "For complete and detailed fee information, students are requested to visit the college campus or contact the college through the official website.", "Fees"),
        ("entire fee", "For complete and detailed fee information, students are requested to visit the college campus or contact the college through the official website.", "Fees"),
        ("full fees information", "For complete and detailed fee information, students are requested to visit the college campus or contact the college through the official website.", "Fees"),
        ("per semester fee", "The per semester fee for all departments is ₹39,000.", "Fees"),
        ("semester fees", "The per semester fee for all departments is ₹39,000.", "Fees"),
        ("semester wise fees", "The per semester fee for all departments is ₹39,000.", "Fees"),
        ("tuition fees", "Tuition fees are collected on a semester basis and are currently ₹39,000 per semester for all departments.", "Fees"),
        ("course fees", "Tuition fees are collected on a semester basis and are currently ₹39,000 per semester for all departments.", "Fees"),
        ("hostel fees", "Hostel fees are separate from tuition fees and will be informed by the respective department for the particular semester.", "Fees"),
        ("hostel charges", "Hostel fees are separate from tuition fees and will be informed by the respective department for the particular semester.", "Fees"),
        ("hostel cost", "Hostel fees are separate from tuition fees and will be informed by the respective department for the particular semester.", "Fees"),
        ("installment", "Fee installment details can be clarified by visiting the college or contacting the admission office directly.", "Fees"),
        ("pay fees in parts", "Fee installment details can be clarified by visiting the college or contacting the admission office directly.", "Fees"),
        ("payment methods", "Fee payment facilities are available through cash, debit card, credit card, and UPI transactions.", "Fees"),
        ("payment options", "Fee payment facilities are available through cash, debit card, credit card, and UPI transactions.", "Fees"),
        ("how to pay fees", "Fee payment facilities are available through cash, debit card, credit card, and UPI transactions.", "Fees"),
        ("payment facilities", "Fee payment facilities are available through cash, debit card, credit card, and UPI transactions.", "Fees"),
        ("online payment", "Students can make fee-related payments and check details through the official college website.", "Fees"),
        ("pay fees online", "Students can make fee-related payments and check details through the official college website.", "Fees"),
        ("first year fees", "First-year fees depend on the selected course and semester structure. Students are advised to visit the college or check the official website for exact details.", "Fees"),
        ("total fees first year", "First-year fees depend on the selected course and semester structure. Students are advised to visit the college or check the official website for exact details.", "Fees"),
        ("scholarships", "Scholarships are applicable for eligible students as per government and institutional norms.", "Fees"),
        ("scholarship", "Scholarships are applicable for eligible students as per government and institutional norms.", "Fees"),
        ("fee concession", "Scholarships are applicable for eligible students as per government and institutional norms.", "Fees"),
        ("financial support", "Scholarships are applicable for eligible students as per government and institutional norms.", "Fees"),
        ("late fee", "Late fee payment rules and penalties can be clarified by contacting the college office directly.", "Fees"),
        ("penalty", "Late fee payment rules and penalties can be clarified by contacting the college office directly.", "Fees"),
        ("refund policy", "Fee refund policies are handled as per college rules. Students should visit the college or refer to the official website for accurate information.", "Fees"),
        ("fee refund", "Fee refund policies are handled as per college rules. Students should visit the college or refer to the official website for accurate information.", "Fees"),
        ("fee receipts", "Fee receipts and transaction details can be checked by visiting the college office or through the official website.", "Fees"),
        ("fee receipt", "Fee receipts and transaction details can be checked by visiting the college office or through the official website.", "Fees"),
        ("payment receipt", "Fee receipts and transaction details can be checked by visiting the college office or through the official website.", "Fees"),
        ("transaction details", "For transaction history and payment process details, students are advised to visit the college or check the official website.", "Fees"),
        ("transaction list", "For transaction history and payment process details, students are advised to visit the college or check the official website.", "Fees"),
        ("payment history", "For transaction history and payment process details, students are advised to visit the college or check the official website.", "Fees"),
        ("fee related doubts", "For any further fee-related doubts, students can visit the college directly or contact the college through the official website.", "Fees"),
        ("fee doubts", "For any further fee-related doubts, students can visit the college directly or contact the college through the official website.", "Fees"),
        ("fee enquiry", "For any further fee-related doubts, students can visit the college directly or contact the college through the official website.", "Fees"),
        ("payment issue", "For any further fee-related doubts, students can visit the college directly or contact the college through the official website.", "Fees"),

        # DEPARTMENTS
        ("departments", "The college offers the following Arts and Science departments: Dean, Department of Biochemistry, Department of Biotechnology, Department of Microbiology, Department of Chemistry, Department of Physics, Department of Mathematics, Department of Computer Applications, Department of Computer Science, Department of Computer Technology, Department of Commerce, Department of Management, and Department of Languages.", "Departments"),
        ("list of departments", "The college offers the following Arts and Science departments: Dean, Department of Biochemistry, Department of Biotechnology, Department of Microbiology, Department of Chemistry, Department of Physics, Department of Mathematics, Department of Computer Applications, Department of Computer Science, Department of Computer Technology, Department of Commerce, Department of Management, and Department of Languages.", "Departments"),
        ("arts departments", "The college offers the following Arts and Science departments: Dean, Department of Biochemistry, Department of Biotechnology, Department of Microbiology, Department of Chemistry, Department of Physics, Department of Mathematics, Department of Computer Applications, Department of Computer Science, Department of Computer Technology, Department of Commerce, Department of Management, and Department of Languages.", "Departments"),
        ("department details", "For detailed information about each department, students are advised to visit the official Karpagam college website.", "Departments"),
        ("course department information", "For detailed information about each department, students are advised to visit the official Karpagam college website.", "Departments"),
        ("department facilities", "All departments are equipped with neat, well-maintained, and properly structured facilities to support academic and practical learning.", "Departments"),
        ("lab facilities", "All departments are equipped with neat, well-maintained, and properly structured facilities to support academic and practical learning.", "Departments"),
        ("department infrastructure", "All departments are equipped with neat, well-maintained, and properly structured facilities to support academic and practical learning.", "Departments"),
        ("faculty availability", "Faculty members are available in all departments during working hours, and students can approach them for academic clarifications.", "Departments"),
        ("department faculty", "Faculty members are available in all departments during working hours, and students can approach them for academic clarifications.", "Departments"),
        ("department timings", "All departments function from 9:00 AM to 5:00 PM on working days.", "Departments"),
        ("department timing", "All departments function from 9:00 AM to 5:00 PM on working days.", "Departments"),
        ("office hours", "All departments function from 9:00 AM to 5:00 PM on working days.", "Departments"),
        ("department working time", "All departments function from 9:00 AM to 5:00 PM on working days.", "Departments"),
        ("hod details", "Head of Department details can be found on the official website by visiting the Academic Zone and searching with the department name and “HOD”.", "Departments"),
        ("head of department", "Head of Department details can be found on the official website by visiting the Academic Zone and searching with the department name and “HOD”.", "Departments"),
        ("department head", "Head of Department details can be found on the official website by visiting the Academic Zone and searching with the department name and “HOD”.", "Departments"),
        ("new departments", "Information about newly introduced departments, if any, will be updated on the official college website.", "Departments"),
        ("newly introduced departments", "Information about newly introduced departments, if any, will be updated on the official college website.", "Departments"),
        ("department interaction", "Students can directly approach the respective department faculty during working hours for academic-related doubts.", "Departments"),
        ("department doubts", "Students can directly approach the respective department faculty during working hours for academic-related doubts.", "Departments"),
        ("ask faculty", "Students can directly approach the respective department faculty during working hours for academic-related doubts.", "Departments"),
        ("academic doubts", "Students can directly approach the respective department faculty during working hours for academic-related doubts.", "Departments"),
        ("department contact", "For department-related enquiries, you may contact the college at +91-422-2980011 to 14.", "Departments"),
        ("department contact number", "For department-related enquiries, you may contact the college at +91-422-2980011 to 14.", "Departments"),
        ("college phone number", "For department-related enquiries, you may contact the college at +91-422-2980011 to 14.", "Departments"),
        ("general department enquiry", "For any department-related queries, students are encouraged to visit the college campus or refer to the official website for accurate and updated information.", "Departments"),
        ("department enquiry", "For any department-related queries, students are encouraged to visit the college campus or refer to the official website for accurate and updated information.", "Departments"),
        ("department help", "For any department-related queries, students are encouraged to visit the college campus or refer to the official website for accurate and updated information.", "Departments"),

        # COURSES
        ("ug courses", "The college offers various undergraduate courses in Arts, Science, Commerce, Computer Applications, and Management streams.", "Courses"),
        ("undergraduate courses", "The college offers various undergraduate courses in Arts, Science, Commerce, Computer Applications, and Management streams.", "Courses"),
        ("degree courses", "The college offers various undergraduate courses in Arts, Science, Commerce, Computer Applications, and Management streams.", "Courses"),
        ("pg courses", "Yes, postgraduate courses are available in selected departments. Details can be checked on the official college website.", "Courses"),
        ("postgraduate courses", "Yes, postgraduate courses are available in selected departments. Details can be checked on the official college website.", "Courses"),
        ("master degree", "Yes, postgraduate courses are available in selected departments. Details can be checked on the official college website.", "Courses"),
        
        # NEW DETAILED COURSES
        ("engineering courses", "This chatbot currently provides information mainly for Arts, Science, and related programs. For engineering course details, please visit the official college website.", "Courses"),
        ("arts courses", "Yes, the college offers a wide range of Arts and Science courses through various specialized departments.", "Courses"),
        ("science courses", "Yes, the college offers a wide range of Arts and Science courses through various specialized departments.", "Courses"),
        ("mba", "The MBA program focuses on management skills, leadership, and business knowledge. Detailed information is available on the official website.", "Courses"),
        ("management course", "The MBA program focuses on management skills, leadership, and business knowledge. Detailed information is available on the official website.", "Courses"),
        ("mba details", "The MBA program focuses on management skills, leadership, and business knowledge. Detailed information is available on the official website.", "Courses"),
        ("course duration", "Most undergraduate courses are of three years duration, and postgraduate courses are usually two years.", "Courses"),
        ("how many years", "Most undergraduate courses are of three years duration, and postgraduate courses are usually two years.", "Courses"),
        ("course length", "Most undergraduate courses are of three years duration, and postgraduate courses are usually two years.", "Courses"),
        ("syllabus", "The course syllabus is designed as per university guidelines and includes both theory and practical subjects.", "Courses"),
        ("course syllabus", "The course syllabus is designed as per university guidelines and includes both theory and practical subjects.", "Courses"),
        ("subjects", "The course syllabus is designed as per university guidelines and includes both theory and practical subjects.", "Courses"),
        ("add-on courses", "Yes, add-on courses may be offered to enhance students’ skills along with the regular curriculum.", "Courses"),
        ("extra courses", "Yes, add-on courses may be offered to enhance students’ skills along with the regular curriculum.", "Courses"),
        ("certificate courses", "Certificate courses are available for students to gain additional knowledge and practical exposure.", "Courses"),
        ("short term courses", "Certificate courses are available for students to gain additional knowledge and practical exposure.", "Courses"),
        ("eligibility", "Eligibility for each course depends on the student’s qualifying examination. Exact criteria can be verified on the official website.", "Courses"),
        ("course eligibility", "Eligibility for each course depends on the student’s qualifying examination. Exact criteria can be verified on the official website.", "Courses"),
        ("required qualification", "Eligibility for each course depends on the student’s qualifying examination. Exact criteria can be verified on the official website.", "Courses"),
        
        # HOSTEL
        ("hostel facility", "Yes, hostel facilities are available for both boys and girls with compact and essential amenities.", "Hostel"),
        ("boys hostel", "Separate hostel facilities are provided for boys with dedicated rooms, canteen facilities, and basic services.", "Hostel"),
        ("girls hostel", "Yes, girls have a separate hostel with individual facilities designed for safety and comfort.", "Hostel"),
        ("hostel rooms", "Boys and girls are provided with separate rooms, along with access to canteen and cloth washing services.", "Hostel"),
        ("hostel canteen", "Hostel residents have access to a dedicated canteen that provides regular meals.", "Hostel"),
        ("hostel rules", "Hostel rules are strictly followed to ensure discipline, safety, and a comfortable living environment for students.", "Hostel"),
        ("hostel timing", "Hostel timings and rules are strictly maintained. Students are expected to follow the prescribed schedule.", "Hostel"),
        ("hostel fees", "Hostel fee details can be checked directly at the Admission Block of the college.", "Hostel"),
        ("hostel wifi", "WiFi connectivity is available in each hostel room for student use.", "Hostel"),
        ("hostel facilities", "Hostel facilities include separate rooms, canteen access, cloth washing services, and internet connectivity.", "Hostel"),
        
        # PLACEMENTS
        ("placement cell", "Yes, the Placement Cell is available and functions as a main department of the college.", "Placements"),
        ("placement process", "For company recruitment, students undergo various tests, followed by separate training sessions to prepare them for placement rounds.", "Placements"),
        ("recruiting companies", "Many top companies visit the college to hire students through campus placements.", "Placements"),
        ("highest package", "The highest placement package offered to students ranges from 8 to 10 LPA, depending on the company and role.", "Placements"),
        ("average salary", "The average salary package varies based on the company and student performance. Detailed information is available on the official website.", "Placements"),
        ("internship", "Yes, internship opportunities are available to help students gain practical industry experience.", "Placements"),
        ("placement training", "Placement training sessions are conducted to prepare students for aptitude tests, technical rounds, and interviews.", "Placements"),
        ("placement support", "The college provides 100% placement support to students. For detailed information about rounds and support, please visit the placement section of the official college website.", "Placements"),
        ("off campus placement", "Yes, off-campus placement support is also provided to eligible students.", "Placements"),
        ("placement materials", "Placement-related notes, recruitment details, and updates are available through the Placement Cell and the official college website.", "Placements"),

        # CAMPUS
        ("campus facilities", "The college provides well-maintained and fully functional facilities to support academic, sports, and student life activities.", "Campus"),
        ("library", "Library facilities are available on campus to support students’ academic and learning needs.", "Campus"),
        ("sports facilities", "The college has strong sports facilities and has secured first place in Coimbatore in various competitions, winning gold and silver medals.", "Campus"),
        ("gym", "Fitness and physical activity facilities are available as part of the campus amenities.", "Campus"),
        ("transport", "College bus facilities are available for students, including long-distance transportation.", "Campus"),
        ("campus wifi", "WiFi connectivity is available across the campus for students and staff.", "Campus"),
        ("canteen", "Canteen facilities are available on campus to serve students and staff.", "Campus"),
        ("medical facility", "Medical facilities are available on campus to handle health-related needs and emergencies.", "Campus"),
        ("campus timings", "The general timing for students is from 9:00 AM to 4:00 PM. Staff working hours may vary based on college requirements.", "Campus"),
        ("campus details", "For further and updated campus details, students are advised to visit the official college website.", "Campus"),

        # FACULTY
        ("faculty information", "Faculty details for each department, including contact information, are available on the official college website.", "Faculty"),
        ("faculty teaching approach", "Faculty members guide students in a friendly and respectful manner and support them throughout their academic journey.", "Faculty"),
        ("faculty support", "Faculty members provide academic guidance and help students understand subjects clearly.", "Faculty"),
        ("official faculty enquiries", "For official faculty-related information, students are advised to refer to the college website.", "Faculty"),
        ("faculty contact details", "Faculty contact details can be found department-wise on the official college website.", "Faculty"),
        ("faculty interaction", "Students can approach faculty members for academic doubts during working hours.", "Faculty"),
        ("faculty availability", "Faculty members are available during college working hours as per the department schedule.", "Faculty"),
        ("department faculty list", "The complete department-wise faculty list is available on the official college website.", "Faculty"),
        ("faculty professionalism", "Faculty members maintain a professional and supportive environment for students.", "Faculty"),
        ("guest lectures", "Guest lectures and expert sessions are conducted occasionally to enhance student learning.", "Faculty"),

        # EXAMINATIONS
        ("semester exams", "Semester examinations are conducted as per the academic calendar announced by the college.", "Examinations"),
        ("exam timetable", "Exam timetables are displayed on the college notice board and shared through official communication channels.", "Examinations"),
        ("internal assessment", "Internal assessment marks are calculated based on tests, assignments, and attendance as per college rules.", "Examinations"),
        ("exam rules", "All examination rules and regulations are strictly followed by students.", "Examinations"),
        ("exam discipline", "Strict discipline is maintained during examinations to ensure fairness and transparency.", "Examinations"),

        # EXAM RESULTS
        ("result publication", "Examination results are announced after evaluation through official college communication.", "Results"),
        ("online results", "Yes, results can be checked online through the official college email ID or website.", "Results"),
        ("result display", "Results are displayed through official receipts, the college notice board, and online platforms.", "Results"),
        ("revaluation", "Revaluation procedures are available as per college rules and timelines.", "Results"),
        ("arrear exams", "Arrear and supplementary exam details are announced by the examination section.", "Results"),
        ("marksheet", "Mark sheets are issued after result publication through the examination office.", "Results"),
        ("exam enquiries", "Students can contact the examination section for any exam-related queries.", "Results"),
        ("consolidated marksheet", "Consolidated mark sheets are provided after the successful completion of the course.", "Results"),
        ("exam notifications", "All exam-related notifications are shared through official college communication channels.", "Results"),
        ("exam section contact", "For examination-related assistance, students should contact the examination section through official college channels.", "Results"),

        # EXTRA-CURRICULAR
        ("extra curricular", "The college encourages students to participate in various extra-curricular activities for overall development.", "Extra-Curricular"),
        ("cultural events", "Cultural events are organized regularly to showcase students’ talents and creativity.", "Extra-Curricular"),
        ("competitions", "Students can participate in various competitions conducted at inter-college and intra-college levels.", "Extra-Curricular"),
        ("student events", "Many interesting events and programs are conducted throughout the academic year.", "Extra-Curricular"),
        ("student development", "Extra-curricular activities help students improve confidence, teamwork, and leadership skills.", "Extra-Curricular")
    ]
    
    print(f"Updating {len(updates)} items in database...")
    
    for q, a, cat in updates:
        cur.execute("SELECT id FROM faqs WHERE question = ?", (q,))
        row = cur.fetchone()
        if row:
            cur.execute("UPDATE faqs SET answer = ?, category = ? WHERE question = ?", (a, cat, q))
            # print(f"Updated: {q}")
        else:
            cur.execute("INSERT INTO faqs (question, answer, category) VALUES (?, ?, ?)", (q, a, cat))
            # print(f"Inserted: {q}")
            
    conn.commit()
    conn.close()
    print("Database update complete.")

if __name__ == "__main__":
    update_database()
