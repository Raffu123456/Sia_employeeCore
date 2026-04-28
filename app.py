from flask import Flask, render_template, request, redirect, url_for
from supabase import create_client, Client
import os

app = Flask(__name__)

# Replace with your actual Supabase Project URL and Anon Key
SUPABASE_URL = "https://tdzgmouoldrgruxylzes.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InRkemdtb3VvbGRyZ3J1eHlsemVzIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzczMTY3NTMsImV4cCI6MjA5Mjg5Mjc1M30.bHUxGYgwZVm-NjZIECqKl5ECUWjV8eEsjrIQatbW-uE"
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

@app.route('/')
def landing():
    try:
        # Fetch the real-time count from Supabase
        response = supabase.table("employees").select("*", count="exact").execute()
        count = response.count if response.count is not None else 0
    except Exception:
        count = 0
    
    # CHANGE THIS LINE: from 'landing.html' to 'landingpage.html'
    return render_template('landingpage.html', count=count)

@app.route('/dashboard')
def index():
    # Fetch all employees ordered by creation date
    response = supabase.table("employees").select("*").order("created_at").execute()
    employees = response.data
    
    # Calculate yearly salary for each employee
    for emp in employees:
        monthly = float(emp.get('salary_monthly', 0) or 0)
        emp['salary_yearly'] = monthly * 12
        
    return render_template('index.html', employees=employees)

@app.route('/add', methods=['POST'])
def add_employee():
    data = {
        "id": request.form['id'],
        "name": request.form['name'],
        "role": request.form['role'],
        "phone": request.form['phone'],
        "email": request.form['email'],
        "profile_url": request.form['profile_url'],
        "salary_monthly": float(request.form['salary_monthly']),
        "status": "Active"
    }
    supabase.table("employees").insert(data).execute()
    return redirect(url_for('index'))

@app.route('/update/<emp_id>', methods=['POST'])
def update_employee(emp_id):
    data = {
        "name": request.form['name'],
        "role": request.form['role'],
        "phone": request.form['phone'],
        "email": request.form['email'],
        "salary_monthly": float(request.form['salary_monthly'])
    }
    supabase.table("employees").update(data).eq("id", emp_id).execute()
    return redirect(url_for('index'))

@app.route('/delete/<emp_id>')
def delete_employee(emp_id):
    supabase.table("employees").delete().eq("id", emp_id).execute()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)