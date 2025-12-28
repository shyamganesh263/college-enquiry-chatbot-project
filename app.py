from flask import Flask, render_template, request, redirect, url_for, session, g, jsonify
import sqlite3
from werkzeug.security import check_password_hash, generate_password_hash
import difflib
import os
import random

app = Flask(__name__)
app.secret_key = 'change_this_secret_key_to_env_var_in_production'
DATABASE = 'college.db'


def init_database():
    """Initialize database with tables and sample data if they don't exist"""
    try:
        conn = sqlite3.connect(DATABASE, check_same_thread=False)
        cur = conn.cursor()
        
        # Read and execute schema
        schema_path = os.path.join(os.path.dirname(__file__), 'schema.sql')
        if os.path.exists(schema_path):
            with open(schema_path, 'r', encoding='utf-8') as f:
                schema_sql = f.read()
            cur.executescript(schema_sql)
        
        # Create admin user if it doesn't exist
        admin_user = 'admin'
        admin_pass = 'admin'
        cur.execute("SELECT id FROM users WHERE username = ?", (admin_user,))
        if cur.fetchone() is None:
            hashed = generate_password_hash(admin_pass)
            cur.execute("INSERT INTO users (username, password) VALUES (?, ?)", (admin_user, hashed))
            print(f"Created admin user: {admin_user}/{admin_pass}")
        
        # Insert comprehensive FAQs if they don't exist
        sample_faqs = [
            # ADMISSION Category
            ("admission", "Admissions are offered for undergraduate and postgraduate programs based on eligibility criteria set by the institution. Students can apply online or offline by submitting required academic documents and completing the admission process within the given timeline.", "Admission"),
            ("admission details", "Admissions are offered for undergraduate and postgraduate programs based on eligibility criteria set by the institution. Students can apply online or offline by submitting required academic documents and completing the admission process within the given timeline.", "Admission"),
            ("how to join this college", "Admissions are offered for undergraduate and postgraduate programs based on eligibility criteria set by the institution. Students can apply online or offline by submitting required academic documents and completing the admission process within the given timeline.", "Admission"),
            ("admission process", "Admissions are offered for undergraduate and postgraduate programs based on eligibility criteria set by the institution. Students can apply online or offline by submitting required academic documents and completing the admission process within the given timeline.", "Admission"),
            ("eligibility", "Admissions are offered for undergraduate and postgraduate programs based on eligibility criteria set by the institution. Students can apply online or offline by submitting required academic documents and completing the admission process within the given timeline.", "Admission"),
            ("admission open", "Admissions are offered for undergraduate and postgraduate programs based on eligibility criteria set by the institution. Students can apply online or offline by submitting required academic documents and completing the admission process within the given timeline.", "Admission"),
            ("documents required", "Admissions are offered for undergraduate and postgraduate programs based on eligibility criteria set by the institution. Students can apply online or offline by submitting required academic documents and completing the admission process within the given timeline.", "Admission"),
            ("seat availability", "Admissions are offered for undergraduate and postgraduate programs based on eligibility criteria set by the institution. Students can apply online or offline by submitting required academic documents and completing the admission process within the given timeline.", "Admission"),
            ("apply online", "Admissions are offered for undergraduate and postgraduate programs based on eligibility criteria set by the institution. Students can apply online or offline by submitting required academic documents and completing the admission process within the given timeline.", "Admission"),
            ("admission enquiry", "Admissions are offered for undergraduate and postgraduate programs based on eligibility criteria set by the institution. Students can apply online or offline by submitting required academic documents and completing the admission process within the given timeline.", "Admission"),
            
            # COURSES Category
            ("courses", "The college offers a wide range of undergraduate and postgraduate programs across various departments. Each course has a defined duration, syllabus, and eligibility criteria designed to support academic and career growth.", "Courses"),
            ("courses offered", "The college offers a wide range of undergraduate and postgraduate programs across various departments. Each course has a defined duration, syllabus, and eligibility criteria designed to support academic and career growth.", "Courses"),
            ("ug courses", "The college offers a wide range of undergraduate and postgraduate programs across various departments. Each course has a defined duration, syllabus, and eligibility criteria designed to support academic and career growth.", "Courses"),
            ("pg courses", "The college offers a wide range of undergraduate and postgraduate programs across various departments. Each course has a defined duration, syllabus, and eligibility criteria designed to support academic and career growth.", "Courses"),
            ("engineering courses", "The college offers a wide range of undergraduate and postgraduate programs across various departments. Each course has a defined duration, syllabus, and eligibility criteria designed to support academic and career growth.", "Courses"),
            ("department list", "The college offers a wide range of undergraduate and postgraduate programs across various departments. Each course has a defined duration, syllabus, and eligibility criteria designed to support academic and career growth.", "Courses"),
            ("course duration", "The college offers a wide range of undergraduate and postgraduate programs across various departments. Each course has a defined duration, syllabus, and eligibility criteria designed to support academic and career growth.", "Courses"),
            ("syllabus", "The college offers a wide range of undergraduate and postgraduate programs across various departments. Each course has a defined duration, syllabus, and eligibility criteria designed to support academic and career growth.", "Courses"),
            ("best course", "The college offers a wide range of undergraduate and postgraduate programs across various departments. Each course has a defined duration, syllabus, and eligibility criteria designed to support academic and career growth.", "Courses"),
            ("course details", "The college offers a wide range of undergraduate and postgraduate programs across various departments. Each course has a defined duration, syllabus, and eligibility criteria designed to support academic and career growth.", "Courses"),
            
            # FEES Category
            ("fees", "The fee structure varies depending on the selected course and program level. Students can pay fees semester-wise or yearly, and eligible students may apply for scholarships or fee concessions.", "Fees"),
            ("fee structure", "The fee structure varies depending on the selected course and program level. Students can pay fees semester-wise or yearly, and eligible students may apply for scholarships or fee concessions.", "Fees"),
            ("course fees", "The fee structure varies depending on the selected course and program level. Students can pay fees semester-wise or yearly, and eligible students may apply for scholarships or fee concessions.", "Fees"),
            ("total fees", "The fee structure varies depending on the selected course and program level. Students can pay fees semester-wise or yearly, and eligible students may apply for scholarships or fee concessions.", "Fees"),
            ("semester fees", "The fee structure varies depending on the selected course and program level. Students can pay fees semester-wise or yearly, and eligible students may apply for scholarships or fee concessions.", "Fees"),
            ("scholarship", "The fee structure varies depending on the selected course and program level. Students can pay fees semester-wise or yearly, and eligible students may apply for scholarships or fee concessions.", "Fees"),
            ("fee payment", "The fee structure varies depending on the selected course and program level. Students can pay fees semester-wise or yearly, and eligible students may apply for scholarships or fee concessions.", "Fees"),
            ("installment", "The fee structure varies depending on the selected course and program level. Students can pay fees semester-wise or yearly, and eligible students may apply for scholarships or fee concessions.", "Fees"),
            ("refund policy", "The fee structure varies depending on the selected course and program level. Students can pay fees semester-wise or yearly, and eligible students may apply for scholarships or fee concessions.", "Fees"),
            ("fees enquiry", "The fee structure varies depending on the selected course and program level. Students can pay fees semester-wise or yearly, and eligible students may apply for scholarships or fee concessions.", "Fees"),
            
            # ACADEMICS Category
            ("academics", "The academic system follows a semester-based structure with continuous assessment through internal exams and assignments. Experienced faculty members use effective teaching methods to ensure quality education and academic consistency.", "Academics"),
            ("academic system", "The academic system follows a semester-based structure with continuous assessment through internal exams and assignments. Experienced faculty members use effective teaching methods to ensure quality education and academic consistency.", "Academics"),
            ("semester pattern", "The academic system follows a semester-based structure with continuous assessment through internal exams and assignments. Experienced faculty members use effective teaching methods to ensure quality education and academic consistency.", "Academics"),
            ("attendance", "The academic system follows a semester-based structure with continuous assessment through internal exams and assignments. Experienced faculty members use effective teaching methods to ensure quality education and academic consistency.", "Academics"),
            ("internal marks", "The academic system follows a semester-based structure with continuous assessment through internal exams and assignments. Experienced faculty members use effective teaching methods to ensure quality education and academic consistency.", "Academics"),
            ("class timings", "The academic system follows a semester-based structure with continuous assessment through internal exams and assignments. Experienced faculty members use effective teaching methods to ensure quality education and academic consistency.", "Academics"),
            ("timetable", "The academic system follows a semester-based structure with continuous assessment through internal exams and assignments. Experienced faculty members use effective teaching methods to ensure quality education and academic consistency.", "Academics"),
            ("teaching method", "The academic system follows a semester-based structure with continuous assessment through internal exams and assignments. Experienced faculty members use effective teaching methods to ensure quality education and academic consistency.", "Academics"),
            ("academic calendar", "The academic system follows a semester-based structure with continuous assessment through internal exams and assignments. Experienced faculty members use effective teaching methods to ensure quality education and academic consistency.", "Academics"),
            ("academic rules", "The academic system follows a semester-based structure with continuous assessment through internal exams and assignments. Experienced faculty members use effective teaching methods to ensure quality education and academic consistency.", "Academics"),
            
            # EXAMINATIONS Category
            ("examinations", "Examinations are conducted according to the academic calendar issued by the institution. Students must obtain their hall tickets before exams and strictly follow examination rules and guidelines.", "Examinations"),
            ("exam details", "Examinations are conducted according to the academic calendar issued by the institution. Students must obtain their hall tickets before exams and strictly follow examination rules and guidelines.", "Examinations"),
            ("exam pattern", "Examinations are conducted according to the academic calendar issued by the institution. Students must obtain their hall tickets before exams and strictly follow examination rules and guidelines.", "Examinations"),
            ("exam schedule", "Examinations are conducted according to the academic calendar issued by the institution. Students must obtain their hall tickets before exams and strictly follow examination rules and guidelines.", "Examinations"),
            ("hall ticket", "Examinations are conducted according to the academic calendar issued by the institution. Students must obtain their hall tickets before exams and strictly follow examination rules and guidelines.", "Examinations"),
            ("arrear exam", "Examinations are conducted according to the academic calendar issued by the institution. Students must obtain their hall tickets before exams and strictly follow examination rules and guidelines.", "Examinations"),
            ("supplementary exam", "Examinations are conducted according to the academic calendar issued by the institution. Students must obtain their hall tickets before exams and strictly follow examination rules and guidelines.", "Examinations"),
            ("exam rules", "Examinations are conducted according to the academic calendar issued by the institution. Students must obtain their hall tickets before exams and strictly follow examination rules and guidelines.", "Examinations"),
            ("exam fees", "Examinations are conducted according to the academic calendar issued by the institution. Students must obtain their hall tickets before exams and strictly follow examination rules and guidelines.", "Examinations"),
            ("exam help", "Examinations are conducted according to the academic calendar issued by the institution. Students must obtain their hall tickets before exams and strictly follow examination rules and guidelines.", "Examinations"),
            
            # EXAM RESULTS Category
            ("results", "Examination results are published online after the evaluation process is completed. Students can apply for revaluation or supplementary exams, and official mark sheets are issued by the examination office.", "Exam Results"),
            ("exam results", "Examination results are published online after the evaluation process is completed. Students can apply for revaluation or supplementary exams, and official mark sheets are issued by the examination office.", "Exam Results"),
            ("result date", "Examination results are published online after the evaluation process is completed. Students can apply for revaluation or supplementary exams, and official mark sheets are issued by the examination office.", "Exam Results"),
            ("check result", "Examination results are published online after the evaluation process is completed. Students can apply for revaluation or supplementary exams, and official mark sheets are issued by the examination office.", "Exam Results"),
            ("arrear result", "Examination results are published online after the evaluation process is completed. Students can apply for revaluation or supplementary exams, and official mark sheets are issued by the examination office.", "Exam Results"),
            ("revaluation", "Examination results are published online after the evaluation process is completed. Students can apply for revaluation or supplementary exams, and official mark sheets are issued by the examination office.", "Exam Results"),
            ("mark sheet", "Examination results are published online after the evaluation process is completed. Students can apply for revaluation or supplementary exams, and official mark sheets are issued by the examination office.", "Exam Results"),
            ("certificate", "Examination results are published online after the evaluation process is completed. Students can apply for revaluation or supplementary exams, and official mark sheets are issued by the examination office.", "Exam Results"),
            ("result help", "Examination results are published online after the evaluation process is completed. Students can apply for revaluation or supplementary exams, and official mark sheets are issued by the examination office.", "Exam Results"),
            ("result enquiry", "Examination results are published online after the evaluation process is completed. Students can apply for revaluation or supplementary exams, and official mark sheets are issued by the examination office.", "Exam Results"),
            
            # PLACEMENTS - GENERAL Category
            ("placements", "The college has a dedicated placement cell that supports students in securing job opportunities. Training programs, internships, and campus recruitment drives are conducted with reputed companies.", "Placements"),
            ("placement details", "The college has a dedicated placement cell that supports students in securing job opportunities. Training programs, internships, and campus recruitment drives are conducted with reputed companies.", "Placements"),
            ("placement support", "The college has a dedicated placement cell that supports students in securing job opportunities. Training programs, internships, and campus recruitment drives are conducted with reputed companies.", "Placements"),
            ("companies", "The college has a dedicated placement cell that supports students in securing job opportunities. Training programs, internships, and campus recruitment drives are conducted with reputed companies.", "Placements"),
            ("recruiters", "The college has a dedicated placement cell that supports students in securing job opportunities. Training programs, internships, and campus recruitment drives are conducted with reputed companies.", "Placements"),
            ("average package", "The college has a dedicated placement cell that supports students in securing job opportunities. Training programs, internships, and campus recruitment drives are conducted with reputed companies.", "Placements"),
            ("highest package", "The college has a dedicated placement cell that supports students in securing job opportunities. Training programs, internships, and campus recruitment drives are conducted with reputed companies.", "Placements"),
            ("internship", "The college has a dedicated placement cell that supports students in securing job opportunities. Training programs, internships, and campus recruitment drives are conducted with reputed companies.", "Placements"),
            ("placement cell", "The college has a dedicated placement cell that supports students in securing job opportunities. Training programs, internships, and campus recruitment drives are conducted with reputed companies.", "Placements"),
            ("placement training", "The college has a dedicated placement cell that supports students in securing job opportunities. Training programs, internships, and campus recruitment drives are conducted with reputed companies.", "Placements"),
            
            # PLACEMENTS - DETAILED Category
            ("placement rules", "Placement eligibility is based on academic performance, attendance, and placement guidelines. Students receive continuous training through mock tests and interviews to improve employability skills.", "Placements Detailed"),
            ("placement eligibility", "Placement eligibility is based on academic performance, attendance, and placement guidelines. Students receive continuous training through mock tests and interviews to improve employability skills.", "Placements Detailed"),
            ("cgpa requirement", "Placement eligibility is based on academic performance, attendance, and placement guidelines. Students receive continuous training through mock tests and interviews to improve employability skills.", "Placements Detailed"),
            ("arrear placement", "Placement eligibility is based on academic performance, attendance, and placement guidelines. Students receive continuous training through mock tests and interviews to improve employability skills.", "Placements Detailed"),
            ("placement registration", "Placement eligibility is based on academic performance, attendance, and placement guidelines. Students receive continuous training through mock tests and interviews to improve employability skills.", "Placements Detailed"),
            ("mock interview", "Placement eligibility is based on academic performance, attendance, and placement guidelines. Students receive continuous training through mock tests and interviews to improve employability skills.", "Placements Detailed"),
            ("mock test", "Placement eligibility is based on academic performance, attendance, and placement guidelines. Students receive continuous training through mock tests and interviews to improve employability skills.", "Placements Detailed"),
            ("placement drive", "Placement eligibility is based on academic performance, attendance, and placement guidelines. Students receive continuous training through mock tests and interviews to improve employability skills.", "Placements Detailed"),
            ("on-campus placement", "Placement eligibility is based on academic performance, attendance, and placement guidelines. Students receive continuous training through mock tests and interviews to improve employability skills.", "Placements Detailed"),
            ("placement statistics", "Placement eligibility is based on academic performance, attendance, and placement guidelines. Students receive continuous training through mock tests and interviews to improve employability skills.", "Placements Detailed"),
            
            # FAQ - GENERAL COLLEGE Category
            ("college rules", "The college follows well-defined rules regarding discipline, attendance, and campus conduct. Facilities such as transport, canteen, medical support, and grievance handling are available for students.", "General College"),
            ("college timings", "The college follows well-defined rules regarding discipline, attendance, and campus conduct. Facilities such as transport, canteen, medical support, and grievance handling are available for students.", "General College"),
            ("holidays", "The college follows well-defined rules regarding discipline, attendance, and campus conduct. Facilities such as transport, canteen, medical support, and grievance handling are available for students.", "General College"),
            ("uniform", "The college follows well-defined rules regarding discipline, attendance, and campus conduct. Facilities such as transport, canteen, medical support, and grievance handling are available for students.", "General College"),
            ("id card", "The college follows well-defined rules regarding discipline, attendance, and campus conduct. Facilities such as transport, canteen, medical support, and grievance handling are available for students.", "General College"),
            ("mobile phone rules", "The college follows well-defined rules regarding discipline, attendance, and campus conduct. Facilities such as transport, canteen, medical support, and grievance handling are available for students.", "General College"),
            ("ragging rules", "The college follows well-defined rules regarding discipline, attendance, and campus conduct. Facilities such as transport, canteen, medical support, and grievance handling are available for students.", "General College"),
            ("transport facility", "The college follows well-defined rules regarding discipline, attendance, and campus conduct. Facilities such as transport, canteen, medical support, and grievance handling are available for students.", "General College"),
            ("canteen", "The college follows well-defined rules regarding discipline, attendance, and campus conduct. Facilities such as transport, canteen, medical support, and grievance handling are available for students.", "General College"),
            ("general enquiry", "The college follows well-defined rules regarding discipline, attendance, and campus conduct. Facilities such as transport, canteen, medical support, and grievance handling are available for students.", "General College"),
            
            # CAMPUS & FACULTIES Category
            ("campus", "The campus is equipped with modern infrastructure including laboratories, library, hostels, and sports facilities. Faculty members are qualified and experienced, providing strong academic guidance and student support.", "Campus & Faculties"),
            ("campus facilities", "The campus is equipped with modern infrastructure including laboratories, library, hostels, and sports facilities. Faculty members are qualified and experienced, providing strong academic guidance and student support.", "Campus & Faculties"),
            ("infrastructure", "The campus is equipped with modern infrastructure including laboratories, library, hostels, and sports facilities. Faculty members are qualified and experienced, providing strong academic guidance and student support.", "Campus & Faculties"),
            ("labs", "The campus is equipped with modern infrastructure including laboratories, library, hostels, and sports facilities. Faculty members are qualified and experienced, providing strong academic guidance and student support.", "Campus & Faculties"),
            ("library", "The campus is equipped with modern infrastructure including laboratories, library, hostels, and sports facilities. Faculty members are qualified and experienced, providing strong academic guidance and student support.", "Campus & Faculties"),
            ("hostel", "The campus is equipped with modern infrastructure including laboratories, library, hostels, and sports facilities. Faculty members are qualified and experienced, providing strong academic guidance and student support.", "Campus & Faculties"),
            ("sports facilities", "The campus is equipped with modern infrastructure including laboratories, library, hostels, and sports facilities. Faculty members are qualified and experienced, providing strong academic guidance and student support.", "Campus & Faculties"),
            ("faculty details", "The campus is equipped with modern infrastructure including laboratories, library, hostels, and sports facilities. Faculty members are qualified and experienced, providing strong academic guidance and student support.", "Campus & Faculties"),
            ("staff qualification", "The campus is equipped with modern infrastructure including laboratories, library, hostels, and sports facilities. Faculty members are qualified and experienced, providing strong academic guidance and student support.", "Campus & Faculties"),
            ("student life", "The campus is equipped with modern infrastructure including laboratories, library, hostels, and sports facilities. Faculty members are qualified and experienced, providing strong academic guidance and student support.", "Campus & Faculties"),
            
            # CONTACT & ENQUIRY Category
            ("contact", "Students and parents can contact the college through phone, email, or by visiting the campus during office hours. All official contact details and location information are available through the enquiry desk and college website.", "Contact & Enquiry"),
            ("contact details", "Students and parents can contact the college through phone, email, or by visiting the campus during office hours. All official contact details and location information are available through the enquiry desk and college website.", "Contact & Enquiry"),
            ("phone number", "Students and parents can contact the college through phone, email, or by visiting the campus during office hours. All official contact details and location information are available through the enquiry desk and college website.", "Contact & Enquiry"),
            ("email", "Students and parents can contact the college through phone, email, or by visiting the campus during office hours. All official contact details and location information are available through the enquiry desk and college website.", "Contact & Enquiry"),
            ("office address", "Students and parents can contact the college through phone, email, or by visiting the campus during office hours. All official contact details and location information are available through the enquiry desk and college website.", "Contact & Enquiry"),
            ("office timing", "Students and parents can contact the college through phone, email, or by visiting the campus during office hours. All official contact details and location information are available through the enquiry desk and college website.", "Contact & Enquiry"),
            ("enquiry number", "Students and parents can contact the college through phone, email, or by visiting the campus during office hours. All official contact details and location information are available through the enquiry desk and college website.", "Contact & Enquiry"),
            ("help desk", "Students and parents can contact the college through phone, email, or by visiting the campus during office hours. All official contact details and location information are available through the enquiry desk and college website.", "Contact & Enquiry"),
            ("visit college", "Students and parents can contact the college through phone, email, or by visiting the campus during office hours. All official contact details and location information are available through the enquiry desk and college website.", "Contact & Enquiry"),
            ("location", "Students and parents can contact the college through phone, email, or by visiting the campus during office hours. All official contact details and location information are available through the enquiry desk and college website.", "Contact & Enquiry"),
            
            # NEW DETAILED ADMISSIONS INTENTS
            ("admission start", "Admissions are currently open. Students are advised to apply as early as possible for better course availability.", "Admission"),
            ("when admission begins", "Admissions are currently open. Students are advised to apply as early as possible for better course availability.", "Admission"),
            ("admission open", "Admissions are currently open. Students are advised to apply as early as possible for better course availability.", "Admission"),
            
            ("admission process", "The admission process includes checking eligibility, submitting required documents, paying the admission fee, and confirming the seat through the college.", "Admission"),
            ("how to apply", "The admission process includes checking eligibility, submitting required documents, paying the admission fee, and confirming the seat through the college.", "Admission"),
            ("admission steps", "The admission process includes checking eligibility, submitting required documents, paying the admission fee, and confirming the seat through the college.", "Admission"),
            
            ("online admission", "Yes, online admissions are available. Students can apply through the official website at www.karpagam.login .", "Admission"),
            ("apply online", "Yes, online admissions are available. Students can apply through the official website at www.karpagam.login .", "Admission"),
            ("online application", "Yes, online admissions are available. Students can apply through the official website at www.karpagam.login .", "Admission"),
            
            ("eligibility", "Eligibility is checked based on the student’s 10th and 12th standard mark sheets.", "Admission"),
            ("admission criteria", "Eligibility is checked based on the student’s 10th and 12th standard mark sheets.", "Admission"),
            ("required marks", "Eligibility is checked based on the student’s 10th and 12th standard mark sheets.", "Admission"),
            
            ("entrance exam", "No separate entrance exam is required. Admission is based on academic performance in 10th and 12th standard.", "Admission"),
            ("admission test", "No separate entrance exam is required. Admission is based on academic performance in 10th and 12th standard.", "Admission"),
            
            ("management quota", "For management quota and special admission details, students are requested to contact the college directly.", "Admission"),
            ("direct admission", "For management quota and special admission details, students are requested to contact the college directly.", "Admission"),
            
            ("counselling", "Counselling is conducted to verify documents, confirm eligibility, and guide students in course selection.", "Admission"),
            ("admission counselling", "Counselling is conducted to verify documents, confirm eligibility, and guide students in course selection.", "Admission"),
            
            ("required documents", "Students must bring the following documents for admission: 10th Mark Sheet, 12th Mark Sheet, Community Certificate, Aadhaar Card, Two Passport Size Photographs.", "Admission"),
            ("admission documents", "Students must bring the following documents for admission: 10th Mark Sheet, 12th Mark Sheet, Community Certificate, Aadhaar Card, Two Passport Size Photographs.", "Admission"),
            ("certificates required", "Students must bring the following documents for admission: 10th Mark Sheet, 12th Mark Sheet, Community Certificate, Aadhaar Card, Two Passport Size Photographs.", "Admission"),
            
            ("lateral entry", "Lateral entry admission details can be obtained by contacting the college admission office.", "Admission"),
            ("diploma admission", "Lateral entry admission details can be obtained by contacting the college admission office.", "Admission"),
            
            ("diploma students admission", "Diploma students can enquire about eligible courses by contacting the college directly.", "Admission"),
            
            ("NRI quota", "For NRI quota admission details, students should contact the college administration through the official website.", "Admission"),
            ("NRI admission", "For NRI quota admission details, students should contact the college administration through the official website.", "Admission"),
            
            ("admission last date", "The admission last date varies by course. Students are advised to check the official college website for updates.", "Admission"),
            ("deadline", "The admission last date varies by course. Students are advised to check the official college website for updates.", "Admission"),
            
            ("spot admission", "Spot admissions may be available based on seat availability. Interested students should contact the college directly.", "Admission"),
            ("last minute admission", "Spot admissions may be available based on seat availability. Interested students should contact the college directly.", "Admission"),
            
            ("admission fees", "Admission fees depend on the selected course. For example: BSc: ₹45,000, BCA: ₹45,000, BSc IT: ₹40,000. For complete and updated fee details, please contact the college through the official website.", "Admission"),
            ("course fees", "Admission fees depend on the selected course. For example: BSc: ₹45,000, BCA: ₹45,000, BSc IT: ₹40,000. For complete and updated fee details, please contact the college through the official website.", "Admission"),
            ("fee structure", "Admission fees depend on the selected course. For example: BSc: ₹45,000, BCA: ₹45,000, BSc IT: ₹40,000. For complete and updated fee details, please contact the college through the official website.", "Admission"),
            
            ("admission contact", "If you have any admission or fee-related doubts, you can contact the college through the official website or admission office for accurate information.", "Admission"),
            ("help", "If you have any admission or fee-related doubts, you can contact the college through the official website or admission office for accurate information.", "Admission"),
            ("enquiry", "If you have any admission or fee-related doubts, you can contact the college through the official website or admission office for accurate information.", "Admission"),
            
            # NEW DETAILED FEES INTENTS
            ("tuition fees", "Tuition fees depend on the selected program and follow university guidelines.", "Fees"),
            ("hostel fees", "Hostel fees are charged separately and depend on room type and facilities.", "Fees"),
            ("pay fees in parts", "Yes, fees can be paid in installments as per college policy.", "Fees"),
            ("pay fees online", "Online fee payment is available through the college portal.", "Fees"),
            ("first year fees", "First-year fees include tuition fees, admission fees, and other applicable charges.", "Fees"),
            ("fee concession", "Eligible students receiving scholarships may get fee concessions as per government norms.", "Fees"),
            ("penalty", "Late fee payment may attract a penalty according to college rules.", "Fees"),
            ("fee receipt", "Fee receipts can be downloaded from the student login portal.", "Fees"),
            ("download receipt", "Fee receipts can be downloaded from the student login portal.", "Fees"),
            
            # NEW DEPARTMENTS INTENTS
            ("departments count", "The college has multiple departments covering engineering, science, and management disciplines.", "Departments"),
            ("computer science department", "The Computer Science department offers modern labs, updated curriculum, and experienced faculty.", "Departments"),
            ("mechanical department", "The Mechanical department is equipped with well-maintained workshops and laboratories.", "Departments"),
            ("electronics department", "The Electronics department focuses on practical learning with advanced lab facilities.", "Departments"),
            ("civil department", "The Civil department provides hands-on training through labs and site-oriented learning.", "Departments"),
            
            # NEW EXAMS & RESULTS INTENTS
            ("pass percentage", "The pass percentage varies each year based on academic performance.", "Exam Results"),
            ("result complaint", "Students can apply for result grievances through the exam section within the specified time.", "Exam Results"),
            ("marks issue", "Students can apply for result grievances through the exam section within the specified time.", "Exam Results"),
            ("marksheet", "Mark sheets are issued after result publication through the examination office.", "Exam Results"),
            ("consolidated marksheet", "Consolidated mark sheets are provided after completion of the course.", "Exam Results"),
            ("exam section contact", "Students can contact the examination section during office hours for exam-related queries.", "Exam Results"),
            
            # NEW GREETINGS INTENTS
            ("hi", "Hello! Welcome to the college enquiry chatbot. How can I assist you today?", "Greetings"),
            ("hello", "Hello! Welcome to the college enquiry chatbot. How can I assist you today?", "Greetings"),
            ("hey", "Hello! Welcome to the college enquiry chatbot. How can I assist you today?", "Greetings"),
            ("good morning", "Hello! Welcome to the college enquiry chatbot. How can I assist you today?", "Greetings"),
            ("good evening", "Hello! Welcome to the college enquiry chatbot. How can I assist you today?", "Greetings"),
            ("hi there", "Hi there! I'm here to help you with admissions, courses, fees, and more. What would you like to know?", "Greetings"),
            ("hello bot", "Hi there! I'm here to help you with admissions, courses, fees, and more. What would you like to know?", "Greetings"),
            ("hey assistant", "Hi there! I'm here to help you with admissions, courses, fees, and more. What would you like to know?", "Greetings"),
            ("can you help", "Of course! Please ask your question related to the college, and I'll do my best to help you.", "Greetings"),
            ("need help", "Of course! Please ask your question related to the college, and I'll do my best to help you.", "Greetings"),
            ("help me", "Of course! Please ask your question related to the college, and I'll do my best to help you.", "Greetings"),
            ("start", "Welcome! You can ask me anything about admissions, departments, fees, hostel, placements, exams, or campus facilities.", "Greetings"),
            ("begin", "Welcome! You can ask me anything about admissions, departments, fees, hostel, placements, exams, or campus facilities.", "Greetings"),
            ("welcome", "Welcome! You can ask me anything about admissions, departments, fees, hostel, placements, exams, or campus facilities.", "Greetings"),
            ("open chatbot", "Welcome! You can ask me anything about admissions, departments, fees, hostel, placements, exams, or campus facilities.", "Greetings"),
            ("what can you do", "I'm a college enquiry assistant. I can provide information about admissions, courses, fees, hostel, placements, faculty, and exams.", "Greetings"),
            ("who are you", "I'm a college enquiry assistant. I can provide information about admissions, courses, fees, hostel, placements, faculty, and exams.", "Greetings"),
            
            # UPDATED ADMISSION DETAILS - Detailed prompts
            ("admission begins", "Admissions usually begin in the months of May and June every academic year.", "Admission"),
            ("admission month", "Admissions usually begin in the months of May and June every academic year.", "Admission"),
            ("when do admissions start", "Admissions usually begin in the months of May and June every academic year.", "Admission"),
            ("admission months", "Admissions usually begin in the months of May and June every academic year.", "Admission"),
            
            ("admission process includes", "The admission process includes application submission, eligibility verification, and counselling.", "Admission"),
            ("steps in admission", "The admission process includes application submission, eligibility verification, and counselling.", "Admission"),
            
            ("online admission available", "Yes, online admission facility is available through the official college website.", "Admission"),
            ("online admission facility", "Yes, online admission facility is available through the official college website.", "Admission"),
            
            ("eligibility depends", "Eligibility depends on the course and follows university and government norms.", "Admission"),
            ("eligibility for courses", "Eligibility depends on the course and follows university and government norms.", "Admission"),
            
            ("entrance exam required", "Entrance exams are required only for selected courses as per regulations.", "Admission"),
            ("which courses need entrance exam", "Entrance exams are required only for selected courses as per regulations.", "Admission"),
            
            ("management quota available", "Management quota admissions are available for eligible students.", "Admission"),
            
            ("how is counselling conducted", "Counselling is conducted based on merit, availability of seats, and reservation rules.", "Admission"),
            ("counselling basis", "Counselling is conducted based on merit, availability of seats, and reservation rules.", "Admission"),
            
            ("admission documents include", "Required documents include mark sheets, transfer certificate, ID proof, and photographs.", "Admission"),
            ("what documents needed", "Required documents include mark sheets, transfer certificate, ID proof, and photographs.", "Admission"),
            
            ("lateral entry available", "Lateral entry admission is available for eligible diploma students.", "Admission"),
            ("diploma to degree", "Lateral entry admission is available for eligible diploma students.", "Admission"),
            
            ("diploma students apply", "Diploma students can apply directly for second-year admission.", "Admission"),
            ("diploma second year", "Diploma students can apply directly for second-year admission.", "Admission"),
            
            ("NRI quota", "NRI quota admissions are offered with separate eligibility and fee structure.", "Admission"),
            ("NRI admission details", "NRI quota admissions are offered with separate eligibility and fee structure.", "Admission"),
            
            ("admission last date announcement", "The last date for admission will be announced on the official website.", "Admission"),
            ("when is last date", "The last date for admission will be announced on the official website.", "Admission"),
            
            ("spot admission conducted", "Spot admissions are conducted if seats are available after counselling.", "Admission"),
            
            ("after admission confirmation", "After admission confirmation, students must complete fee payment and document verification.", "Admission"),
            ("what after admission", "After admission confirmation, students must complete fee payment and document verification.", "Admission"),
            
            ("admission helpline", "Admission helpline details are available on the college website.", "Admission"),
            ("admission contact number", "Admission helpline details are available on the college website.", "Admission"),
            
            # UPDATED FEE DETAILS - Detailed prompts
            ("course wise fees", "Course-wise fee details vary and can be obtained from the admission office.", "Fees"),
            ("fees for each course", "Course-wise fee details vary and can be obtained from the admission office.", "Fees"),
            
            ("tuition fees semester", "Tuition fees are collected semester-wise as per university norms.", "Fees"),
            ("semester wise tuition", "Tuition fees are collected semester-wise as per university norms.", "Fees"),
            
            ("hostel fees separate", "Hostel fees are separate from tuition fees.", "Fees"),
            ("hostel fee included", "Hostel fees are separate from tuition fees.", "Fees"),
            
            ("fee installments allowed", "Fee installments are allowed for eligible students with approval.", "Fees"),
            ("can pay fees in parts", "Fee installments are allowed for eligible students with approval.", "Fees"),
            
            ("online fee payment available", "Online fee payment options are available.", "Fees"),
            ("pay fees online", "Online fee payment options are available.", "Fees"),
            
            ("first year total fees", "First-year total fees depend on the selected course and category.", "Fees"),
            ("first year fee amount", "First-year total fees depend on the selected course and category.", "Fees"),
            
            ("scholarships reduce fees", "Scholarships may reduce the overall fee amount for eligible students.", "Fees"),
            ("fee reduction scholarship", "Scholarships may reduce the overall fee amount for eligible students.", "Fees"),
            
            ("late fee penalty", "Late fee payment may attract a penalty as per college rules.", "Fees"),
            ("penalty for late payment", "Late fee payment may attract a penalty as per college rules.", "Fees"),
            
            ("fee refund policy", "Fee refunds are processed according to the college refund policy.", "Fees"),
            ("can i get fee refund", "Fee refunds are processed according to the college refund policy.", "Fees"),
            
            ("download fee receipt", "Fee receipts can be downloaded from the student portal.", "Fees"),
            ("fee receipt download", "Fee receipts can be downloaded from the student portal.", "Fees"),
            
            # UPDATED DEPARTMENT DETAILS - Detailed prompts
            ("multiple departments", "The college offers multiple departments across engineering and other streams.", "Departments"),
            ("how many departments", "The college offers multiple departments across engineering and other streams.", "Departments"),
            
            ("computer science department details", "The Computer Science department provides modern labs and updated curriculum.", "Departments"),
            ("CSE department", "The Computer Science department provides modern labs and updated curriculum.", "Departments"),
            
            ("mechanical department details", "Mechanical department has well-equipped workshops and laboratories.", "Departments"),
            ("mechanical engineering department", "Mechanical department has well-equipped workshops and laboratories.", "Departments"),
            
            ("electronics department details", "The Electronics department has experienced faculty members.", "Departments"),
            ("ECE department", "The Electronics department has experienced faculty members.", "Departments"),
            
            ("civil department details", "Civil department offers practical-based lab facilities.", "Departments"),
            ("civil engineering department", "Civil department offers practical-based lab facilities.", "Departments"),
            
            ("department intake capacity", "Department-wise intake capacity is fixed by the affiliating university.", "Departments"),
            ("seats in each department", "Department-wise intake capacity is fixed by the affiliating university.", "Departments"),
            
            ("new departments", "New departments are introduced based on academic demand and approvals.", "Departments"),
            ("new department introduction", "New departments are introduced based on academic demand and approvals.", "Departments"),
            
            ("department office hours", "Department offices function during regular working hours.", "Departments"),
            ("when is department open", "Department offices function during regular working hours.", "Departments"),
            
            ("head of department", "Head of Department details can be obtained from the department office.", "Departments"),
            ("HOD details", "Head of Department details can be obtained from the department office.", "Departments"),
            
            ("department contact number", "Department contact numbers are listed on the official website.", "Departments"),
            ("department phone number", "Department contact numbers are listed on the official website.", "Departments"),
            
            # UPDATED COURSE DETAILS - Detailed prompts
            ("undergraduate courses", "The college offers a wide range of undergraduate courses.", "Courses"),
            ("UG programs", "The college offers a wide range of undergraduate courses.", "Courses"),
            
            ("postgraduate courses", "Postgraduate courses are available in selected disciplines.", "Courses"),
            ("PG programs", "Postgraduate courses are available in selected disciplines.", "Courses"),
            
            ("engineering programs", "Engineering programs are offered in multiple specializations.", "Courses"),
            ("engineering specializations", "Engineering programs are offered in multiple specializations.", "Courses"),
            
            ("arts and science courses", "Arts and Science courses are not offered in this institution.", "Courses"),
            ("does college offer arts", "Arts and Science courses are not offered in this institution.", "Courses"),
            
            ("MBA course", "MBA course is available with industry-oriented curriculum.", "Courses"),
            ("MBA program", "MBA course is available with industry-oriented curriculum.", "Courses"),
            
            ("course duration range", "Course duration ranges from two to four years based on the program.", "Courses"),
            ("how long are courses", "Course duration ranges from two to four years based on the program.", "Courses"),
            
            ("syllabus follows", "The syllabus follows university guidelines and is periodically updated.", "Courses"),
            ("course syllabus", "The syllabus follows university guidelines and is periodically updated.", "Courses"),
            
            ("add on courses", "Add-on courses are offered to enhance industry skills.", "Courses"),
            ("additional courses", "Add-on courses are offered to enhance industry skills.", "Courses"),
            
            ("certificate courses", "Certificate courses are available for interested students.", "Courses"),
            ("certificate programs", "Certificate courses are available for interested students.", "Courses"),
            
            ("course eligibility details", "Course eligibility details vary and are published in the admission brochure.", "Courses"),
            ("eligibility for each course", "Course eligibility details vary and are published in the admission brochure.", "Courses"),
            
            # UPDATED HOSTEL DETAILS - Detailed prompts
            ("hostel for boys and girls", "Hostel facilities are available for both boys and girls.", "Hostel"),
            ("boys and girls hostel", "Hostel facilities are available for both boys and girls.", "Hostel"),
            
            ("boys hostel", "Separate hostels are provided for boys with secure accommodation.", "Hostel"),
            ("boys hostel facilities", "Separate hostels are provided for boys with secure accommodation.", "Hostel"),
            
            ("girls hostel", "Girls hostel has strict safety and security measures.", "Hostel"),
            ("girls hostel safety", "Girls hostel has strict safety and security measures.", "Hostel"),
            
            ("hostel room types", "Hostel rooms are available in single and shared occupancy.", "Hostel"),
            ("single room hostel", "Hostel rooms are available in single and shared occupancy.", "Hostel"),
            ("shared room hostel", "Hostel rooms are available in single and shared occupancy.", "Hostel"),
            
            ("hostel safety measures", "Hostel safety is ensured through wardens, CCTV, and access control.", "Hostel"),
            ("how safe is hostel", "Hostel safety is ensured through wardens, CCTV, and access control.", "Hostel"),
            ("hostel security", "Hostel safety is ensured through wardens, CCTV, and access control.", "Hostel")
        ]
        
        for q, a, cat in sample_faqs:
            cur.execute("SELECT id FROM faqs WHERE question = ?", (q,))
            if cur.fetchone() is None:
                cur.execute("INSERT INTO faqs (question, answer, category) VALUES (?, ?, ?)", (q, a, cat))
        
        conn.commit()
        conn.close()
        print(f"Database '{DATABASE}' initialized successfully.")
    except Exception as e:
        print(f"Error initializing database: {e}")


