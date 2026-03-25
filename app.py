from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
import sqlite3
import numpy as np
import pandas as pd
import pickle
import os

# ========================================
# FLASK APP INITIALIZATION
# ========================================
app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Needed for session handling


# ========================================
# DATABASE INITIALIZATION
# ========================================
def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    password TEXT NOT NULL
                )''')

    c.execute('''CREATE TABLE IF NOT EXISTS appointments (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL,
                    name TEXT,
                    email TEXT,
                    doctor TEXT,
                    date TEXT,
                    time TEXT,
                    reason TEXT
                )''')
    conn.commit()
    conn.close()

init_db()


# ========================================
# LOAD DATASETS & MODEL
# ========================================
try:
    sym_des = pd.read_csv("datasets/symtoms_df.csv")
    precautions = pd.read_csv("datasets/precautions_df.csv")
    workout = pd.read_csv("datasets/workout_df.csv")
    description = pd.read_csv("datasets/description.csv")
    medications = pd.read_csv('datasets/medications.csv')
    diets = pd.read_csv("datasets/diets.csv")
    svc = pickle.load(open('models/svc.pkl', 'rb'))
    print("✅ Model and datasets loaded successfully.")
except Exception as e:
    print("⚠️ Error loading datasets or model:", e)


# ========================================
# HELPER FUNCTIONS
# ========================================
def helper(dis):
    desc = " ".join(description[description['Disease'] == dis]['Description'].astype(str))
    pre = precautions[precautions['Disease'] == dis][['Precaution_1', 'Precaution_2', 'Precaution_3', 'Precaution_4']]
    pre = pre.values.flatten().tolist() if not pre.empty else []
    med = medications[medications['Disease'] == dis]['Medication'].tolist()
    die = diets[diets['Disease'] == dis]['Diet'].tolist()
    wrkout = workout[workout['disease'] == dis]['workout'].tolist()
    return desc, pre, med, die, wrkout


# ========================================
# SYMPTOMS & DISEASE DATA
# ========================================
symptoms_list = [
    'itching', 'skin_rash', 'nodal_skin_eruptions', 'continuous_sneezing', 'shivering', 'chills', 'joint_pain',
    'stomach_pain', 'acidity', 'ulcers_on_tongue', 'muscle_wasting', 'vomiting', 'burning_micturition',
    'spotting_ urination', 'fatigue', 'weight_gain', 'anxiety', 'cold_hands_and_feets', 'mood_swings',
    'weight_loss', 'restlessness', 'lethargy', 'patches_in_throat', 'irregular_sugar_level', 'cough', 'high_fever',
    'sunken_eyes', 'breathlessness', 'sweating', 'dehydration', 'indigestion', 'headache', 'yellowish_skin',
    'dark_urine', 'nausea', 'loss_of_appetite', 'pain_behind_the_eyes', 'back_pain', 'constipation',
    'abdominal_pain', 'diarrhoea'
]

# Create a dictionary with proper index positions
symptoms_dict = {symptom: idx for idx, symptom in enumerate(symptoms_list)}

# Example mapping (should match your model training order)
diseases_list = {
    0: 'Fungal infection', 1: 'Allergy', 2: 'GERD', 3: 'Chronic cholestasis', 4: 'Drug Reaction',
    5: 'Peptic ulcer disease', 6: 'AIDS', 7: 'Diabetes', 8: 'Gastroenteritis', 9: 'Bronchial Asthma',
    10: 'Hypertension', 11: 'Migraine', 12: 'Cervical spondylosis', 13: 'Paralysis (brain hemorrhage)',
    14: 'Jaundice', 15: 'Malaria', 16: 'Chicken pox', 17: 'Dengue', 18: 'Typhoid', 19: 'Hepatitis A'
}

typo_corrections = {"itiching": "itching", "headeche": "headache"}


# ========================================
# DISEASE PREDICTION FUNCTION
# ========================================
def get_predicted_value(patient_symptoms):
    """Predict disease based on input symptoms."""
    input_vector = np.zeros(len(symptoms_dict), dtype=int)

    for item in patient_symptoms:
        corrected_item = typo_corrections.get(item.lower().strip(), item.lower().strip())
        if corrected_item in symptoms_dict:
            input_vector[symptoms_dict[corrected_item]] = 1

    # Ensure correct number of features
    expected_features = svc.n_features_in_
    if input_vector.shape[0] != expected_features:
        input_vector = np.pad(input_vector, (0, expected_features - input_vector.shape[0]), 'constant')

    input_vector = input_vector.reshape(1, -1)
    prediction = svc.predict(input_vector)[0]
    return diseases_list.get(prediction, "Unknown Disease")


# ========================================
# AUTH ROUTES
# ========================================
@app.route('/')
def index():
    if 'username' in session:
        return redirect(url_for('home'))
    return redirect(url_for('login'))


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


@app.route('/logout')
def logout():
    session.pop('username', None)
    flash("Logged out successfully.")
    return redirect(url_for('login'))


# ========================================
# HOME PAGE
# ========================================
@app.route('/home')
def home():
    if 'username' in session:
        return render_template('home.html', username=session['username'])
    return redirect(url_for('login'))


# ========================================
# DISEASE PREDICTION ROUTE
# ========================================
@app.route('/predict', methods=['GET', 'POST'])
def predict():
    if 'username' not in session:
        flash("Please login to use the predictor.")
        return redirect(url_for('login'))

    if request.method == 'POST':
        symptoms = request.form.get('symptoms')
        if not symptoms or symptoms.lower() == "symptoms":
            message = "Please either write symptoms or check spelling mistakes"
            return render_template('predict.html', message=message)

        user_symptoms = [s.strip() for s in symptoms.split(',')]
        predicted_disease = get_predicted_value(user_symptoms)
        dis_des, pre_list, med_list, diet_list, wrkout_list = helper(predicted_disease)

        return render_template('predict.html',
                               predicted_disease=predicted_disease,
                               dis_des=dis_des,
                               my_precautions=pre_list,
                               medications=med_list,
                               my_diet=diet_list,
                               workout=wrkout_list)
    return render_template('predict.html')


# ========================================
# CHATBOT
# ========================================
@app.route('/chatbot')
def chatbot():
    if 'username' in session:
        return render_template('chatbot.html', username=session['username'])
    return redirect(url_for('login'))


@app.route('/chat', methods=['POST'])
def chat():
    if 'username' not in session:
        return jsonify({'response': 'Please log in first to use the chatbot.'})

    data = request.get_json()
    user_message = data.get('message', '').strip().lower()

    responses = {
        "diet": "A balanced diet includes fruits, vegetables, proteins, and plenty of water! 🥗",
        "exercise": "Try 30 minutes of moderate exercise daily — walking, yoga, or light jogging works great! 🏃‍♀️",
        "fever": "For fever: rest, stay hydrated, and take paracetamol if needed. Visit a doctor if it persists beyond 2 days. 🌡️",
        "headache": "Drink water, rest in a quiet place, and avoid screens. 💆‍♀️",
        "cold": "Stay warm, drink ginger tea, and inhale steam. 🤧"
    }

    bot_response = None
    for key, value in responses.items():
        if key in user_message:
            bot_response = value
            break

    if not bot_response:
        bot_response = "I'm MEDICO-AI 🤖 — I can help with diet, fitness, and symptoms like fever, cough, or headache."

    return jsonify({'response': bot_response})


# ========================================
# APPOINTMENT BOOKING
# ========================================
@app.route('/appointment', methods=['GET', 'POST'])
def appointment():
    if 'username' not in session:
        flash("You must be logged in to book an appointment.", "danger")
        return redirect(url_for('login'))

    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        doctor = request.form['doctor']
        date = request.form['date']
        time = request.form['time']
        reason = request.form['reason']
        username = session.get('username')

        conn = sqlite3.connect('database.db')
        c = conn.cursor()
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


# ========================================
# OTHER PAGES
# ========================================
@app.route('/contact')
def contact():
    if 'username' in session:
        return render_template('contact.html', username=session['username'])
    return redirect(url_for('login'))


@app.route('/whyus')
def whyus():
    if 'username' in session:
        return render_template('whyus.html', username=session['username'])
    return redirect(url_for('login'))


@app.route('/impact')
def impact():
    if 'username' in session:
        return render_template('impact.html', username=session['username'])
    return redirect(url_for('login'))


# ========================================
# RUN APP
# ========================================
if __name__ == '__main__':
    app.run(debug=True)
