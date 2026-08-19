chatbot_users_count = 0
from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)


app.secret_key = os.getenv("FLASK_SECRET_KEY")
DB_NAME = 'career_counselor.db'

# =====================
# Initialize Database
# =====================
def init_db():
    if not os.path.exists(DB_NAME):
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        # Users Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                fullname TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                username TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL,
                role TEXT NOT NULL DEFAULT 'student',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        # Contact Messages
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS contact_messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fullname TEXT NOT NULL,
            email TEXT NOT NULL,
            subject TEXT NOT NULL,
            message TEXT NOT NULL,
            submitted_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    ''')
        # Aptitude Test Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            username TEXT,
            score TEXT,
            taken_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
    )
    ''')
        conn.commit()
        conn.close()
        print("✅ Database initialized.")

# =====================
# Routes
# =====================

@app.route('/')
def start_page():
    return render_template('start.html')

@app.route('/home')
def home():
    return render_template('home.html')

# Login Route
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        role = request.form['role']
        email = request.form['email']
        password = request.form['password']

        with sqlite3.connect(DB_NAME) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM users WHERE email=? AND password=?', (email, password))
            user = cursor.fetchone()

        if user:
            session['user_id'] = user[0]
            session['username'] = user[4]
            session['role'] = user[1]

            # ✅ Restrict admin login
            if role == 'admin':
                if user[1] == 'admin' and user[4] == 'sakshi':  # only sakshi is admin
                    return redirect(url_for('admin_dashboard'))
                else:
                    flash('You are not authorized as Admin.', 'danger')
                    return redirect(url_for('login'))

            # ✅ Normal user login
            elif role == 'student' and user[1] == 'student':
                return redirect(url_for('dashboard'))

        flash('Invalid email, password, or role. Please check your credentials.', 'danger')
        return redirect(url_for('login'))

    return render_template('login.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        fullname = request.form['fullname']
        email = request.form['email']
        username = request.form['username']
        password = request.form['password']
        role = request.form.get('role', 'student')

        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        try:
            cursor.execute('''
                INSERT INTO users (fullname, email, username, password, role)
                VALUES (?, ?, ?, ?, ?)
            ''', (fullname, email, username, password, role))
            conn.commit()
            flash('✅ Registered successfully! Please log in.', 'success')
            return redirect(url_for('login'))   # ✅ success → go to login
        except sqlite3.IntegrityError:
            flash('❌ Username or Email already exists.', 'danger')
            return render_template('register.html')  # ✅ error → stay on register
        finally:
            conn.close()
    return render_template('register.html')


@app.route('/admin_dashboard')
def admin_dashboard():
    if 'user_id' not in session or session.get('role') != 'admin':
        flash('Unauthorized access.', 'danger')
        return redirect(url_for('login'))

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # All tables
    users = cursor.execute("SELECT * FROM users").fetchall()
    test_results = cursor.execute("""
        SELECT tests.id AS test_id, users.username, tests.score, tests.taken_at
        FROM tests
        JOIN users ON tests.user_id = users.id
    """).fetchall()
    chat_logs = cursor.execute("""
        SELECT chat_logs.id, users.username, chat_logs.message, chat_logs.response, chat_logs.timestamp
        FROM chat_logs
        JOIN users ON chat_logs.user_id = users.id
        ORDER BY chat_logs.timestamp DESC
        LIMIT 50
    """).fetchall()
    contacts = cursor.execute("SELECT * FROM contact_messages").fetchall()

    # 🔢 Counts
    total_users = cursor.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    total_tests = cursor.execute("SELECT COUNT(*) FROM tests").fetchone()[0]
    # Count distinct chatbot users
    global chatbot_users_count
    total_chats = chatbot_users_count
    total_contacts = cursor.execute("SELECT COUNT(*) FROM contact_messages").fetchone()[0]

    # 📌 Latest user
    latest_user = cursor.execute("SELECT fullname FROM users ORDER BY created_at DESC LIMIT 1").fetchone()
    conn.close()
    stats = {
        'total_users': total_users,
        'total_tests': total_tests,
        'total_chats': total_chats,
        'total_contacts': total_contacts,
        'latest_user': latest_user[0] if latest_user else "N/A"
    }
    return render_template(
        "admin_dashboard.html",
        users=users,
        test_results=test_results,
        chat_logs=chat_logs,
        contacts=contacts,
        stats=stats
    )

@app.route("/submit_test", methods=["POST"])
def submit_test():
    if "user_id" not in session:
        return jsonify({"status": "error", "message": "User not logged in"}), 401

    data = request.get_json()
    score = data.get("score")
    careers = data.get("careers", [])  # Expecting a list of career suggestions

    # Combine score + careers into one string
    score= f"Score: {score} | Careers: {', '.join(careers)}"

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO tests (user_id, username, score, taken_at) VALUES (?, ?, ?, ?)",
        (
            session["user_id"],
            session["username"],
            score,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        ),
    )
    conn.commit()
    conn.close()

    return jsonify({"status": "success", "message": "Test result saved"})

