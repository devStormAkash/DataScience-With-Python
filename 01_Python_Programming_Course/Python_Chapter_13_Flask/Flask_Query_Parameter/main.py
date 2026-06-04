from flask import Flask,render_template,request

app = Flask(__name__)

@app.route("/")
def home():
    name = "Akash Giri"
    token = 45000
    if 'my_name' in request.args.keys():
        name = request.args['my_name']
    if 'tokens'  in request.args.keys():
        token = request.args['tokens']
    return render_template("index.html",person_name = name,total_token = token)
app.run(debug=True) 