def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = sqlite3.connect(DATABASE, check_same_thread=False)
        db.row_factory = sqlite3.Row
        g._database = db
    return db


@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()


@app.route('/', methods=['GET', 'POST'])
def login():
    error = ""
    if request.method == 'POST':
        try:
            username = request.form['username'].strip()
            password = request.form['password'].strip()
            db = get_db()
            user = db.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
            if user and check_password_hash(user['password'], password):
                session['user'] = username
                return redirect(url_for('home'))
            else:
                error = "Invalid username or password."
        except sqlite3.OperationalError as e:
            error = "Database error. Please contact administrator."
            print(f"Database error: {e}")
        except Exception as e:
            error = "An error occurred. Please try again."
            print(f"Error: {e}")
    return render_template('login.html', error=error)


@app.route('/signup', methods=['GET', 'POST'])
def signup():
    error = ""
    success = ""
    if request.method == 'POST':
        try:
            username = request.form['username'].strip()
            password = request.form['password'].strip()
            
            # Validate inputs
            if not username or not password:
                error = "Both username and password are required."
            elif len(username) > 15 or len(password) > 15:
                error = "Username and password must be 15 characters or less."
            else:
                db = get_db()
                # Check if username already exists
                existing_user = db.execute('SELECT id FROM users WHERE username = ?', (username,)).fetchone()
                if existing_user:
                    error = "Username already exists. Please choose a different one."
                else:
                    # Create new user
                    hashed_password = generate_password_hash(password)
                    db.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, hashed_password))
                    db.commit()
                    success = "Account created successfully! You can now login."
        except sqlite3.IntegrityError:
            error = "Username already exists. Please choose a different one."
        except sqlite3.OperationalError as e:
            error = "Database error. Please contact administrator."
            print(f"Database error: {e}")
        except Exception as e:
            error = "An error occurred. Please try again."
            print(f"Error: {e}")
    return render_template('signup.html', error=error, success=success)


