from flask import Flask ,render_template

app = Flask(__name__)

@app.route("/")
def home():
    student_marks = {
        "Akash":97,
        "Rudra":86,
        "Debjit":77,
        "Ankan":78,
        "Sankar":42,
        "Souvik":65,
        "Milan":56,
        "Aihik":30
    }
    return render_template("index.html",marks = student_marks)
app.run(debug=True)