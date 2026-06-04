    with open("data.txt", "w") as f:
        f.write(f"The name is {request.form['name']}\nEmail is {request.form['email']}\nPassword is {request.form['password']}")