# Django School Management Application

A Django-based school-management project that models school data and provides dashboard, list, and detail pages for selected records. The application is designed to work with an existing relational database schema.

## Current Features
- Dashboard with counts for students, employees, and classes.
- Student list and detail views.
- Employee list and detail views.
- Class list and detail views.
- Django Admin registrations for school-related models.
- ORM model definitions mapped to existing database tables.

## Tech Stack
- Python
- Django
- Relational database configured in the local Django settings

## Application Flow
```mermaid
flowchart TD
 Browser --> URLs[URL routing]
 URLs --> Views[Class-based views]
 Views --> Models[Django ORM models]
 Models --> DB[(Existing school database)]
 Admin[Django Admin] --> Models
```

## Project Structure
```text
Django_SchoolApp/
└── SchoolApp/
    ├── manage.py
    ├── SchoolApp/
    └── pages/
        ├── admin.py
        ├── models.py
        ├── urls.py
        └── views.py
```

## Run Locally
1. Clone the repository and enter the Django project directory:
   ```bash
   git clone https://github.com/Abdalrahman7401/Django_SchoolApp.git
   cd Django_SchoolApp/SchoolApp
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   ```
3. Install Django and the database driver required by your local configuration. A dependency manifest should be added to make setup reproducible.
4. Configure the database connection locally and ensure the required tables exist.
5. Start the development server:
   ```bash
   python manage.py runserver
   ```
6. Visit http://127.0.0.1:8000/.

## Database Notes
Several models use `managed = False`, so Django does not manage those tables through migrations. The corresponding tables must already exist in the configured database.

Keep local database credentials and secret configuration out of version control. Use environment variables for any real deployment.

## Current Scope and Limitations
- Implemented views currently cover dashboard, list, and detail pages for students, employees, and classes.
- Admin registrations are provided for multiple school entities.
- Create, update, and delete workflows are not shown as implemented in the current views.
- A dependency manifest and reproducible database setup guide would make the project easier to run elsewhere.

## Possible Improvements
- Add a tested `requirements.txt`.
- Document the database engine, schema, and setup steps.
- Add automated tests for models, views, and URLs.
- Add create/update/delete workflows with validation and permissions.
- Improve configuration management for local and production environments.