@app.route('/delete_user/<int:user_id>', methods=['POST'])
def delete_user(user_id):
    if 'username' not in session or session['role'] != 'admin':
        return redirect(url_for('login'))

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('DELETE FROM users WHERE id = ?', (user_id,))
    conn.commit()
    conn.close()
    
    flash('User deleted successfully!', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/delete_contact/<int:contact_id>', methods=['POST'])
def delete_contact(contact_id):
    # Access control
    if 'username' not in session or session['role'] != 'admin':
        return redirect(url_for('login'))

    # Delete the message
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('DELETE FROM contact_messages WHERE id = ?', (contact_id,))
    conn.commit()
    conn.close()

    flash('Contact message deleted!', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/delete_test', methods=['POST'])
def delete_test():
    if 'username' not in session or session['role'] != 'admin':
        return redirect(url_for('login'))

    test_id = request.form['test_id']
    conn = sqlite3.connect('career_counselor.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM tests WHERE id = ?', (test_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('admin_dashboard'))

@app.route('/about')
def about():
        return render_template('about.html')

@app.route('/dashboard')
def dashboard():
    if 'user_id' in session:
        return render_template('dashboard.html', username=session['username'])
    else:
        flash('Please login.', 'warning')
        return redirect(url_for('login'))

@app.route('/forgot')
def forgot():
    return render_template('forgot.html')

@app.route('/reset_password', methods=['POST'])
def reset_password():
    data = request.get_json()
    email = data.get('email')
    new_password = data.get('new_password')

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE email = ?', (email,))
    user = cursor.fetchone()

    if user:
        cursor.execute('UPDATE users SET password = ? WHERE email = ?', (new_password, email))
        conn.commit()
        conn.close()
        return jsonify({'status': 'success', 'message': 'Password reset successful!'})
    else:
        conn.close()
        return jsonify({'status': 'error', 'message': 'Email not found'})

@app.route('/career_roadmap')
def career_roadmap():
    if 'user_id' in session:
        return render_template('career_roadmap.html', username=session['username'])
    return redirect(url_for('login'))

@app.route('/career_path')
def career_path():
    return render_template('career_path.html')

@app.route('/test')
def test():
    if 'user_id' in session:
        return render_template('test.html', username=session['username'])
    return redirect(url_for('login'))

@app.route('/chatbot')
def chatbot():
    global chatbot_users_count
    if 'user_id' in session:
        chatbot_users_count += 1
        return render_template('chatbot.html', username=session['username'])
    return redirect(url_for('login'))

@app.route("/video")
def videos():
    return render_template("video.html")

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        try:
            data = request.get_json()
            name = data.get('name')
            email = data.get('email')
            subject = data.get('subject')
            message = data.get('message')

            conn = sqlite3.connect(DB_NAME)
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO contact_messages (fullname, email, subject, message)
                VALUES (?, ?, ?, ?)
            ''', (name, email, subject, message))
            conn.commit()
            conn.close()

            return jsonify({'status': 'success', 'message': 'Message submitted successfully'})
        except Exception as e:
            print(f"[ERROR] Contact form submission failed: {e}")
            return jsonify({'status': 'error', 'message': 'Submission failed'}), 500
    else:
        return render_template('contact.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully.', 'info')
    return redirect(url_for('start_page'))

# =====================
# Run the App
# =====================
if __name__ == '__main__':
    init_db()   # ✅ Ensure DB schema exists before app starts
    app.run(debug=True)


