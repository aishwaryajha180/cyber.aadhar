# app.py
from flask import Flask, render_template, request, redirect, url_for, session
from functools import wraps
import json

app = Flask(__name__)
app.secret_key = 'your-very-secure-key'

def load_data():
    with open('db/aadhar_sample.json', 'r') as f:
        return json.load(f)

def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not session.get('logged_in'):
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username == 'admin' and password == '1234':
            session['logged_in'] = True
            return redirect(url_for('home'))
        return render_template('login.html', error="\u274c Invalid credentials")
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/')
@login_required
def home():
    return render_template('input.html')

@app.route('/search', methods=['POST'])
@login_required
def search():
    aadhaar = request.form.get('aadhaar', '').strip()
    if len(aadhaar) != 12 or not aadhaar.isdigit():
        return render_template('input.html', error="\u274c Invalid Aadhaar Number")

    users = load_data()
    for user in users:
        if user['aadhaar'] == aadhaar:
            timeline = []
            for job in user.get("jobs", []):
                timeline.append({"year": job['from'][:4], "event": f"Joined {job['company']} as {job['role']}"})
            return render_template('profile_view.html', user=user, timeline=timeline)

    return render_template('input.html', error="\u274c Aadhaar not found")

if __name__ == '__main__':
    app.run(debug=True)






