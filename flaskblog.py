from flask import Flask, render_template

# Create a Flask Instance
app = Flask(__name__)

# Default route decorator
@app.route("/")

# Home route decorator
@app.route("/home")
def home():
    return render_template('home.html')

# About route decorator
@app.route("/about")
def about():
    return render_template('about.html')

# User route decorator
@app.route("/user")
def user():
    return render_template('user.html')

# Invalid URL
@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

if __name__ == '__main__':
    app.run(debug=True)



