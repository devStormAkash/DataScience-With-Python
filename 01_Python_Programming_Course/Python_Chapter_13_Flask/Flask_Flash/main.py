from flask import Flask,render_template,flash

app = Flask(__name__)
app.secret_key = "32543jvjm2r4j@67"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/logout")
def logout():
    flash("You are logged out","success")
    return render_template("index.html")
app.run(debug=True)