from flask import Flask,render_template

app = Flask(__name__)

@app.route("/")
def hello_world():
    marks = {
        "Akash" : 9.5,
        "Ankan" : 9.7,
        "Rupam" : 9,
        "Pradip": 7.8,
        "Gaurav":8.5,
        "Seekha":10
    }
    return render_template("index.html", student_marks = marks)
app.run(debug=True)