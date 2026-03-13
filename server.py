from flask import Flask, render_template, request
app = Flask(__name__)

@app.route('/')
def home():
    # Define the variable requested
    name = 'Thomas'
    
    # Render the template and pass the variable 'name' to the html
    return render_template('home.html', name = name)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/users/')
def user_profile(username):
    return render_template('profile.html', username = username)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000) 