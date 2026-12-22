# Keesha Mortgage Vault (KMV)

A Django-based Mortgage Management Platform developed as part of the BrainyBeam internship.

## About the Project

Keesha Mortgage Vault is a web-based mortgage advisory and management platform designed to help customers explore mortgage options, estimate affordability, request consultations, and securely manage financial documents.

The platform also provides administrative capabilities for managing customers, mortgage enquiries, consultations, and related operations.

## Project Objectives

- Provide an accessible mortgage advisory platform.
- Help customers explore available mortgage options.
- Calculate estimated mortgage affordability.
- Enable customers to request consultations.
- Support secure financial document uploads.
- Manage customer enquiries and leads.
- Provide an administrative dashboard.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| Django REST Framework | REST API development |
| SQLite | Development database |
| HTML5 | Webpage structure |
| CSS3 | Styling |
| JavaScript | Frontend interactions |
| Bootstrap | Responsive UI |

## Planned Modules

1. **Public Website** – Homepage and mortgage information.
2. **Customer Accounts** – Registration, login, and profile management.
3. **Mortgage Management** – Mortgage options and affordability calculator.
4. **Consultations** – Consultation requests and management.
5. **Documents** – Financial document uploads and management.
6. **Enquiries** – Customer enquiries and lead management.
7. **Dashboard** – Administrative management.

## Project Structure

```text
KeeshaMortgageVault/
│
├── KeeshaMortgageVault/
├── apps/
│   ├── public_site/
│   ├── accounts/
│   ├── mortgages/
│   ├── consultations/
│   ├── documents/
│   ├── enquiries/
│   └── dashboard/
│
├── templates/
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── media/
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/saumyashah-dev/KeeshaMortgageVault.git
cd KeeshaMortgageVault
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a reference.

Set your own Django secret key and development settings. Never commit the actual `.env` file.

### 6. Apply migrations

```bash
python manage.py migrate
```

### 7. Run the development server

```bash
python manage.py runserver
```

Open:

http://127.0.0.1:8000/

## Database

SQLite is currently used as the development database.

## Development Status

**Current Stage:** Initial Project Setup Completed

The project structure, Django applications, database configuration, initial public website, and GitHub repository have been established.

Additional modules and functionalities will be implemented progressively.

## Repository

GitHub: https://github.com/saumyashah-dev/KeeshaMortgageVault

---

Developed by **Saumya Shah**

BrainyBeam Internship Project
