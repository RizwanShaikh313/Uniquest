# UniQuest

A college-level opportunity platform where students can discover hackathons, internships, certifications, and free courses in one place—posted and verified by the college admin cell—so they never miss a deadline.

> **Note:** Global opportunities will be added later as a separate module.

## Tech Stack

- Python 3.13+
- Django 6.1.4
- SQLite (development; PostgreSQL later)
- HTML, CSS, Bootstrap (upcoming)
- Git & GitHub

## Project Structure

```text
uniquest/
├── config/          # Django project configuration (settings, urls, wsgi/asgi)
├── uniquest/        # Main app (models, admin, migrations)
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## How to Run After Cloning (Windows + VS Code)

1. **Clone the repository** and open it in VS Code:
   ```powershell
   git clone https://github.com/RizwanShaikh313/Uniquest.git
   cd Uniquest
   ```

2. **Create and activate a virtual environment** (in VS Code terminal, `Ctrl + ~`):
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
   *(If PowerShell blocks script activation, run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` once, then try again. You should see `(.venv)` at the start of your prompt.)*

3. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

4. **Apply database migrations:**
   ```powershell
   python manage.py migrate
   ```

5. **Create an admin (superuser) account:**
   ```powershell
   python manage.py createsuperuser
   ```

6. **Start the development server:**
   ```powershell
   python manage.py runserver
   ```

7. **Open the Django Admin panel:**  
   Visit [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/) and log in with your superuser account.

## Current Status

- [x] Project setup (`config` project, `uniquest` app, `.gitignore`, `requirements.txt`)
- [x] Models (`Opportunity`, `StudentProfile`, `SavedOpportunity`)
- [x] Django Admin registration with search and filters
- [x] Initial migrations
- [ ] Views, templates, and login pages (next)