@app.route('/home')
def home():
    if not session.get('user'):
        return redirect(url_for('login'))
    return render_template('home.html', user=session['user'])


@app.route('/chatbot')
def chatbot():
    if not session.get('user'):
        return redirect(url_for('login'))
    return render_template('chatbot.html', user=session['user'])


def fetch_all_faq_questions():
    db = get_db()
    rows = db.execute("SELECT id, question FROM faqs").fetchall()
    return [r['question'] for r in rows]


@app.route('/get_answer', methods=['POST'])
def get_answer():
    data = request.get_json() or {}
    user_question = (data.get('question') or "").strip()
    if not user_question:
        return jsonify({'answer': "Please ask a question."})

    user_lower = user_question.lower()
    db = get_db()

    # 1) Direct LIKE on stored questions (case-insensitive)
    try:
        res = db.execute("SELECT answer FROM faqs WHERE LOWER(question) LIKE ?", ('%' + user_lower + '%',)).fetchone()
        if res:
            return jsonify({'answer': res['answer']})
    except Exception:
        # fallback safe path if something unexpected happens
        pass

    # 2) Keyword map (quick deterministic answers)
    # Category 1: ADMISSION - Detailed intents
    admission_keywords = [
        # New detailed intents
        'admission start', 'when admission begins', 'admission open',
        'admission process', 'how to apply', 'admission steps',
        'online admission', 'apply online', 'online application',
        'eligibility', 'admission criteria', 'required marks',
        'entrance exam', 'admission test',
        'management quota', 'direct admission',
        'counselling', 'admission counselling',
        'admission documents', 'certificates required',
        'lateral entry', 'diploma admission',
        'diploma students admission',
        'NRI quota', 'NRI admission',
        'admission last date', 'deadline',
        'spot admission', 'last minute admission',
        'admission fees', 'course fees', 'fee structure',
        'admission contact', 'help', 'enquiry',
        
        # Keep some old keywords if they are useful
        'admission', 'admission details', 'how to join this college', 
        'documents required', 'seat availability', 
        'join', 'apply', 'enroll'
    ]
    # Map specific intents to specific answers
    admission_intent_map = {
        'admission start': "Admissions are currently open. Students are advised to apply as early as possible for better course availability.",
        'when admission begins': "Admissions are currently open. Students are advised to apply as early as possible for better course availability.",
        'admission open': "Admissions are currently open. Students are advised to apply as early as possible for better course availability.",
        
        'admission process': "The admission process includes checking eligibility, submitting required documents, paying the admission fee, and confirming the seat through the college.",
        'how to apply': "The admission process includes checking eligibility, submitting required documents, paying the admission fee, and confirming the seat through the college.",
        'admission steps': "The admission process includes checking eligibility, submitting required documents, paying the admission fee, and confirming the seat through the college.",
        
        'online admission': "Yes, online admissions are available. Students can apply through the official website at www.karpagam.login .",
        'apply online': "Yes, online admissions are available. Students can apply through the official website at www.karpagam.login .",
        'online application': "Yes, online admissions are available. Students can apply through the official website at www.karpagam.login .",
        
        'eligibility': "Eligibility is checked based on the student’s 10th and 12th standard mark sheets.",
        'admission criteria': "Eligibility is checked based on the student’s 10th and 12th standard mark sheets.",
        'required marks': "Eligibility is checked based on the student’s 10th and 12th standard mark sheets.",
        
        'entrance exam': "No separate entrance exam is required. Admission is based on academic performance in 10th and 12th standard.",
        'admission test': "No separate entrance exam is required. Admission is based on academic performance in 10th and 12th standard.",
        
        'management quota': "For management quota and special admission details, students are requested to contact the college directly.",
        'direct admission': "For management quota and special admission details, students are requested to contact the college directly.",
        
        'counselling': "Counselling is conducted to verify documents, confirm eligibility, and guide students in course selection.",
        'admission counselling': "Counselling is conducted to verify documents, confirm eligibility, and guide students in course selection.",
        
        'admission documents': "Students must bring the following documents for admission: 10th Mark Sheet, 12th Mark Sheet, Community Certificate, Aadhaar Card, Two Passport Size Photographs.",
        'certificates required': "Students must bring the following documents for admission: 10th Mark Sheet, 12th Mark Sheet, Community Certificate, Aadhaar Card, Two Passport Size Photographs.",
        'documents required': "Students must bring the following documents for admission: 10th Mark Sheet, 12th Mark Sheet, Community Certificate, Aadhaar Card, Two Passport Size Photographs.",
        
        'lateral entry': "Lateral entry admission details can be obtained by contacting the college admission office.",
        'diploma admission': "Lateral entry admission details can be obtained by contacting the college admission office.",
        
        'diploma students admission': "Diploma students can enquire about eligible courses by contacting the college directly.",
        
        'NRI quota': "For NRI quota admission details, students should contact the college administration through the official website.",
        'NRI admission': "For NRI quota admission details, students should contact the college administration through the official website.",
        
        'admission last date': "The admission last date varies by course. Students are advised to check the official college website for updates.",
        'deadline': "The admission last date varies by course. Students are advised to check the official college website for updates.",
        
        'spot admission': "Spot admissions may be available based on seat availability. Interested students should contact the college directly.",
        'last minute admission': "Spot admissions may be available based on seat availability. Interested students should contact the college directly.",
        
        'admission fees': "Admission fees depend on the selected course. For example: BSc: ₹45,000, BCA: ₹45,000, BSc IT: ₹40,000. For complete and updated fee details, please contact the college through the official website.",
        'course fees': "Admission fees depend on the selected course. For example: BSc: ₹45,000, BCA: ₹45,000, BSc IT: ₹40,000. For complete and updated fee details, please contact the college through the official website.",
        'fee structure': "Admission fees depend on the selected course. For example: BSc: ₹45,000, BCA: ₹45,000, BSc IT: ₹40,000. For complete and updated fee details, please contact the college through the official website.",
        
        'admission contact': "If you have any admission or fee-related doubts, you can contact the college through the official website or admission office for accurate information.",
        'help': "If you have any admission or fee-related doubts, you can contact the college through the official website or admission office for accurate information.",
        'enquiry': "If you have any admission or fee-related doubts, you can contact the college through the official website or admission office for accurate information."
    }
    admission_answer = "Admissions are offered for undergraduate and postgraduate programs based on eligibility criteria set by the institution. Students can apply online or offline by submitting required academic documents and completing the admission process within the given timeline."
    
    # Category 2: COURSES & DEPARTMENTS - Detailed intents
    courses_keywords = [
        # Departments
        'departments', 'list of departments', 'arts departments',
        'department details', 'course department information',
        'department facilities', 'lab facilities', 'department infrastructure',
        'faculty availability', 'department faculty',
        'department timings', 'department timing', 'office hours', 'department working time',
        'hod details', 'head of department', 'department head',
        'new departments', 'newly introduced departments',
        'department interaction', 'department doubts', 'ask faculty', 'academic doubts',
        'department contact', 'department contact number', 'college phone number',
        'general department enquiry', 'department enquiry', 'department help',
        # Courses
        'ug courses', 'undergraduate courses', 'degree courses',
        'pg courses', 'postgraduate courses', 'master degree',
        'courses', 'courses offered', 'department list', 'program', 'programs', 'curriculum',
        # New Detailed Course Keywords
        'engineering courses', 'btech', 'be courses',
        'arts courses', 'science courses',
        'mba', 'management course', 'mba details',
        'course duration', 'how many years', 'course length',
        'syllabus', 'course syllabus', 'subjects',
        'add-on courses', 'add on courses', 'extra courses',
        'certificate courses', 'short term courses',
        'eligibility', 'course eligibility', 'required qualification'
    ]
    courses_intent_map = {
        'departments': "The college offers the following Arts and Science departments: Dean, Department of Biochemistry, Department of Biotechnology, Department of Microbiology, Department of Chemistry, Department of Physics, Department of Mathematics, Department of Computer Applications, Department of Computer Science, Department of Computer Technology, Department of Commerce, Department of Management, and Department of Languages.",
        'list of departments': "The college offers the following Arts and Science departments: Dean, Department of Biochemistry, Department of Biotechnology, Department of Microbiology, Department of Chemistry, Department of Physics, Department of Mathematics, Department of Computer Applications, Department of Computer Science, Department of Computer Technology, Department of Commerce, Department of Management, and Department of Languages.",
        'arts departments': "The college offers the following Arts and Science departments: Dean, Department of Biochemistry, Department of Biotechnology, Department of Microbiology, Department of Chemistry, Department of Physics, Department of Mathematics, Department of Computer Applications, Department of Computer Science, Department of Computer Technology, Department of Commerce, Department of Management, and Department of Languages.",
        
        'department details': "For detailed information about each department, students are advised to visit the official Karpagam college website.",
        'course department information': "For detailed information about each department, students are advised to visit the official Karpagam college website.",
        
        'department facilities': "All departments are equipped with neat, well-maintained, and properly structured facilities to support academic and practical learning.",
        'lab facilities': "All departments are equipped with neat, well-maintained, and properly structured facilities to support academic and practical learning.",
        'department infrastructure': "All departments are equipped with neat, well-maintained, and properly structured facilities to support academic and practical learning.",
        
        'faculty availability': "Faculty members are available in all departments during working hours, and students can approach them for academic clarifications.",
        'department faculty': "Faculty members are available in all departments during working hours, and students can approach them for academic clarifications.",
        
        'department timings': "All departments function from 9:00 AM to 5:00 PM on working days.",
        'department timing': "All departments function from 9:00 AM to 5:00 PM on working days.",
        'office hours': "All departments function from 9:00 AM to 5:00 PM on working days.",
        'department working time': "All departments function from 9:00 AM to 5:00 PM on working days.",
        
        'hod details': "Head of Department details can be found on the official website by visiting the Academic Zone and searching with the department name and “HOD”.",
        'head of department': "Head of Department details can be found on the official website by visiting the Academic Zone and searching with the department name and “HOD”.",
        'department head': "Head of Department details can be found on the official website by visiting the Academic Zone and searching with the department name and “HOD”.",
        
        'new departments': "Information about newly introduced departments, if any, will be updated on the official college website.",
        'newly introduced departments': "Information about newly introduced departments, if any, will be updated on the official college website.",
        
        'department interaction': "Students can directly approach the respective department faculty during working hours for academic-related doubts.",
        'department doubts': "Students can directly approach the respective department faculty during working hours for academic-related doubts.",
        'ask faculty': "Students can directly approach the respective department faculty during working hours for academic-related doubts.",
        'academic doubts': "Students can directly approach the respective department faculty during working hours for academic-related doubts.",
        
        'department contact': "For department-related enquiries, you may contact the college at +91-422-2980011 to 14.",
        'department contact number': "For department-related enquiries, you may contact the college at +91-422-2980011 to 14.",
        'college phone number': "For department-related enquiries, you may contact the college at +91-422-2980011 to 14.",
        
        'general department enquiry': "For any department-related queries, students are encouraged to visit the college campus or refer to the official website for accurate and updated information.",
        'department enquiry': "For any department-related queries, students are encouraged to visit the college campus or refer to the official website for accurate and updated information.",
        'department help': "For any department-related queries, students are encouraged to visit the college campus or refer to the official website for accurate and updated information.",

        'ug courses': "The college offers various undergraduate courses in Arts, Science, Commerce, Computer Applications, and Management streams.",
        'undergraduate courses': "The college offers various undergraduate courses in Arts, Science, Commerce, Computer Applications, and Management streams.",
        'degree courses': "The college offers various undergraduate courses in Arts, Science, Commerce, Computer Applications, and Management streams.",
        
        'pg courses': "Yes, postgraduate courses are available in selected departments. Details can be checked on the official college website.",
        'postgraduate courses': "Yes, postgraduate courses are available in selected departments. Details can be checked on the official college website.",
        'master degree': "Yes, postgraduate courses are available in selected departments. Details can be checked on the official college website.",
        
        'courses': "The college offers a wide range of UG and PG courses in Arts, Science, Commerce, Computer Applications, and Management streams.",
        'courses offered': "The college offers a wide range of UG and PG courses in Arts, Science, Commerce, Computer Applications, and Management streams.",
        
        # New Detailed Intents
        'engineering courses': "This chatbot currently provides information mainly for Arts, Science, and related programs. For engineering course details, please visit the official college website.",
        'arts courses': "Yes, the college offers a wide range of Arts and Science courses through various specialized departments.",
        'science courses': "Yes, the college offers a wide range of Arts and Science courses through various specialized departments.",
        'mba': "The MBA program focuses on management skills, leadership, and business knowledge. Detailed information is available on the official website.",
        'management course': "The MBA program focuses on management skills, leadership, and business knowledge. Detailed information is available on the official website.",
        'mba details': "The MBA program focuses on management skills, leadership, and business knowledge. Detailed information is available on the official website.",
        
        'course duration': "Most undergraduate courses are of three years duration, and postgraduate courses are usually two years.",
        'how many years': "Most undergraduate courses are of three years duration, and postgraduate courses are usually two years.",
        'course length': "Most undergraduate courses are of three years duration, and postgraduate courses are usually two years.",
        
        'syllabus': "The course syllabus is designed as per university guidelines and includes both theory and practical subjects.",
        'course syllabus': "The course syllabus is designed as per university guidelines and includes both theory and practical subjects.",
        'subjects': "The course syllabus is designed as per university guidelines and includes both theory and practical subjects.",
        
        'add-on courses': "Yes, add-on courses may be offered to enhance students’ skills along with the regular curriculum.",
        'extra courses': "Yes, add-on courses may be offered to enhance students’ skills along with the regular curriculum.",
        
        'certificate courses': "Certificate courses are available for students to gain additional knowledge and practical exposure.",
        'short term courses': "Certificate courses are available for students to gain additional knowledge and practical exposure.",
        
        'eligibility': "Eligibility for each course depends on the student’s qualifying examination. Exact criteria can be verified on the official website.",
        'course eligibility': "Eligibility for each course depends on the student’s qualifying examination. Exact criteria can be verified on the official website.",
        'required qualification': "Eligibility for each course depends on the student’s qualifying examination. Exact criteria can be verified on the official website.",
        'eligibility criteria': "Eligibility for each course depends on the student’s qualifying examination. Exact criteria can be verified on the official website."
    }
    courses_answer = "The college offers a wide range of undergraduate and postgraduate programs across various departments. Each course has a defined duration, syllabus, and eligibility criteria designed to support academic and career growth."
    
    # Category 3: FEES - Detailed intents
    fees_keywords = [
        'complete fee details', 'entire fee', 'full fees information',
        'per semester fee', 'semester fees', 'semester wise fees',
        'tuition fees', 'course fees',
        'hostel fees', 'hostel charges', 'hostel cost',
        'installment', 'pay fees in parts',
        'payment methods', 'payment options', 'how to pay fees', 'payment facilities',
        'online payment', 'pay fees online',
        'first year fees', 'total fees first year',
        'scholarships', 'scholarship', 'fee concession', 'financial support',
        'late fee', 'penalty',
        'refund policy', 'fee refund',
        'fee receipts', 'fee receipt', 'payment receipt',
        'transaction details', 'transaction list', 'payment history',
        'fee related doubts', 'fee doubts', 'fee enquiry', 'payment issue',
        'fees', 'fee structure', 'total fees', 'fee payment', 'fees enquiry', 'tuition', 'payment'
    ]
    fees_intent_map = {
        'complete fee details': "For complete and detailed fee information, students are requested to visit the college campus or contact the college through the official website.",
        'entire fee': "For complete and detailed fee information, students are requested to visit the college campus or contact the college through the official website.",
        'full fees information': "For complete and detailed fee information, students are requested to visit the college campus or contact the college through the official website.",
        
        'per semester fee': "The per semester fee for all departments is ₹39,000.",
        'semester fees': "The per semester fee for all departments is ₹39,000.",
        'semester wise fees': "The per semester fee for all departments is ₹39,000.",
        
        'tuition fees': "Tuition fees are collected on a semester basis and are currently ₹39,000 per semester for all departments.",
        'course fees': "Tuition fees are collected on a semester basis and are currently ₹39,000 per semester for all departments.",
        
        'hostel fees': "Hostel fee details can be checked directly at the Admission Block of the college.",
        'hostel charges': "Hostel fee details can be checked directly at the Admission Block of the college.",
        'hostel cost': "Hostel fee details can be checked directly at the Admission Block of the college.",
        
        'installment': "Fee installment details can be clarified by visiting the college or contacting the admission office directly.",
        'pay fees in parts': "Fee installment details can be clarified by visiting the college or contacting the admission office directly.",
        
        'payment methods': "Fee payment facilities are available through cash, debit card, credit card, and UPI transactions.",
        'payment options': "Fee payment facilities are available through cash, debit card, credit card, and UPI transactions.",
        'how to pay fees': "Fee payment facilities are available through cash, debit card, credit card, and UPI transactions.",
        'payment facilities': "Fee payment facilities are available through cash, debit card, credit card, and UPI transactions.",
        
        'online payment': "Students can make fee-related payments and check details through the official college website.",
        'pay fees online': "Students can make fee-related payments and check details through the official college website.",
        
        'first year fees': "First-year fees depend on the selected course and semester structure. Students are advised to visit the college or check the official website for exact details.",
        'total fees first year': "First-year fees depend on the selected course and semester structure. Students are advised to visit the college or check the official website for exact details.",
        
        'scholarships': "Scholarships are applicable for eligible students as per government and institutional norms.",
        'scholarship': "Scholarships are applicable for eligible students as per government and institutional norms.",
        'fee concession': "Scholarships are applicable for eligible students as per government and institutional norms.",
        'financial support': "Scholarships are applicable for eligible students as per government and institutional norms.",
        
        'late fee': "Late fee payment rules and penalties can be clarified by contacting the college office directly.",
        'penalty': "Late fee payment rules and penalties can be clarified by contacting the college office directly.",
        
        'refund policy': "Fee refund policies are handled as per college rules. Students should visit the college or refer to the official website for accurate information.",
        'fee refund': "Fee refund policies are handled as per college rules. Students should visit the college or refer to the official website for accurate information.",
        
        'fee receipts': "Fee receipts and transaction details can be checked by visiting the college office or through the official website.",
        'fee receipt': "Fee receipts and transaction details can be checked by visiting the college office or through the official website.",
        'payment receipt': "Fee receipts and transaction details can be checked by visiting the college office or through the official website.",
        
        'transaction details': "For transaction history and payment process details, students are advised to visit the college or check the official website.",
        'transaction list': "For transaction history and payment process details, students are advised to visit the college or check the official website.",
        'payment history': "For transaction history and payment process details, students are advised to visit the college or check the official website.",
        
        'fee related doubts': "For any further fee-related doubts, students can visit the college directly or contact the college through the official website.",
        'fee doubts': "For any further fee-related doubts, students can visit the college directly or contact the college through the official website.",
        'fee enquiry': "For any further fee-related doubts, students can visit the college directly or contact the college through the official website.",
        'payment issue': "For any further fee-related doubts, students can visit the college directly or contact the college through the official website.",

        'fees': "The fee structure varies depending on the selected course and program level. Students can pay fees semester-wise or yearly, and eligible students may apply for scholarships or fee concessions.",
        'fee structure': "The fee structure varies depending on the selected course and program level. Students can pay fees semester-wise or yearly, and eligible students may apply for scholarships or fee concessions."
    }
    fees_answer = "The fee structure varies depending on the selected course and program level. Students can pay fees semester-wise or yearly, and eligible students may apply for scholarships or fee concessions."
    
    # Category 4: ACADEMICS
    academics_keywords = ['academics', 'academic system', 'semester pattern', 'attendance', 'internal marks',
                         'class timings', 'timetable', 'teaching method', 'academic calendar', 'academic rules',
                         'schedule', 'classes', 'lecture']
    academics_answer = "The academic system follows a semester-based structure with continuous assessment through internal exams and assignments. Experienced faculty members use effective teaching methods to ensure quality education and academic consistency."
    
    # Category 5: EXAMINATIONS
    examinations_keywords = ['examinations', 'exam details', 'exam pattern', 'exam schedule', 'hall ticket',
                            'arrear exam', 'supplementary exam', 'exam rules', 'exam fees', 'exam help',
                            'exams', 'examination', 'test', 'tests',
                            'semester exams', 'exam timetable', 'discipline',
                            'internal marks', 'assessment process', 'exam regulations']
    examinations_intent_map = {
        'semester exams': "Semester examinations are conducted as per the academic calendar announced by the college.",
        'exam timetable': "Exam timetables are displayed on the college notice board and shared through official communication channels.",
        'exam schedule': "Exam timetables are displayed on the college notice board and shared through official communication channels.",
        'exam rules': "All examination rules and regulations are strictly followed by students.",
        'exam regulations': "All examination rules and regulations are strictly followed by students.",
        'discipline': "Strict discipline is maintained during examinations to ensure fairness and transparency.",
        'exam discipline': "Strict discipline is maintained during examinations to ensure fairness and transparency.",
        'exam conduct': "Strict discipline is maintained during examinations to ensure fairness and transparency.",
        'internal assessment': "Internal assessment marks are calculated based on tests, assignments, and attendance as per college rules.",
        'internal marks': "Internal assessment marks are calculated based on tests, assignments, and attendance as per college rules.",
        'assessment process': "Internal assessment marks are calculated based on tests, assignments, and attendance as per college rules."
    }
    examinations_answer = "Examinations are conducted according to the academic calendar issued by the institution. Students must obtain their hall tickets before exams and strictly follow examination rules and guidelines."
    
    # Category 6: EXAM RESULTS
    results_keywords = [
        'exam results', 'result announcement',
        'online results', 'check results',
        'result notice board', 'result receipt', 'result display',
        'revaluation', 'rechecking',
        'arrear exam', 'backlog exam',
        'marksheet', 'exam certificate',
        'consolidated marksheet',
        'exam notification', 'exam updates',
        'exam section contact', 'exam office contact', 'exam section',
        'exam enquiries', 'exam doubts', 'exam help',
        'pass percentage', 'result complaint', 'marks issue', 'internal marks'
    ]
    results_intent_map = {
        'result publication': "Examination results are announced after evaluation through official college communication.",
        'exam results': "Examination results are announced after evaluation through official college communication.",
        'result announcement': "Examination results are announced after evaluation through official college communication.",
        'online results': "Yes, results can be checked online through the official college email ID or website.",
        'check results': "Yes, results can be checked online through the official college email ID or website.",
        'result display': "Results are displayed through official receipts, the college notice board, and online platforms.",
        'result notice board': "Results are displayed through official receipts, the college notice board, and online platforms.",
        'result receipt': "Results are displayed through official receipts, the college notice board, and online platforms.",
        'revaluation': "Revaluation procedures are available as per college rules and timelines.",
        'rechecking': "Revaluation procedures are available as per college rules and timelines.",
        'arrear exams': "Arrear and supplementary exam details are announced by the examination section.",
        'arrear exam': "Arrear and supplementary exam details are announced by the examination section.",
        'backlog exam': "Arrear and supplementary exam details are announced by the examination section.",
        'marksheet': "Mark sheets are issued after result publication through the examination office.",
        'exam certificate': "Mark sheets are issued after result publication through the examination office.",
        'exam enquiries': "Students can contact the examination section for any exam-related queries.",
        'exam doubts': "Students can contact the examination section for any exam-related queries.",
        'exam help': "Students can contact the examination section for any exam-related queries.",
        'consolidated marksheet': "Consolidated mark sheets are provided after the successful completion of the course.",
        'exam notifications': "All exam-related notifications are shared through official college communication channels.",
        'exam notification': "All exam-related notifications are shared through official college communication channels.",
        'exam updates': "All exam-related notifications are shared through official college communication channels.",
        'exam section contact': "For examination-related assistance, students should contact the examination section through official college channels.",
        'exam office contact': "For examination-related assistance, students should contact the examination section through official college channels.",
        'exam section': "For examination-related assistance, students should contact the examination section through official college channels."
    }
    results_answer = "Examination results are published online after the evaluation process is completed. Students can apply for revaluation or supplementary exams, and official mark sheets are issued by the examination office."
    
    # Category 7: PLACEMENTS
    placements_keywords = [
        'placements', 'placement details', 'placement support', 
        'placement cell', 'placement department', 'career cell',
        'placement process', 'company selection process', 'placement tests',
        'recruiting companies', 'top companies', 'hiring companies',
        'highest package', 'maximum salary',
        'average salary', 'average package',
        'internship', 'internship opportunities', 'training programs',
        'placement training', 'aptitude training', 'interview training',
        'final year placement help',
        'off campus placement', 'off campus support',
        'placement notes', 'recruitment details', 'placement information',
        'job', 'jobs', 'career',
        'placement rules', 'placement eligibility', 'cgpa requirement',
        'arrear placement', 'placement registration', 'mock interview',
        'mock test', 'placement drive', 'on-campus placement', 'placement statistics',
        'cgpa', 'gpa', 'interview', 'recruitment', 'salary package',
        'companies', 'recruiters'
    ]
    
    placements_intent_map = {
        'placement cell': "Yes, the Placement Cell is available and functions as a main department of the college.",
        'placement process': "For company recruitment, students undergo various tests, followed by separate training sessions to prepare them for placement rounds.",
        'recruiting companies': "Many top companies visit the college to hire students through campus placements.",
        'highest package': "The highest placement package offered to students ranges from 8 to 10 LPA, depending on the company and role.",
        'average salary': "The average salary package varies based on the company and student performance. Detailed information is available on the official website.",
        'internship': "Yes, internship opportunities are available to help students gain practical industry experience.",
        'internship opportunities': "Yes, internship opportunities are available to help students gain practical industry experience.",
        'training programs': "Yes, internship opportunities are available to help students gain practical industry experience.",
        'placement training': "Placement training sessions are conducted to prepare students for aptitude tests, technical rounds, and interviews.",
        'aptitude training': "Placement training sessions are conducted to prepare students for aptitude tests, technical rounds, and interviews.",
        'interview training': "Placement training sessions are conducted to prepare students for aptitude tests, technical rounds, and interviews.",
        'placement support': "The college provides 100% placement support to students. For detailed information about rounds and support, please visit the placement section of the official college website.",
        'final year placement help': "The college provides 100% placement support to students. For detailed information about rounds and support, please visit the placement section of the official college website.",
        'off campus placement': "Yes, off-campus placement support is also provided to eligible students.",
        'off campus support': "Yes, off-campus placement support is also provided to eligible students.",
        'placement materials': "Placement-related notes, recruitment details, and updates are available through the Placement Cell and the official college website.",
        'placement notes': "Placement-related notes, recruitment details, and updates are available through the Placement Cell and the official college website.",
        'recruitment details': "Placement-related notes, recruitment details, and updates are available through the Placement Cell and the official college website.",
        'placement information': "Placement-related notes, recruitment details, and updates are available through the Placement Cell and the official college website.",
        'placements': "The college has an active Placement Cell that supports students throughout their placement journey. Placement updates, materials, and recruitment details are available through the Placement Cell and official website."
    }
    placements_answer = "The college has an active Placement Cell that supports students throughout their placement journey. Top companies visit the campus, and students are provided with training and internship opportunities."
    
    # Category 8: HOSTEL
    hostel_keywords = [
        'hostel facility', 'hostel available', 'accommodation',
        'boys hostel', 'hostel for boys',
        'girls hostel', 'separate hostel for girls',
        'hostel rooms', 'room facilities', 'room sharing',
        'hostel food', 'hostel canteen', 'mess',
        'hostel rules', 'regulations',
        'hostel timing', 'in time', 'hostel rules timing',
        'hostel fees', 'hostel cost',
        'hostel wifi', 'internet facility',
        'hostel facilities', 'laundry', 'washing service'
    ]
    hostel_intent_map = {
        'hostel facility': "Yes, hostel facilities are available for both boys and girls with compact and essential amenities.",
        'boys hostel': "Separate hostel facilities are provided for boys with dedicated rooms, canteen facilities, and basic services.",
        'girls hostel': "Yes, girls have a separate hostel with individual facilities designed for safety and comfort.",
        'hostel rooms': "Boys and girls are provided with separate rooms, along with access to canteen and cloth washing services.",
        'hostel canteen': "Hostel residents have access to a dedicated canteen that provides regular meals.",
        'hostel rules': "Hostel rules are strictly followed to ensure discipline, safety, and a comfortable living environment for students.",
        'hostel timing': "Hostel timings and rules are strictly maintained. Students are expected to follow the prescribed schedule.",
        'hostel fees': "Hostel fee details can be checked directly at the Admission Block of the college.",
        'hostel wifi': "WiFi connectivity is available in each hostel room for student use.",
        'hostel facilities': "Hostel facilities include separate rooms, canteen access, cloth washing services, and internet connectivity."
    }
    hostel_answer = "Hostel facilities are available for both boys and girls with separate accommodation, canteen, and essential amenities."

    # Category 9: CAMPUS
    campus_keywords = ['campus', 'campus facilities', 'infrastructure', 'labs', 'library',
                                'sports facilities', 'student life', 'laboratory', 'laboratories',
                                'sports', 'college timings', 'student timing',
                                'college facilities', 'campus library', 
                                'sports achievements', 'sports competitions',
                                'gym', 'fitness facility',
                                'transport', 'college bus', 'bus facility',
                                'wifi', 'internet facility', 'campus wifi',
                                'canteen', 'food facility',
                                'medical facility', 'health care', 'first aid',
                                'campus timing', 'working hours',
                                'campus details', 'more information']
    
    campus_intent_map = {
        'campus facilities': "The college provides well-maintained and fully functional facilities to support academic, sports, and student life activities.",
        'college facilities': "The college provides well-maintained and fully functional facilities to support academic, sports, and student life activities.",
        'infrastructure': "The college provides well-maintained and fully functional facilities to support academic, sports, and student life activities.",
        'library': "Library facilities are available on campus to support students’ academic and learning needs.",
        'campus library': "Library facilities are available on campus to support students’ academic and learning needs.",
        'sports facilities': "The college has strong sports facilities and has secured first place in Coimbatore in various competitions, winning gold and silver medals.",
        'sports': "The college has strong sports facilities and has secured first place in Coimbatore in various competitions, winning gold and silver medals.",
        'sports achievements': "The college has strong sports facilities and has secured first place in Coimbatore in various competitions, winning gold and silver medals.",
        'gym': "Fitness and physical activity facilities are available as part of the campus amenities.",
        'fitness facility': "Fitness and physical activity facilities are available as part of the campus amenities.",
        'transport': "College bus facilities are available for students, including long-distance transportation.",
        'college bus': "College bus facilities are available for students, including long-distance transportation.",
        'bus facility': "College bus facilities are available for students, including long-distance transportation.",
        'campus wifi': "WiFi connectivity is available across the campus for students and staff.",
        'wifi': "WiFi connectivity is available across the campus for students and staff.",
        'internet facility': "WiFi connectivity is available across the campus for students and staff.",
        'canteen': "Canteen facilities are available on campus to serve students and staff.",
        'food facility': "Canteen facilities are available on campus to serve students and staff.",
        'medical facility': "Medical facilities are available on campus to handle health-related needs and emergencies.",
        'health care': "Medical facilities are available on campus to handle health-related needs and emergencies.",
        'campus timing': "The general timing for students is from 9:00 AM to 4:00 PM. Staff working hours may vary based on college requirements.",
        'college timings': "The general timing for students is from 9:00 AM to 4:00 PM. Staff working hours may vary based on college requirements.",
        'student timing': "The general timing for students is from 9:00 AM to 4:00 PM. Staff working hours may vary based on college requirements.",
        'additional campus information': "For further and updated campus details, students are advised to visit the official college website.",
        'campus details': "For further and updated campus details, students are advised to visit the official college website.",
        'more information': "For further and updated campus details, students are advised to visit the official college website."
    }
    campus_answer = "The campus is equipped with modern infrastructure including laboratories, library, hostels, and sports facilities. Faculty members are qualified and experienced, providing strong academic guidance and student support."

    # Category 10: FACULTY
    faculty_keywords = [
        'faculty details', 'teachers information', 'professors',
        'faculty behavior', 'teaching style', 'faculty support',
        'academic support', 'student guidance',
        'official faculty information', 'faculty confirmation',
        'faculty contact', 'teacher phone number', 'email',
        'ask faculty', 'faculty doubts', 'faculty interaction',
        'faculty availability', 'faculty timing',
        'department faculty list', 'teachers list',
        'faculty quality', 'teaching quality', 'faculty professionalism',
        'guest lectures', 'guest lecture', 'expert talk'
    ]
    faculty_intent_map = {
        'faculty information': "Faculty details for each department, including contact information, are available on the official college website.",
        'faculty details': "Faculty details for each department, including contact information, are available on the official college website.",
        'teachers information': "Faculty details for each department, including contact information, are available on the official college website.",
        'professors': "Faculty details for each department, including contact information, are available on the official college website.",
        'faculty teaching approach': "Faculty members guide students in a friendly and respectful manner and support them throughout their academic journey.",
        'teaching style': "Faculty members guide students in a friendly and respectful manner and support them throughout their academic journey.",
        'faculty support': "Faculty members provide academic guidance and help students understand subjects clearly.",
        'academic support': "Faculty members provide academic guidance and help students understand subjects clearly.",
        'official faculty enquiries': "For official faculty-related information, students are advised to refer to the college website.",
        'faculty contact details': "Faculty contact details can be found department-wise on the official college website.",
        'faculty contact': "Faculty contact details can be found department-wise on the official college website.",
        'faculty interaction': "Students can approach faculty members for academic doubts during working hours.",
        'ask faculty': "Students can approach faculty members for academic doubts during working hours.",
        'faculty availability': "Faculty members are available during college working hours as per the department schedule.",
        'department faculty list': "The complete department-wise faculty list is available on the official college website.",
        'faculty professionalism': "Faculty members maintain a professional and supportive environment for students.",
        'faculty quality': "Faculty members maintain a professional and supportive environment for students.",
        'guest lectures': "Guest lectures and expert sessions are conducted occasionally to enhance student learning."
    }
    faculty_answer = "Faculty members are qualified and experienced, providing strong academic guidance and student support. Details are available on the college website."

    # Category 11: EXTRA-CURRICULAR
    extra_curricular_keywords = [
        'extra curricular', 'activities', 'student activities',
        'culturals', 'cultural events',
        'competitions', 'contests',
        'events', 'student programs',
        'personality development', 'student growth', 'student development'
    ]
    extra_curricular_intent_map = {
        'extra curricular': "The college encourages students to participate in various extra-curricular activities for overall development.",
        'activities': "The college encourages students to participate in various extra-curricular activities for overall development.",
        'student activities': "The college encourages students to participate in various extra-curricular activities for overall development.",
        'cultural events': "Cultural events are organized regularly to showcase students’ talents and creativity.",
        'culturals': "Cultural events are organized regularly to showcase students’ talents and creativity.",
        'competitions': "Students can participate in various competitions conducted at inter-college and intra-college levels.",
        'contests': "Students can participate in various competitions conducted at inter-college and intra-college levels.",
        'student events': "Many interesting events and programs are conducted throughout the academic year.",
        'events': "Many interesting events and programs are conducted throughout the academic year.",
        'student programs': "Many interesting events and programs are conducted throughout the academic year.",
        'student development': "Extra-curricular activities help students improve confidence, teamwork, and leadership skills.",
        'personality development': "Extra-curricular activities help students improve confidence, teamwork, and leadership skills.",
        'student growth': "Extra-curricular activities help students improve confidence, teamwork, and leadership skills."
    }
    extra_curricular_answer = "The college encourages student participation in extra-curricular activities for overall development. Cultural events, competitions, and student programs are conducted regularly."

    # Category 10: FAQ - GENERAL COLLEGE
    general_college_keywords = ['college rules', 'college timings', 'holidays', 'uniform', 'id card',
                               'mobile phone rules', 'ragging rules', 'transport facility', 'canteen',
                               'general enquiry', 'rules', 'regulation', 'policy', 'policies', 'facility',
                               'facilities', 'timings', 'hours']
    general_college_answer = "The college follows well-defined rules regarding discipline, attendance, and campus conduct. Facilities such as transport, canteen, medical support, and grievance handling are available for students."
    
    # Category 11: CONTACT & ENQUIRY
    contact_keywords = ['contact', 'contact details', 'phone number', 'email', 'office address',
                       'office timing', 'enquiry number', 'help desk', 'visit college', 'location',
                       'address', 'phone', 'email address', 'reach', 'where', 'how to reach']
    contact_answer = "Students and parents can contact the college through phone, email, or by visiting the campus during office hours. All official contact details and location information are available through the enquiry desk and college website."
    
    # Check specific intent maps first (most specific)
    intent_maps = [
        ('admission', admission_intent_map),
        ('fees', fees_intent_map),
        ('results', results_intent_map),
        ('courses', courses_intent_map),
        ('placements', placements_intent_map),
        ('hostel', hostel_intent_map),
        ('campus', campus_intent_map),
        ('faculty', faculty_intent_map),
        ('examinations', examinations_intent_map),
        ('extra_curricular', extra_curricular_intent_map)
    ]
    
    for category, intent_map in intent_maps:
        for intent_key, intent_answer in intent_map.items():
            if intent_key in user_lower:
                return jsonify({'answer': intent_answer})
    
    # Check keywords in order of specificity (more specific first)
    keyword_categories = [
        (placements_keywords, placements_answer),
        (results_keywords, results_answer),
        (examinations_keywords, examinations_answer),
        (hostel_keywords, hostel_answer),
        (academics_keywords, academics_answer),
        (faculty_keywords, faculty_answer),
        (campus_keywords, campus_answer),
        (extra_curricular_keywords, extra_curricular_answer),
        (general_college_keywords, general_college_answer),
        (contact_keywords, contact_answer),
        (fees_keywords, fees_answer),
        (courses_keywords, courses_answer),
        (admission_keywords, admission_answer)
    ]
    
    for keywords, answer in keyword_categories:
        for keyword in keywords:
            if keyword in user_lower:
                return jsonify({'answer': answer})
    
    # Response Pools
    greeting_pool = [
        "Hello! How can I help you today?",
        "Hi there! Please let me know what information you are looking for.",
        "Welcome! You can ask me about admissions, courses, fees, hostel, or placements.",
        "I’m here to help. Please type your question clearly.",
        "Thank you for contacting us. Let me know how I can help you.",
        "You can ask about admissions, departments, exams, or campus facilities."
    ]

    closing_pool = [
        "Thank you for your message. How may I assist you further?",
        "Have a great day! Feel free to ask if you have any other questions."
    ]

    fallback_pool = [
        "Sorry, I didn’t understand that. Could you please rephrase your question?",
        "It looks like there was a small mistake. Please try asking again.",
        "I’m not able to find an answer for this query. Please ask something related to the college.",
        "Kindly provide more details so I can assist you better.",
        "Please check your question and try again.",
        "I can help you with college-related information only.",
        "I’m sorry, this question seems unclear. Please ask in a different way.",
        "I’m still learning. Please ask a simple and clear question.",
        "This query does not match any available information. Please try again.",
        "Please select a relevant topic related to the college.",
        "I’m unable to answer this right now. Kindly contact the college office for assistance."
    ]

    # Check for greetings
    greeting_keywords = ['hi', 'hello', 'hey', 'good morning', 'good evening', 'hi there', 'hello bot', 
                        'hey assistant', 'can you help', 'need help', 'help me', 'start', 'begin', 
                        'welcome', 'open chatbot', 'what can you do', 'who are you']
    
    for greeting in greeting_keywords:
        if greeting in user_lower:
            return jsonify({'answer': random.choice(greeting_pool)})

    # Check for closings
    closing_keywords = ['bye', 'goodbye', 'see you', 'thank you', 'thanks', 'exit', 'quit', 'end']
    for closing in closing_keywords:
        if closing in user_lower:
            return jsonify({'answer': random.choice(closing_pool)})

    # Check for specific "official" confirmation request
    if 'official' in user_lower and ('confirmation' in user_lower or 'website' in user_lower):
        return jsonify({'answer': "If you need official confirmation, please visit the college website."})

    # 3) Fuzzy match on existing FAQ questions using difflib
    questions = fetch_all_faq_questions()
    if questions:
        # get_close_matches returns close matches; pick first with threshold
        match = difflib.get_close_matches(user_question, questions, n=1, cutoff=0.5)
        if match:
            row = db.execute("SELECT answer FROM faqs WHERE question = ?", (match[0],)).fetchone()
            if row:
                return jsonify({'answer': row['answer']})

    # 4) Fallback: suggest similar FAQs or ask to contact administration
    suggestion_list = difflib.get_close_matches(user_question, questions, n=3, cutoff=0.3)
    if suggestion_list:
        suggestion_text = "I couldn't find an exact answer. Did you mean: " + "; ".join(suggestion_list) + "?"
        return jsonify({'answer': suggestion_text})

    return jsonify({'answer': random.choice(fallback_pool)})


