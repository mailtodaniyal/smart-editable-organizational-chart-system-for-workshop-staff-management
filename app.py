import os
from flask import Flask, render_template, request, jsonify, redirect, url_for
import json
from datetime import datetime

app = Flask(__name__)

DATA_FILE = 'data.json'

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return {"departments": [], "employees": []}

def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/departments')
def get_departments():
    data = load_data()
    return jsonify(data["departments"])

@app.route('/api/employees')
def get_employees():
    data = load_data()
    return jsonify(data["employees"])

@app.route('/api/employees/<employee_id>')
def get_employee(employee_id):
    data = load_data()
    for employee in data["employees"]:
        if employee["id"] == employee_id:
            return jsonify(employee)
    return jsonify({"error": "Employee not found"}), 404

@app.route('/api/employees', methods=['POST'])
def add_employee():
    data = load_data()
    new_employee = request.json
    data["employees"].append(new_employee)
    save_data(data)
    return jsonify({"success": True})

@app.route('/api/employees/<employee_id>', methods=['PUT'])
def update_employee(employee_id):
    data = load_data()
    for i, employee in enumerate(data["employees"]):
        if employee["id"] == employee_id:
            data["employees"][i] = request.json
            save_data(data)
            return jsonify({"success": True})
    return jsonify({"error": "Employee not found"}), 404

@app.route('/api/employees/<employee_id>', methods=['DELETE'])
def delete_employee(employee_id):
    data = load_data()
    data["employees"] = [emp for emp in data["employees"] if emp["id"] != employee_id]
    save_data(data)
    return jsonify({"success": True})

@app.route('/api/departments', methods=['POST'])
def add_department():
    data = load_data()
    new_dept = request.json
    data["departments"].append(new_dept)
    save_data(data)
    return jsonify({"success": True})

@app.route('/api/departments/<dept_id>', methods=['PUT'])
def update_department(dept_id):
    data = load_data()
    for i, dept in enumerate(data["departments"]):
        if dept["id"] == dept_id:
            data["departments"][i] = request.json
            save_data(data)
            return jsonify({"success": True})
    return jsonify({"error": "Department not found"}), 404

@app.route('/api/departments/<dept_id>', methods=['DELETE'])
def delete_department(dept_id):
    data = load_data()
    data["departments"] = [dept for dept in data["departments"] if dept["id"] != dept_id]
    save_data(data)
    return jsonify({"success": True})

@app.route('/api/import', methods=['POST'])
def import_data():
    data = load_data()
    imported_data = request.json
    if "departments" in imported_data:
        data["departments"].extend(imported_data["departments"])
    if "employees" in imported_data:
        data["employees"].extend(imported_data["employees"])
    save_data(data)
    return jsonify({"success": True})

@app.route('/api/export')
def export_data():
    data = load_data()
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)