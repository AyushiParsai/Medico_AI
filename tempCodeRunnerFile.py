from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
import sqlite3

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Required for session management


# ----------------------------
# DATABASE INITIALIZATION
# ----------------------------
def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    password TEXT NOT NULL
                )''')
    conn.commit()
    conn.close()

init_db()


# ----------------------------
# ROUTES
# ----------------------------

@app.route('/')
def index():
    if 'username' in session:
        return redirect(url_for('home'))
    return redirect(url_for('login'))


# ---------- REGISTER ----------
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        try:
            c.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
            conn.commit()
            flash("Registration successful! Please login.")
            return redirect(url_for('login'))
        except:
            flash("Username already exists.")
        finally:
            conn.close()

    return render_template('register.html')


# ---------- LOGIN ----------
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password))
        user = c.fetchone()
        conn.close()

        if user:
            session['username'] = username
            flash("Login successful!")
            return redirect(url_for('home'))
        else:
            flash("Invalid username or password.")

    return render_template('login.html')


# ---------- HOME ----------
@app.route('/home')
def home():
    if 'username' in session:
        return render_template('home.html', username=session['username'])
    else:
        return redirect(url_for('login'))


# ---------- LOGOUT ----------
@app.route('/logout')
def logout():
    session.pop('username', None)
    flash("Logged out successfully.")
    return redirect(url_for('login'))


# ---------- CHATBOT ----------
@app.route('/chatbot')
def chatbot():
    if 'username' in session:
        return render_template('chatbot.html', username=session['username'])
    return redirect(url_for('login'))


# ---------- CHAT API (FIXED ROUTE) ----------
@app.route('/chat', methods=['POST'])
def chat():
    if 'username' not in session:
        return jsonify({'response': 'Please log in first to use the chatbot.'})

    data = request.get_json()
    user_message = data.get('message', '').strip().lower()

    # Simple AI logic (you can upgrade later)
    if not user_message:
        bot_response = "Please type something so I can assist you. 💬"

    elif "diet" in user_message:
        bot_response = "A balanced diet includes fruits, vegetables, proteins, and plenty of water! 🥗"

    elif "exercise" in user_message or "workout" in user_message:
        bot_response = "Try 30 minutes of moderate exercise daily — walking, yoga, or light jogging works great! 🏃‍♀️"

    elif "fever" in user_message:
        bot_response = "For fever: rest, stay hydrated, and take paracetamol if needed. Visit a doctor if it persists beyond 2 days. 🌡️"

    elif "headache" in user_message:
        bot_response = "Drink water, rest in a quiet place, and avoid screens. If frequent, check your eyesight or stress levels. 💆‍♀️"

    elif "cold" in user_message or "sneeze" in user_message:
        bot_response = "Stay warm, drink ginger tea, and inhale steam. Avoid cold drinks. 🤧"

    elif "cough" in user_message:
        bot_response = "Have honey with warm water or ginger tea. If cough lasts more than a week, consult a doctor. 🍯"

    elif "stomach" in user_message or "abdominal pain" in user_message:
        bot_response = "Eat light meals, stay hydrated, and avoid oily food. If pain is severe or has vomiting, see a doctor. 🤢"

    elif "vomit" in user_message or "nausea" in user_message:
        bot_response = "Take small sips of water, avoid solid food for a while. If persistent, consult a physician. 💧"

    elif "diabetes" in user_message or "sugar" in user_message:
        bot_response = "Maintain a low-sugar diet, exercise regularly, and monitor glucose levels. Consult your diabetologist. 🍎"

    elif "blood pressure" in user_message or "bp" in user_message:
        bot_response = "Reduce salt intake, manage stress, and check BP regularly. For high BP, consult your doctor. ❤️"

    elif "infection" in user_message:
        bot_response = "Maintain hygiene, drink clean water, and complete any prescribed antibiotic course properly. 💊"

    elif "injury" in user_message or "cut" in user_message or "wound" in user_message:
        bot_response = "Clean the wound with antiseptic, apply a bandage, and see a doctor if it's deep or bleeding heavily. 🩹"

    elif "malaria" in user_message:
        bot_response = "Use mosquito nets, apply repellent, and keep surroundings clean. If you have fever with chills, get a blood test done. 🦟"

    elif "covid" in user_message or "corona" in user_message:
        bot_response = "If you have fever, cough, or sore throat — isolate and get tested. Drink fluids and rest. 😷"

    elif "heart" in user_message:
        bot_response = "For a healthy heart: exercise daily, eat less fried food, and manage stress. ❤️"

    elif "stress" in user_message or "anxiety" in user_message:
        bot_response = "Try meditation, deep breathing, or a short walk. Talking to loved ones helps too. 🧘‍♀️"

    elif "sleep" in user_message or "insomnia" in user_message:
        bot_response = "Maintain a sleep schedule, avoid caffeine at night, and keep your phone away before bed. 😴"

    elif "skin" in user_message or "acne" in user_message or "rash" in user_message:
        bot_response = "Keep skin clean, avoid oily food, and drink water. Use mild cleansers or consult a dermatologist if it persists. 💆‍♂️"

    elif "pain" in user_message:
        bot_response = "Can you specify where you have pain? Common remedies: rest, hydration, and mild pain relief if necessary. 💊"

    else:
        bot_response = "I'm MEDICO-AI 🤖 — I can help with diet, fitness, and common symptoms like fever, cough, cold, or headache."


    return jsonify({'response': bot_response})


# ---------- BOOK APPOINTMENT ----------
@app.route('/appointment', methods=['GET', 'POST'])
def appointment():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        doctor = request.form['doctor']
        date = request.form['date']
        time = request.form['time']
        reason = request.form['reason']
        
        # 👇 Fetch logged-in username from session
        username = session.get('username')

        if not username:
            flash("You must be logged in to book an appointment.", "danger")
            return redirect(url_for('login'))

        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        # 👇 Add username to insert
        c.execute('INSERT INTO appointments (username, name, email, doctor, date, time, reason) VALUES (?, ?, ?, ?, ?, ?, ?)',
                  (username, name, email, doctor, date, time, reason))
        conn.commit()
        conn.close()

        flash('Appointment booked successfully!', 'success')
        return redirect(url_for('success'))
    
    return render_template('appointment.html')

@app.route('/success')
def success():
    return render_template('success.html')

# ---------- CONTACT & SUPPORT ----------
@app.route('/contact')
def contact():
    if 'username' in session:
        return render_template('contact.html', username=session['username'])
    return redirect(url_for('login'))


# ---------- WHY US ----------
@app.route('/whyus')
def whyus():
    if 'username' in session:
        return render_template('whyus.html', username=session['username'])
    return redirect(url_for('login'))


# ---------- IMPACT ----------
@app.route('/impact')
def impact():
    if 'username' in session:
        return render_template('impact.html', username=session['username'])
    return redirect(url_for('login'))




# ----------------------------
# MAIN APP RUNNER
# ----------------------------
if __name__ == '__main__':
    app.run(debug=True)
