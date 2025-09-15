#!/usr/bin/env python3
"""
employee_manager.py

Automated Employee Management System (SQLite + CLI)

Usage examples:
    # initialize database
    python3 employee_manager.py init

    # seed sample data
    python3 employee_manager.py seed

    # add employee
    python3 employee_manager.py add --name "Anjali" --role "Analyst" --dept "Finance" --salary 40000

    # view all employees
    python3 employee_manager.py view

    # update employee (by id)
    python3 employee_manager.py update --id 1 --role "Senior Engineer" --salary 55000

    # delete employee
    python3 employee_manager.py delete --id 2

    # export CSV report
    python3 employee_manager.py export --outfile employee_report.csv

    # interactive menu (locally)
    python3 employee_manager.py interactive
"""
import sqlite3
import argparse
import csv
import os
import sys

DB = os.path.join(os.path.dirname(__file__), "employee.db")

def get_conn():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
CREATE TABLE IF NOT EXISTS employees (
    emp_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    role TEXT,
    department TEXT,
    salary REAL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);
""")

    conn.commit()
    conn.close()
    print("Initialized database at", DB)

def add_employee(name, role, department, salary):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("INSERT INTO employees (name, role, department, salary) VALUES (?, ?, ?, ?)", 
            (name, role, department, salary))

    conn.commit()
    emp_id = cur.lastrowid
    conn.close()
    print(f"Added employee id={emp_id} name={name}")
    return emp_id

def update_employee(emp_id, name=None, role=None, department=None, salary=None):
    conn = get_conn()
    cur = conn.cursor()
    # build dynamic update
    fields = []
    params = []
    if name is not None:
        fields.append('name = ?'); params.append(name)
    if role is not None:
        fields.append('role = ?'); params.append(role)
    if department is not None:
        fields.append('department = ?'); params.append(department)
    if salary is not None:
        fields.append('salary = ?'); params.append(salary)
    if not fields:
        print("No fields to update."); return
    params.append(emp_id)
    sql = f"UPDATE employees SET {', '.join(fields)} WHERE emp_id = ?"
    cur.execute(sql, params)
    conn.commit()
    print(f"Updated employee id={emp_id}, rows={cur.rowcount}")
    conn.close()

def delete_employee(emp_id):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("DELETE FROM employees WHERE emp_id = ?", (emp_id,))
    conn.commit()
    print(f"Deleted employee id={emp_id}, rows={cur.rowcount}")
    conn.close()

def get_all_employees():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT emp_id, name, role, department, salary, created_at FROM employees ORDER BY emp_id")
    rows = cur.fetchall()
    conn.close()
    return rows

def export_csv(outfile):
    rows = get_all_employees()
    with open(outfile, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['emp_id','name','role','department','salary','created_at'])
        for r in rows:
            writer.writerow([r['emp_id'], r['name'], r['role'], r['department'], r['salary'], r['created_at']])
    print(f"Exported {len(rows)} rows to {outfile}")

def seed_sample():
    init_db()
    add_employee('Rahul Sharma', 'Engineer', 'IT', 45000)
    add_employee('Anjali Verma', 'Analyst', 'Finance', 40000)
    add_employee('Suresh Kumar', 'Support Engineer', 'IT', 38000)
    print('Seeded sample data.')

def interactive_menu():
    init_db()
    while True:
        print('\\nEmployee Manager - choose an option:')
        print('1. Add employee')
        print('2. Update employee')
        print('3. View employees')
        print('4. Delete employee')
        print('5. Export CSV report')
        print('6. Exit')
        choice = input('Enter choice (1-6): ').strip()
        if choice == '1':
            name = input('Name: ').strip()
            role = input('Role: ').strip()
            dept = input('Department: ').strip()
            salary = input('Salary: ').strip()
            try:
                salary = float(salary)
            except:
                salary = 0.0
            add_employee(name, role, dept, salary)
        elif choice == '2':
            eid = input('Employee ID to update: ').strip()
            try:
                eid = int(eid)
            except:
                print('Invalid ID'); continue
            name = input('New name (leave blank to skip): ').strip() or None
            role = input('New role (leave blank to skip): ').strip() or None
            dept = input('New department (leave blank to skip): ').strip() or None
            sal = input('New salary (leave blank to skip): ').strip() or None
            sal = float(sal) if sal else None
            update_employee(eid, name=name, role=role, department=dept, salary=sal)
        elif choice == '3':
            rows = get_all_employees()
            if not rows:
                print('No employees found.')
            else:
                for r in rows:
                    print(dict(r))
        elif choice == '4':
            eid = input('Employee ID to delete: ').strip()
            try:
                eid = int(eid)
            except:
                print('Invalid ID'); continue
            delete_employee(eid)
        elif choice == '5':
            out = input('Output CSV filename (e.g. report.csv): ').strip() or 'employee_report.csv'
            export_csv(out)
        elif choice == '6':
            print('Exiting.')
            sys.exit(0)
        else:
            print('Invalid choice.')

def main():
    parser = argparse.ArgumentParser(description='Automated Employee Management System')
    sub = parser.add_subparsers(dest='cmd')

    sub.add_parser('init', help='Initialize the database')
    sub.add_parser('seed', help='Initialize + seed sample data')

    p_add = sub.add_parser('add', help='Add an employee')
    p_add.add_argument('--name', required=True)
    p_add.add_argument('--role', required=False, default='Employee')
    p_add.add_argument('--dept', required=False, default='General')
    p_add.add_argument('--salary', required=False, type=float, default=0.0)

    p_update = sub.add_parser('update', help='Update an employee by id')
    p_update.add_argument('--id', required=True, type=int)
    p_update.add_argument('--name', required=False)
    p_update.add_argument('--role', required=False)
    p_update.add_argument('--dept', required=False)
    p_update.add_argument('--salary', required=False, type=float)

    p_del = sub.add_parser('delete', help='Delete employee by id')
    p_del.add_argument('--id', required=True, type=int)

    sub.add_parser('view', help='View all employees')

    p_export = sub.add_parser('export', help='Export CSV report')
    p_export.add_argument('--outfile', required=False, default='employee_report.csv')

    sub.add_parser('interactive', help='Run interactive menu (use locally)')

    args = parser.parse_args()

    if args.cmd == 'init':
        init_db()
    elif args.cmd == 'seed':
        seed_sample()
    elif args.cmd == 'add':
        init_db(); add_employee(args.name, args.role, args.dept, args.salary)
    elif args.cmd == 'update':
        update_employee(args.id, name=args.name, role=args.role, department=args.dept, salary=args.salary)
    elif args.cmd == 'delete':
        delete_employee(args.id)
    elif args.cmd == 'view':
        rows = get_all_employees()
        if not rows:
            print('No employees found.')
        else:
            for r in rows:
                print(dict(r))
    elif args.cmd == 'export':
        export_csv(args.outfile)
    elif args.cmd == 'interactive' or args.cmd is None:
        interactive_menu()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
