from flask import Flask , request ,render_template

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def hello_world():
    # print(request.method)
    # print(request.form) # It is an dictionary json data
    # We can also store this data into our file
    if(request.method == "POST") :
        with open("data.txt", "w") as f:
            f.write(f"The name is {request.form['name']}\nEmail is {request.form['email']}\nPassword is {request.form['password']}")
            return render_template("index.html")
    return render_template("index.html")
app.run(debug=True)