from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
from datetime import datetime
# Make sure model.py is in the same folder
from model import detect_risk 

app = Flask(
    __name__,
    template_folder="../frontend/templates", 
    static_folder="../frontend/static"
)

# REQUIRED: Secret key for session management
app.secret_key = "super_secret_key_change_this_in_production"
DB_NAME = "insider.db"

# -------------------- DATABASE SETUP --------------------
def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cur = conn.cursor()
    # Table 1: Activity Logs
    cur.execute("""
    CREATE TABLE IF NOT EXISTS activity (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        login_time INTEGER,
        files INTEGER,
        device TEXT,
        risk TEXT,
        time TEXT
    )
    """)
    # Table 2: Alerts
    cur.execute("""
    CREATE TABLE IF NOT EXISTS alerts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        message TEXT,  
        severity TEXT,
        time TEXT
    )
    """)
    conn.commit()
    conn.close()

# Initialize DB immediately
init_db()

def save_alerts(username, alerts_list):
    conn = get_db()
    cur = conn.cursor()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    for reason, severity in alerts_list:
        cur.execute(
            "INSERT INTO alerts VALUES (NULL, ?, ?, ?, ?)",
            (username, reason, severity, now)
        )
    conn.commit()
    conn.close()

# -------------------- ROUTES --------------------

@app.route('/')
def home():
    # 1. Check if logged in
    if 'user' not in session:
        return redirect(url_for('login'))
    
    # 2. RENDER THE HOME PAGE (Do not redirect to dashboard)
    # This ensures your new "Mission Control" page shows up
    return render_template("index.html", title="Mission Control")

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        # Demo Credentials
        if username == "admin" and password == "password123":
            session['user'] = username
            return redirect(url_for('home')) # Redirect to Home, not Dashboard
        else:
            flash("Invalid Username or Password!", "error")
    
    return render_template("login.html")

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

@app.route('/activity', methods=['GET', 'POST'])
def activity():
    if 'user' not in session: return redirect(url_for('login'))

    if request.method == 'POST':
        username = request.form.get('username')
        login_time = int(request.form.get('login_time'))
        files = int(request.form.get('files'))
        device = request.form.get('device')

        # Logic from model.py
        risk, alerts_found = detect_risk(login_time, files, device)
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        conn = get_db()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO activity VALUES (NULL, ?, ?, ?, ?, ?, ?)",
            (username, login_time, files, device, risk, now)
        )
        conn.commit()
        conn.close()

        if alerts_found:
            save_alerts(username, alerts_found)

        return redirect(url_for('dashboard'))

    return render_template("activity.html", title="Submit Activity")

@app.route('/dashboard')
def dashboard():
    if 'user' not in session: return redirect(url_for('login'))

    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM activity ORDER BY id DESC")
    data = cur.fetchall()

    # Calculate stats for the dashboard cards
    cur.execute("SELECT COUNT(*) FROM activity WHERE risk='High'")
    high = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM activity WHERE risk='Medium'")
    medium = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM activity WHERE risk='Low'")
    low = cur.fetchone()[0]
    conn.close()

    return render_template("dashboard.html", data=data, high=high, medium=medium, low=low, title="Dashboard")
@app.route('/alerts')
def alerts():
    if 'user' not in session: return redirect(url_for('login'))

    conn = get_db()
    cur = conn.cursor()
    # Fetch all alerts
    cur.execute("SELECT * FROM alerts ORDER BY id DESC")
    raw_rows = cur.fetchall()
    conn.close()

    # --- GROUPING LOGIC ---
    # We will group alerts that belong to the same User and the same Timestamp.
    grouped_incidents = {}

    for row in raw_rows:
        # Create a unique key for this specific incident
        key = (row['username'], row['time'])

        if key not in grouped_incidents:
            grouped_incidents[key] = {
                'username': row['username'],
                'time': row['time'],
                'reasons': [],     # List to store multiple messages
                'max_severity': 0, # Helper to find the worst severity
                'severity_label': 'Low'
            }

        # 1. Add the alert message to the list
        grouped_incidents[key]['reasons'].append(row['message'])

        # 2. Determine Severity Score (High > Medium > Low)
        severity_map = {'LOW': 1, 'MEDIUM': 2, 'HIGH': 3}
        current_sev_score = severity_map.get(row['severity'].upper(), 1)

        # Update if this new alert is more severe than previous ones in the group
        if current_sev_score > grouped_incidents[key]['max_severity']:
            grouped_incidents[key]['max_severity'] = current_sev_score
            grouped_incidents[key]['severity_label'] = row['severity'].upper()

    # Convert the dictionary values back to a list
    final_alerts_list = list(grouped_incidents.values())

    return render_template("alerts.html", alerts=final_alerts_list, title="Alerts")
    return render_template("alerts.html", alerts=alerts, title="Alerts")

# Fix for favicon 404 warning
@app.route('/favicon.ico')
def favicon():
    return "", 204

if __name__ == '__main__':
    app.run(debug=True)