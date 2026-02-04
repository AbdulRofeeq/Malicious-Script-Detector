from flask import Flask, render_template, request
import pickle

# Load trained model and vectorizer
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None

    if request.method == "POST":
        # 1️⃣ Check if a file was uploaded
        uploaded_file = request.files.get("file")

        if uploaded_file and uploaded_file.filename.endswith(".py"):
            # Read uploaded file content
            code_input = uploaded_file.read().decode("utf-8")
        else:
            # If no file, use textarea input
            code_input = request.form.get("code", "")

        # 2️⃣ Convert code text into numeric features
        code_vector = vectorizer.transform([code_input])

        # 3️⃣ Predict probabilities for each class
        proba = model.predict_proba(code_vector)[0]  # [safe_prob, malicious_prob]

        # 4️⃣ Determine label and confidence
        if proba[1] > proba[0]:
            prediction = f"⚠️ MALICIOUS SCRIPT DETECTED! ({proba[1]*100:.2f}% confidence)"
        else:
            prediction = f"✅ Script looks SAFE. ({proba[0]*100:.2f}% confidence)"

    # Render HTML template with prediction
    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)
