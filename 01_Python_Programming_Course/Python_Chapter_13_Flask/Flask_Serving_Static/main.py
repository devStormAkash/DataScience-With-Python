from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def hello_world():
    return render_template("akash.html")

@app.route("/downloadpage")
def download():
    return render_template("download.html")
app.run(debug=True)