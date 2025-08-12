from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # Get form data
        username = request.form.get('username')
        password = request.form.get('password')

        # Simple check (replace with DB check later)
        if username == "admin" and password == "1234":
            return f"Welcome, {username}!"
        else:
            return "Invalid username or password"

    return render_template("login.html")

if __name__ == "__main__":
    app.run(debug=True)
