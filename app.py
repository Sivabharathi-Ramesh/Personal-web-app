import os
from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Ensure upload folder exists
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    # Fetch updates for both
    meenatchi_data = conn.execute("SELECT * FROM daily_work WHERE user_name = 'Meenatchi' ORDER BY date DESC").fetchall()
    siva_data = conn.execute("SELECT * FROM daily_work WHERE user_name = 'Sivabharathi' ORDER BY date DESC").fetchall()
    
    # Fetch project statuses
    m_projects = conn.execute("SELECT * FROM projects WHERE user_name = 'Meenatchi'").fetchall()
    s_projects = conn.execute("SELECT * FROM projects WHERE user_name = 'Sivabharathi'").fetchall()
    
    conn.close()
    return render_template('index.html', 
                           m_work=meenatchi_data, s_work=siva_data,
                           m_proj=m_projects, s_proj=s_projects)

@app.route('/add_work', methods=['POST'])
def add_work():
    user = request.form['user_name']
    topic = request.form['topic']
    coding = request.form['coding']
    file = request.files['file']
    
    filename = None
    if file and file.filename != '':
        filename = file.filename
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

    conn = get_db_connection()
    conn.execute("INSERT INTO daily_work (user_name, topic, coding_practice, file_path) VALUES (?, ?, ?, ?)",
                 (user, topic, coding, filename))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)