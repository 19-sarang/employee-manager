# Automated Employee Management System (SQLite + CLI)

**Overview**
A small, resume-friendly project demonstrating database CRUD operations, scripting, and automation. Uses SQLite for storage and a Python CLI to manage employees and export daily reports.

**Files included**
- `employee_manager.py` — main Python script (CLI + interactive mode)
- `employee.db` — sample SQLite database (seeded)
- `employee_report.csv` — sample exported report
- `README_EMPLOYEE_PROJECT.md` — this file

**Quick start (Linux / macOS / WSL)**
1. Ensure you have Python 3.8+ installed.
2. Copy the files to your machine or download from the provided links.
3. Initialize the database (optional, already seeded here):
   ```bash
   python3 employee_manager.py init
   ```
4. Seed sample data:
   ```bash
   python3 employee_manager.py seed
   ```
5. Add an employee:
   ```bash
   python3 employee_manager.py add --name "First Last" --role "Engineer" --dept "IT" --salary 45000
   ```
6. View employees:
   ```bash
   python3 employee_manager.py view
   ```
7. Export report (CSV):
   ```bash
   python3 employee_manager.py export --outfile employee_report.csv
   ```

**Run interactive menu (locally)**
```bash
python3 employee_manager.py interactive
```

**Automate daily export with cron (Linux)**
Open crontab (`crontab -e`) and add a line like:
```
0 2 * * * /usr/bin/python3 /home/youruser/employee_manager.py export --outfile /home/youruser/employee_report_$(date +\%F).csv
```
This runs every day at 02:00 and saves a dated CSV.

**Windows Task Scheduler**
Create a task that runs `python.exe` with arguments like:
```
C:\path\to\employee_manager.py export --outfile C:\path\to\employee_report.csv
```

**Resume lines (examples)**
- *Built an automated employee management system with Python and SQLite supporting CRUD operations and scheduled CSV reports.*
- *Implemented CLI tool for employee administration and automated daily export for reporting.*

**Next steps / Extensions (if you have more time)**
- Add a Flask web UI and host on a small VM or free tier cloud instance.
- Add authentication for the interactive/web UI.
- Replace SQLite with MySQL/Postgres and show backup scripts.
- Containerize with Docker and provide a `docker-compose.yml` setup.
