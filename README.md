# 🎓 AI Career Counselor Chatbot

An AI-powered web application that helps students explore suitable career options based on their **interests, skills, aptitude, and educational background**.

The **AI Career Counselor Chatbot** provides personalized career guidance, aptitude assessment, career roadmaps, and course recommendations through an easy-to-use web interface.

---

## 📌 Project Overview

Choosing the right career can be challenging for students because there are many career paths, courses, and skill requirements available.

The **AI Career Counselor Chatbot** is designed to act as a digital career guidance assistant. Students can interact with the chatbot, take aptitude tests, explore career paths, and receive personalized recommendations.

The application provides different features for students and administrators.

---

## 🎯 Objectives

* Provide personalized career guidance to students.
* Help students identify suitable career options.
* Conduct aptitude-based career assessments.
* Provide career roadmaps.
* Recommend relevant courses and skills.
* Allow students to interact with an AI chatbot.
* Store user and assessment information securely.
* Provide administrators with useful system statistics.

---

## ✨ Key Features

### 🤖 AI Career Counselor Chatbot

The chatbot allows students to ask career-related questions and receive guidance.

Students can ask questions about:

* Career options
* Required skills
* Educational qualifications
* Career paths
* Courses
* Job opportunities
* Technical skills
* Higher education

The chatbot can provide personalized responses based on the student's interests and goals.

---

### 📝 Aptitude Test

The application provides aptitude assessments for students.

The system supports career guidance based on educational levels such as:

* 10th Pass
* 12th Pass

The test results are analyzed and suitable career fields are suggested.

Example career categories:

```text
Science
Commerce
Arts
Engineering
Medicine
Software Development
Management
Design
```

---

### 🧭 Career Roadmap

Students can explore career roadmaps that explain the steps required to reach a particular career.

Example:

```text
12th
 ↓
Bachelor's Degree
 ↓
Technical Skills
 ↓
Projects
 ↓
Internship
 ↓
Job
 ↓
Career Growth
```

---

### 📚 Course Recommendations

The system can recommend learning resources and courses based on the student's selected career path.

Recommendations may include:

* Programming
* Web Development
* Data Science
* Artificial Intelligence
* Database Management
* Cloud Computing
* Communication Skills

---

### 📊 Progress Visualization

The application uses charts to visualize assessment results and progress.

**Chart.js** is used to display graphical information.

---

### 👤 User Authentication

The application provides:

* User registration
* User login
* Logout
* Forgot password
* Password reset
* Session management

---

### 👨‍💼 Admin Dashboard

The Admin Dashboard provides an overview of application activity.

It can display statistics such as:

```text
Total Users
Test Participants
Chatbot Users
Contact Messages
```

The administrator can also manage users and contact messages.

---

### 📩 Contact System

Students can submit questions or feedback through the contact form.

Messages are stored in the database for administrator review.

---

## 🛠️ Technologies Used

### Frontend

* HTML5
* CSS3
* JavaScript
* Chart.js

### Backend

* Python
* Flask
* Flask-CORS

### Database

* SQLite

### AI Integration

* OpenRouter / AI API integration
* Large Language Model based chatbot

### Development Tools

* Python
* VS Code
* Git
* GitHub

---

## 🏗️ System Architecture

```text
                ┌─────────────────────┐
                │       Student       │
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │   Web Interface     │
                │ HTML/CSS/JavaScript │
                └──────────┬──────────┘
                           │
                           ▼
                ┌─────────────────────┐
                │    Flask Backend    │
                │      Python         │
                └──────┬───────┬──────┘
                       │       │
             ┌─────────┘       └──────────┐
             ▼                            ▼
     ┌───────────────┐            ┌───────────────┐
     │ SQLite        │            │ AI Chatbot    │
     │ Database      │            │ API / LLM     │
     └───────────────┘            └───────────────┘
```

---

## 📂 Project Structure

A typical project structure is:

```text
AI-Career-Counselor/
│
├── app.py
├── init_db.py
├── career_counselor.db
├── requirements.txt
├── README.md
│
├── templates/
│   ├── start.html
│   ├── home.html
│   ├── login.html
│   ├── register.html
│   ├── forgot.html
│   ├── reset_password.html
│   ├── dashboard.html
│   ├── admin_dashboard.html
│   ├── test.html
│   ├── chatbot.html
│   ├── career_roadmap.html
│   ├── career_path.html
│   ├── about.html
│   └── contact.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   │
│   ├── js/
│   │   └── script.js
│   │
│   └── images/
│
└── ...
```

