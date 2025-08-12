# dynamic URL routing in Flask
# This code demonstrates how to create dynamic routes in a Flask application    
# that accept variables in the URL path.    

from flask import Flask
app = Flask(__name__)

@app.route('/blog/<int:postID>')
def show_blog(postID):
   return 'Blog Number %d' % postID

@app.route('/rev/<float:revNo>')
def revision(revNo):
   return 'Revision Number %f' % revNo

if __name__ == '__main__':
   app.run(debug=True, port=5000)