# 🏥 Medico_AI – Smart Community health Monitoring for Water-Borne Diseases for Rural Areas

 An AI-powered healthcare web application that provides disease prediction, medical guidance, and appointment management using Machine Learning and Flask.

## 📌 Introduction

The rapid advancement of Artificial Intelligence (AI) in healthcare has significantly improved the way medical assistance is delivered. However, access to immediate and reliable preliminary healthcare guidance remains a challenge for many individuals.

**Medico_AI** is developed to address this gap by providing an intelligent, AI-driven platform that assists users in understanding potential health conditions based on symptoms. The system integrates machine learning models with an interactive web interface to deliver fast, data-driven insights.

The application enables users to input symptoms and receive disease predictions using a trained machine learning model. Additionally, it features a chatbot for answering general health-related queries and an appointment booking system that allows users to take actionable steps after receiving predictions.

This project demonstrates the real-world application of:

* Artificial Intelligence in healthcare
* Machine learning model integration with web systems
* Full-stack development using Flask
* User-centric and scalable system design

While Medico_AI is not a substitute for professional medical advice, it serves as a supportive tool for early awareness, guidance, and decision-making.

---

## ✨ Key Features

**AI Chatbot** – Interactive assistant for health queries
**Disease Prediction System** – ML-based prediction using symptoms
**Appointment Booking System** – Schedule medical consultations
**User Authentication** – Secure login & registration
**Data-Driven Insights** – Based on trained datasets
**User-Friendly Interface** – Clean and responsive UI

---

## 🏗️ System Architecture

The system follows a modular architecture:

* Frontend sends user input (symptoms / queries)
* Flask backend processes requests
* ML model predicts disease outcomes
* Results are displayed to the user
* Database stores user and appointment data

---

## 🛠️ Tech Stack

| Category         | Technology Used    |
| ---------------- | ------------------ |
| Frontend         | HTML, CSS          |
| Backend          | Python (Flask)     |
| Machine Learning | Scikit-learn (SVC) |
| Database         | SQLite             |
| Version Control  | Git & GitHub       |

---

## 📂 Project Structure

```
Medico_AI/
│
├── static/                # CSS, assets
├── templates/             # HTML templates
├── models/                # ML model (svc.pkl)
├── datasets/              # Training datasets
├── app.py                 # Main Flask application
├── database.db            # SQLite database
├── requirements.txt       # Dependencies
└── README.md
```

---

## Installation & Setup

### 🔹 1. Clone the Repository

```
git clone https://github.com/AyushiParsai/Medico_AI.git
cd Medico_AI
```

### 🔹 2. Create Virtual Environment

```
python -m venv venv
venv\Scripts\activate
```

### 🔹 3. Install Dependencies

```
pip install -r requirements.txt
```

### 🔹 4. Run the Application

python app.py

## 🌐 Usage

1. Open browser
2. Navigate to: **http://127.0.0.1:5000**
3. Use the system to:

   * Interact with chatbot
   * Predict diseases
   * Book appointments

---

## 🧠 Machine Learning Model

* **Algorithm Used:** Support Vector Classifier (SVC)
* **Library:** Scikit-learn
* **Input:** Symptoms
* **Output:** Predicted disease

The model is trained on a structured dataset of symptoms and diseases to provide accurate predictions.

---

##  Future Enhancements

* Integration with real-time healthcare APIs
* Mobile-friendly responsive design
* Advanced deep learning models
* Cloud deployment (AWS / Render / Railway)
* Voice-enabled assistant

---

##  Deployment

This project can be deployed using:

* Render
* Railway
* AWS / Azure