*Update the filenames if your actual project structure is different.*

---

## 🗄️ Database

The application uses **SQLite** as its database.

Important tables include:

```text
users
contact_messages
tests
chat_logs
test_results
chat_history
```

### Users

Stores registered user information.

### Tests

Stores aptitude test results.

### Chat Logs

Stores chatbot interaction information.

### Contact Messages

Stores messages submitted through the contact form.

---

## 🔄 Application Flow

```text
Student
   │
   ▼
Register / Login
   │
   ▼
Home Dashboard
   │
   ├───────────────┐
   │               │
   ▼               ▼
Aptitude Test   AI Chatbot
   │               │
   ▼               ▼
Test Results    Career Guidance
   │               │
   └───────┬───────┘
           ▼
    Career Recommendation
           │
           ▼
     Career Roadmap
           │
           ▼
    Course Suggestions
```

---

## 📝 Aptitude Test Flow

```text
Select Education Level
        ↓
Answer Questions
        ↓
Submit Test
        ↓
Calculate Result
        ↓
Analyze Interests / Aptitude
        ↓
Recommend Career
        ↓
Display Result
```

---

## 🤖 Chatbot Flow

```text
Student enters question
          ↓
      Flask Backend
          ↓
       AI API / LLM
          ↓
    Generate Response
          ↓
    Return to Student
          ↓
     Save Chat Log
```

---

## 🔐 Security

The application uses several security practices:

* Session-based authentication
* Role-based access control
* Password handling
* Input validation
* Database queries
* Protected admin routes
* User session management
* Flask-CORS configuration

Sensitive API keys should be stored using environment variables rather than directly inside source code.

Example:

```python
import os

API_KEY = os.getenv("API_KEY")
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/AI-Career-Counselor.git
```

Move into the project directory:

```bash
cd AI-Career-Counselor
```

---

### 2. Create a Virtual Environment

Windows:

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

If `requirements.txt` is not available, commonly required packages include:

```bash
pip install flask flask-cors
```

---

### 4. Initialize the Database

Run:

```bash
python init_db.py
```

This creates the SQLite database and required tables.

---

### 5. Configure AI API

Create an environment variable for your AI API key.

Example:

```text
API_KEY=your_api_key_here
```

**Do not commit your API key to GitHub.**

Add environment files to `.gitignore`:

```gitignore
.env
venv/
__pycache__/
*.pyc
```

---

### 6. Run the Application

Start the Flask server:

```bash
python app.py
```

The application will normally be available at:

```text
http://127.0.0.1:5000/
```

Open the address in your browser.

---

## 🧪 Testing

The following areas can be tested:

### Authentication

* User registration
* User login
* Invalid login
* Logout
* Forgot password
* Password reset

### Aptitude Test

* Selecting education level
* Answer submission
* Result calculation
* Career recommendation
* Result storage

### Chatbot

* Sending questions
* Receiving AI responses
* Chat history
* Error handling

### Admin

* Admin login
* Dashboard statistics
* User management
* Contact message management

---

## 📊 Admin Dashboard Statistics

The dashboard can display:

```text
┌─────────────────────────────┐
│ Total Users                 │
├─────────────────────────────┤
│ Test Participants           │
├─────────────────────────────┤
│ Chatbot Users               │
├─────────────────────────────┤
│ Contact Messages            │
└─────────────────────────────┘
```

These statistics provide an overview of how students are using the application.

---

## 🌟 Future Enhancements

Possible future improvements include:

* Advanced AI career recommendations
* Resume Builder
* PDF Career Recommendation Report
* Personalized learning plans
* Progress Tracker
* Job recommendation system
* College recommendation system
* Real-time career market information
* Voice-based chatbot
* Multilingual chatbot
* Student profile dashboard
* Skill-gap analysis
* Course API integration
* Job portal API integration
* Email notifications
* Mobile application

---

## 🎓 Academic Project

**Project Name:** AI Career Counselor Chatbot

**Project Type:** Web-Based AI Application

**Domain:** Artificial Intelligence / Career Guidance

**Frontend:** HTML, CSS, JavaScript

**Backend:** Python Flask

**Database:** SQLite

**AI:** Large Language Model / AI API

**Visualization:** Chart.js

---

## 👩‍💻 Author

**Sakshi Ghorpade**

Bachelor of Science in Computer Science

---

## 📄 License

This project was developed for academic and educational purposes.
