from flask import Flask, render_template, request, redirect, url_for, session, flash, send_file
from werkzeug.security import check_password_hash, generate_password_hash
from werkzeug.utils import secure_filename
import os
import io

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

# Simple user database (change these passwords!)
USERS = {
    'admin': generate_password_hash('admin123'),
    'student1': generate_password_hash('pass123'),
    'student2': generate_password_hash('pass456'),
}

ADMIN_USERS = ['admin']

@app.route('/')
def index():
    if 'username' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if username in USERS and check_password_hash(USERS[username], password):
            session['username'] = username
            session['is_admin'] = username in ADMIN_USERS
            flash(f'Welcome, {username}!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid credentials', 'danger')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect(url_for('login'))
    
    if session.get('is_admin'):
        return render_template('admin.html', username=session['username'])
    return render_template('dashboard.html', username=session['username'])

@app.route('/analyze', methods=['POST'])
def analyze():
    if 'username' not in session:
        return redirect(url_for('login'))
    
    if 'file' not in request.files:
        flash('No file uploaded', 'danger')
        return redirect(url_for('dashboard'))
    
    file = request.files['file']
    
    if file.filename == '' or not file.filename.endswith('.docx'):
        flash('Please upload a .docx file', 'danger')
        return redirect(url_for('dashboard'))
    
    # Simulated results
    session['results'] = {
        'filename': file.filename,
        'plagiarism': 23,
        'ai_detection': 45,
        'status': 'complete'
    }
    
    flash('Analysis complete!', 'success')
    return redirect(url_for('results'))

@app.route('/results')
def results():
    if 'username' not in session:
        return redirect(url_for('login'))
    
    if 'results' not in session:
        flash('No results available', 'warning')
        return redirect(url_for('dashboard'))
    
    return render_template('results.html', 
                         username=session['username'],
                         results=session['results'])

@app.route('/health')
def health():
    return {'status': 'healthy'}, 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port, debug=False)
