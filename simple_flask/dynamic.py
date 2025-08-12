from flask import Flask, redirect, url_for
# url_for() function is very useful for dynamically building
app= Flask(__name__)

# URLs for the application. It is used to generate URLs for the
# application dynamically.
@app.route('/admin')    
def admin():
    return ' welcome Admin Page'

@app.route('/guest/<guest>')
def hello_guest(guest):
   return 'Hello %s you are as login as Guest' % guest


@app.route('/user/<name>')
def hello_user(name):
   if name =='admin':
      return redirect(url_for('hello_admin'))
   else:
      return redirect(url_for('hello_guest',guest = name))
s

if __name__ == '__main__':
    app.run(debug=True)
    # debug=True will reload the server automatically when you make changes to the code.
    # This is useful during development to see changes without restarting the server manually.
