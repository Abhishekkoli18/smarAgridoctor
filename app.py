import os
import numpy as np
from flask import Flask, request, render_template, session, redirect, url_for, flash
from werkzeug.utils import secure_filename
from PIL import Image
import mysql.connector
import google.generativeai as genai
from tensorflow.keras.models import load_model
import google.generativeai as genai
from google.generativeai import GenerativeModel

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# ✅ Google Gemini Configuration
genai.configure(api_key="AIzaSyDFJLCTMrzZncMo1Wjisk-BkusTeggsjm0")


gemini_model = genai.GenerativeModel(model_name="models/gemini-1.5-flash")

# ✅ Flask App Setup

# ✅ Upload folder setup
UPLOAD_FOLDER = 'static/uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# ✅ Allowed extensions
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# ✅ Load ML model
model = load_model('model/plant_disease_model_v2.h5')
class_names = [
    'Apple___Black_rot',
    'Apple___healthy',
    'Corn___Common_rust',
    'Tomato___Late_blight',
    'Tomato___healthy'
]

# ✅ MySQL connection
conn = mysql.connector.connect(
    host="localhost",
    user="agriuser",
    password="mypassword",
    database="smartagridb"
)
cursor = conn.cursor(dictionary=True)

@app.route('/detect', methods=['GET', 'POST'])
def detect():
    # ✅ Initialize all variables
    prediction = None
    filename = None
    explanation = ""

    explanation_symptoms_en = ""
    explanation_causes_en = ""
    explanation_treatment_en = ""
    explanation_pesticides_en = ""
    explanation_symptoms_kn = ""
    explanation_causes_kn = ""
    explanation_treatment_kn = ""
    explanation_pesticides_kn = ""

    if request.method == 'POST':
        image = request.files.get('image')
        if image and allowed_file(image.filename):
            filename = secure_filename(image.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            image.save(filepath)

            # 🧠 Predict the disease
            img = Image.open(filepath).resize((224, 224))
            img = np.array(img) / 255.0
            img = np.expand_dims(img, axis=0)
            prediction_result = model.predict(img)
            predicted_class = class_names[np.argmax(prediction_result)]
            prediction = predicted_class

            # 🧠 Gemini Prompt: Structured with headings
            prompt = f"""
You are an agricultural expert. Explain the plant disease: {predicted_class}.
Respond in this exact format using clear headings:

### SYMPTOMS
Write symptoms in English.

### CAUSES
Write causes and how it spreads in English.

### TREATMENT
Write prevention and cure methods in English.

### PESTICIDES
Suggest recommended pesticides in English.

### SYMPTOMS_KN
Write the Kannada translation of the SYMPTOMS section.

### CAUSES_KN
Kannada translation of the CAUSES section.

### TREATMENT_KN
Kannada translation of the TREATMENT section.

### PESTICIDES_KN
Kannada translation of the PESTICIDES section.
"""

            try:
                response = gemini_model.generate_content(
                    contents=[{"parts": [{"text": prompt}]}]
                )
                explanation = response.text

                # 🧠 Split explanation into sections
                def extract(section):
                    try:
                        return explanation.split(f"### {section}")[1].split("###")[0].strip()
                    except:
                        return ""

                explanation_symptoms_en = extract("SYMPTOMS")
                explanation_causes_en = extract("CAUSES")
                explanation_treatment_en = extract("TREATMENT")
                explanation_pesticides_en = extract("PESTICIDES")
                explanation_symptoms_kn = extract("SYMPTOMS_KN")
                explanation_causes_kn = extract("CAUSES_KN")
                explanation_treatment_kn = extract("TREATMENT_KN")
                explanation_pesticides_kn = extract("PESTICIDES_KN")

            except Exception as e:
                explanation = f"⚠️ Gemini API Error: {str(e)}"

            # 💾 Save to database
            if 'user' in session:
                user_id = session['user']['id']
                cursor.execute(
                    "INSERT INTO detections (user_id, image_filename, predicted_class, explanation) VALUES (%s, %s, %s, %s)",
                    (user_id, filename, predicted_class, explanation)
                )
                conn.commit()

    # ✅ Render template for both GET and POST
    return render_template("detect.html",
        prediction=prediction,
        image=filename,
        explanation=explanation,
        explanation_symptoms_en=explanation_symptoms_en,
        explanation_symptoms_kn=explanation_symptoms_kn,
        explanation_causes_en=explanation_causes_en,
        explanation_causes_kn=explanation_causes_kn,
        explanation_treatment_en=explanation_treatment_en,
        explanation_treatment_kn=explanation_treatment_kn,
        explanation_pesticides_en=explanation_pesticides_en,
        explanation_pesticides_kn=explanation_pesticides_kn,
        language="en"
    )




# ✅ Basic Routes
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        phone = request.form['phone']
        password = request.form['password']
        cursor.execute("SELECT * FROM users WHERE phone = %s AND password = %s", (phone, password))
        user = cursor.fetchone()
        if user:
            session['user'] = {'id': user['id'], 'name': user['name'], 'phone': user['phone']}
            flash("✅ Logged in successfully!", "success")
            return redirect(url_for('home'))
        else:
            flash("⚠️ Invalid credentials", "error")
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        name = request.form['name']
        phone = request.form['phone']
        password = request.form['password']
        cursor.execute("SELECT * FROM users WHERE phone = %s", (phone,))
        if cursor.fetchone():
            flash("⚠️ Phone number already registered.", "error")
        else:
            cursor.execute("INSERT INTO users (name, phone, password) VALUES (%s, %s, %s)", (name, phone, password))
            conn.commit()
            flash("✅ Account created! Please log in.", "success")
            return redirect(url_for('login'))
    return render_template('signup.html')

@app.route('/forgot-password', methods=['GET', 'POST'])
def forgot_password():
    if request.method == 'POST':
        phone = request.form['phone']
        new_password = request.form['new_password']
        cursor.execute("SELECT * FROM users WHERE phone = %s", (phone,))
        if cursor.fetchone():
            cursor.execute("UPDATE users SET password = %s WHERE phone = %s", (new_password, phone))
            conn.commit()
            flash("✅ Password updated! Please login.", "success")
            return redirect(url_for('login'))
        else:
            flash("⚠️ Phone number not found!", "error")
    return render_template('forgot-password.html')

@app.route('/logout')
def logout():
    session.clear()
    flash("You've been logged out.", "info")
    return redirect(url_for('home'))


# ✅ Dashboard + Other Pages
@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/dashboard2')
def dashboard2():
    if 'user' not in session:
        return redirect(url_for('login'))
    user_id = session['user']['id']
    cursor.execute("SELECT * FROM detections WHERE user_id = %s ORDER BY detected_on DESC", (user_id,))
    history = cursor.fetchall()
    return render_template('dashboard2.html', name=session['user']['name'], phone=session['user']['phone'], history=history)

@app.route('/weather')
def weather():
    return render_template('weather.html')

@app.route('/pesticide')
def pesticide():
    return render_template('pesticide.html')

@app.route('/advisory')
def advisory():
    return render_template('advisory.html')

@app.route('/voice')
def voice():
    return render_template('voice.html')

@app.route('/market')
def market():
    return render_template('market.html')

@app.route('/storelocator')
def storelocator():
    return render_template('storelocator.html')


# ✅ Run App
if __name__ == '__main__':
    app.run(debug=True)
