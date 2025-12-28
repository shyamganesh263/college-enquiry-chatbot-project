# College Enquiry Chatbot - Project Overview

## Project Structure

```
PROJECT/
├── app.py                 # Main Flask application
├── init_db.py            # Database initialization script
├── schema.sql            # Database schema
├── requirements.txt      # Python dependencies
├── templates/            # HTML templates (Flask standard location)
│   ├── login.html        # Login page
│   ├── home.html         # Home/dashboard page
│   └── chatbot.html      # Chatbot interface
├── static/               # Static assets
│   ├── style.css         # Main stylesheet
│   ├── script.js         # Client-side JavaScript
│   ├── background.png    # Background images
│   ├── chatbackground.png
│   ├── collegeimg.jpg
│   ├── karpagam logo.png
│   ├── karpagam logo1.png
│   ├── karpagam.png
│   ├── Sample.png
│   └── whitebgimage.jpg
└── venv/                 # Python virtual environment
```

## Application Overview

### Purpose
A Flask-based web application for **Karpagam Academy of Higher Education** that provides:
- Student login/authentication system
- Interactive chatbot for college enquiries
- Information portal for courses, fees, admissions, and campus facilities

### Key Features

1. **Authentication System**
   - Secure login with password hashing (Werkzeug)
   - Session management
   - Default admin credentials: `admin/admin` (change in production!)

2. **Home Dashboard** (`/home`)
   - Welcome page with college information
   - Quick access to chatbot
   - Feature cards (Courses, Campus Life, Scholarships)
   - Popular queries sidebar
   - Announcements section

3. **Chatbot Interface** (`/chatbot`)
   - Interactive Q&A system
   - Pre-populated FAQ database
   - Fuzzy matching for similar questions
   - Keyword-based quick answers
   - Popular question shortcuts

4. **FAQ System**
   - Database-driven question/answer pairs
   - Categories: Courses, Fees, Admissions, Facilities, etc.
   - Intelligent matching using:
     - Direct LIKE queries
     - Keyword mapping
     - Fuzzy string matching (difflib)

## Technology Stack

- **Backend**: Flask 3.1.2 (Python web framework)
- **Database**: SQLite3 (college.db)
- **Security**: Werkzeug password hashing
- **Frontend**: HTML5, CSS3, JavaScript
- **Templating**: Jinja2

## Database Schema

### Tables

1. **users**
   - `id` (INTEGER PRIMARY KEY)
   - `username` (TEXT UNIQUE)
   - `password` (TEXT - hashed)

2. **faqs**
   - `id` (INTEGER PRIMARY KEY)
   - `question` (TEXT)
   - `answer` (TEXT)
   - `category` (TEXT)

## Routes

| Route | Method | Description |
|-------|--------|-------------|
| `/` | GET, POST | Login page |
| `/home` | GET | Home dashboard (requires auth) |
| `/chatbot` | GET | Chatbot interface (requires auth) |
| `/get_answer` | POST | API endpoint for chatbot responses |
| `/logout` | GET | Logout and clear session |

## Setup Instructions

### 1. Install Dependencies
```bash
# Activate virtual environment
.\venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Install requirements (already done)
pip install -r requirements.txt
```

### 2. Initialize Database
```bash
python init_db.py
```
This creates:
- `college.db` database
- Admin user (username: `admin`, password: `admin`)
- Sample FAQ entries

### 3. Run Application
```bash
python app.py
```
Server runs on: `http://127.0.0.1:5000`

## Default Credentials

- **Username**: `admin`
- **Password**: `admin`

⚠️ **IMPORTANT**: Change these credentials in production!

## How It Works

### Login Flow
1. User visits `/` (login page)
2. Enters username/password
3. System checks against `users` table
4. On success: creates session, redirects to `/home`
5. On failure: shows error message

### Chatbot Flow
1. User asks a question via chatbot interface
2. System checks in this order:
   - **Direct match**: Exact or LIKE match in FAQ database
   - **Keyword match**: Quick answers for common keywords (fees, courses, etc.)
   - **Fuzzy match**: Similarity matching using difflib
   - **Fallback**: Suggests similar questions or contact info

### Answer Priority
1. Database FAQ (exact/LIKE match)
2. Keyword map (instant answers)
3. Fuzzy matching (similarity > 50%)
4. Suggestions (similarity > 30%)
5. Default contact message

## Sample FAQ Categories

- **Courses**: Available programs and departments
- **Fees**: Fee structure by course
- **Admissions**: Application process
- **Facilities**: Hostel, transport, campus
- **Exams**: Timetables and schedules
- **Contact**: College contact information

## Security Notes

1. **Password Storage**: Uses Werkzeug's password hashing
2. **Session Management**: Flask sessions with secret key
3. **SQL Injection**: Uses parameterized queries
4. **Production**: 
   - Change `app.secret_key` to environment variable
   - Use production WSGI server (Gunicorn, uWSGI)
   - Enable HTTPS
   - Change default admin password

## File Descriptions

- **app.py**: Main application logic, routes, and chatbot logic
- **init_db.py**: Database initialization with sample data
- **schema.sql**: SQL schema for database tables
- **login.html**: Login page with college branding
- **home.html**: Main dashboard with navigation and features
- **chatbot.html**: Interactive chatbot interface
- **style.css**: Global styles and theming
- **script.js**: Client-side chat interactions (note: chatbot.html has inline JS)

## Recent Fixes

✅ **Fixed Template Location Issue**
- Moved templates from `static/templates/` to `templates/` (Flask standard)
- Moved images from `static/templates/` to `static/`
- Templates already use `url_for('static', filename='...')` for images

## Next Steps / Improvements

1. **Security**
   - Move secret key to environment variable
   - Implement password strength requirements
   - Add rate limiting for login attempts

2. **Features**
   - User registration system
   - Admin panel for FAQ management
   - Chat history per user
   - Email notifications

3. **UI/UX**
   - Responsive design improvements
   - Dark mode support
   - Accessibility enhancements

4. **Database**
   - Migrate to PostgreSQL for production
   - Add indexes for performance
   - Implement database migrations

## Troubleshooting

### Template Not Found Error
- ✅ **FIXED**: Templates are now in correct `templates/` directory

### Database Errors
- Run `python init_db.py` to recreate database
- Check file permissions for `college.db`

### Static Files Not Loading
- Ensure images are in `static/` directory
- Check Flask's static folder configuration (default is `static/`)

## Contact & Support

For issues or questions about this project, refer to the code comments or Flask documentation.

---

**Project Status**: ✅ Operational - Template error fixed, ready for development/testing

