from flask import Flask,render_template

#app = Flask(__name__) # Now the path for file in static is "http://127.0.0.1:5000/static/background.css"
# Now we can change the path of static file by static_path_url 
# app = Flask(__name__,static_url_path="/public/website") Now the url of the file in static folder is http://127.0.0.1:5000/public/website/background.css    ,,, now instead of "/static" we add "/public/website" at the end of local host and server

# Also we can change the location from where our files will come , now instead of static we can make location assets folder

#app = Flask(__name__,static_folder="assets") # Now we have the url of files in static changed to "http://127.0.0.1:5000/assets/another.css" ,,, we can not access noew static folder as our static folder is changed to assets

# Now we can set both path and folder

app = Flask(__name__, static_folder="assets" , static_url_path="/static/public") # After doing this now url becomes "http://127.0.0.1:5000/static/public/another.css"

@app.route("/")
def home():
    return render_template("index.html")
app.run(debug=True)