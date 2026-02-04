🛡 Malicious Script Detector (Machine Learning Web App)

A beginner-friendly cybersecurity + machine learning project that detects whether a script is SAFE or MALICIOUS using a trained AI model and a web interface.

Built with Python, Scikit-learn, and Flask.

🚀 Features

✔ Detects malicious code patterns
✔ Machine Learning (Supervised Learning)
✔ Trained on 100 labeled scripts
✔ Web interface (no terminal needed)
✔ Beginner-friendly project structure

🧠 How It Works

A dataset of safe (0) and malicious (1) scripts is created

Text data is converted into numbers using TF-IDF Vectorizer

A Naive Bayes Machine Learning model is trained

The trained model is saved

A Flask web app allows users to paste code and get predictions

🛠 Technologies Used

Python 🐍

Pandas

Scikit-learn

TF-IDF (Text Feature Extraction)

Naive Bayes Algorithm

Flask (Web Framework)

HTML/CSS

📂 Project Structure
MaliciousScriptDetector/
│
├── dataset.csv            # Training data (100 scripts)
├── train_model.py         # Trains ML model
├── model.pkl              # Saved ML model
├── vectorizer.pkl         # Saved text vectorizer
├── app.py                 # Flask web application
│
└── templates/
      └── index.html       # Web interface

⚙ Installation & Setup
1️⃣ Install Python

Download from: https://python.org

2️⃣ Install Required Libraries

Open terminal inside project folder:

python -m pip install pandas scikit-learn flask

3️⃣ Train the Model
python train_model.py


This will generate:

model.pkl

vectorizer.pkl

4️⃣ Run the Web App
python app.py


Open browser and go to:

http://127.0.0.1:5000

🧪 How To Use the Website

Paste any script into the textbox

Click Detect

The system will display:

✅ SAFE

⚠️ MALICIOUS

🧾 Example Scripts to Test
✅ Safe Script Example
print("Hello World")
for i in range(5):
    print(i)

⚠️ Malicious Script Example
import os
os.system("shutdown /s")

⚠️ Another Malicious Example
eval(input("Enter command: "))

📊 Machine Learning Model
Step	Method Used
Text Processing	TF-IDF Vectorizer
Algorithm	Multinomial Naive Bayes
Learning Type	Supervised Learning
Dataset Size	100 scripts
⚠ Limitations

This is a learning project, so:

It detects patterns, not real-time system behavior

New unseen attack styles may not be detected

Larger datasets improve accuracy