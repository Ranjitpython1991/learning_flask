from  flask import Flask, request, jsonify,render_template
app= Flask(__name__)    

@app.route('/')
def home():
    return "Welcome to the Flask App!"

# get request example
@app.route('/user/<username>', methods=['GET'])
def get_user(username):
    return  f"Hello {username}"


@app.route('/hello/<name>')
def hello(name):
    return render_template("index.html", name=name)

# login api 






if __name__==  '__main__':
    app.run(debug=True)