@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))


# Initialize database on startup
init_database()

if __name__ == '__main__':
    import sys
    import logging
    
    # Create a custom stderr filter to remove ONLY the warning message
    class FilteredStderr:
        def __init__(self, original):
            self.original = original
            self.buffer = ''
            
        def write(self, text):
            # Buffer text to handle multi-line messages
            self.buffer += text
            
            # Check if we have a complete line
            while '\n' in self.buffer:
                line, self.buffer = self.buffer.split('\n', 1)
                line += '\n'
                
                # Only filter out the specific warning lines
                if 'WARNING: This is a development server' in line:
                    continue
                if 'Do not use it in a production deployment' in line:
                    continue
                if 'Use a production WSGI server instead' in line:
                    continue
                # Allow all other messages including IP addresses and server info
                self.original.write(line)
            
        def flush(self):
            # Write any remaining buffer
            if self.buffer:
                self.original.write(self.buffer)
                self.buffer = ''
            self.original.flush()
            
        def __getattr__(self, name):
            return getattr(self.original, name)
    
    # Replace stderr with filtered version
    original_stderr = sys.stderr
    sys.stderr = FilteredStderr(original_stderr)
    
    os.environ['FLASK_ENV'] = 'development'
    
    try:
        app.run(host="0.0.0.0", port=5000, debug=True)
    finally:
        # Restore original stderr
        sys.stderr = original_stderr
