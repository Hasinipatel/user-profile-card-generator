from flask import Flask, render_template, request

app = Flask(__name__)

# Home Page
@app.route('/')
def home():
    return render_template('index.html')

# Handle Form Submission
@app.route('/profile', methods=['POST'])
def profile():

    name = request.form['name']
    bio = request.form['bio']
    image = request.form['image']

    profile_data = {
        'name': name,
        'bio': bio,
        'image': image
    }

    return render_template('profile.html', profile=profile_data)

if __name__ == '__main__':
    app.run(debug=True)