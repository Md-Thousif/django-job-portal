# Django Job Portal

A full-stack Job Portal Web Application built using **Python, Django, HTML, CSS, JavaScript, and PostgreSQL**. The platform connects employers and job seekers, allowing employers to post jobs and manage applications while job seekers can search for jobs and apply with their resumes.

## 🚀 Live Demo

**Live Website:** https://django-job-portal-hkxf.onrender.com

**GitHub Repository:** https://github.com/Md-Thousif/django-job-portal

## ✨ Features

### 👨‍💼 Employer
- Employer registration and login.
- Create, update, and delete job postings.
- View jobs posted by the employer.
- View applicants for each job.
- Access applicants' uploaded resumes.
- Manage job applications.

### 👨‍💻 Job Seeker
- Job seeker registration and login.
- Create and update user profiles.
- Browse and search available jobs.
- Filter jobs by location and salary.
- Apply for jobs with resume uploads.
- Save jobs for later.
- Track application status.
- Receive job alerts and notifications.

### 🔐 Authentication & Security
- Custom Django User Model.
- Role-based access control for employers and job seekers.
- Login-required permissions.
- Password reset functionality.
- Protected employer and job seeker views.

### 📄 Additional Features
- Resume upload and download.
- Job pagination.
- Search and filtering.
- Database relationships using Django ORM.
- Cloud-based resume storage.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Backend framework |
| PostgreSQL | Database |
| HTML5 | Frontend structure |
| CSS3 | Styling |
| JavaScript | Frontend interactions |
| Neon | PostgreSQL database and object storage |
| AWS S3-compatible API | Resume storage integration |
| WhiteNoise | Static file serving |
| Gunicorn | WSGI server |
| Render | Application deployment |
| Git & GitHub | Version control |

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/Md-Thousif/django-job-portal.git
```

### 2. Navigate to the project directory

```bash
cd django-job-portal
```

### 3. Create a virtual environment

```bash
python -m venv env
```

### 4. Activate the virtual environment

Windows:

```bash
env\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file or configure the following variables in your environment:

```env
SECRET_KEY=your-secret-key
DEBUG=True
DATABASE_URL=your-database-url

AWS_ACCESS_KEY_ID=your-access-key
AWS_SECRET_ACCESS_KEY=your-secret-key
AWS_ENDPOINT_URL_S3=your-storage-endpoint
AWS_REGION=your-storage-region
AWS_STORAGE_BUCKET_NAME=your-bucket-name
```

Do not commit real credentials or secret keys to GitHub.

### 7. Run database migrations

```bash
python manage.py migrate
```

### 8. Start the development server

```bash
python manage.py runserver
```

Open:

http://127.0.0.1:8000/

## 📂 Project Structure

```text
django-job-portal/
│
├── accounts/
├── jobs/
├── jodportal/
├── templates/
├── static/
├── media/
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Building full-stack web applications using Django.
- Implementing authentication and role-based authorization.
- Designing relational database models.
- Handling file uploads and cloud object storage.
- Implementing search, filtering, and pagination.
- Working with Django ORM and database queries.
- Deploying applications using Render and PostgreSQL.

## 👨‍💻 Author

**Md. Thousif**

- GitHub: https://github.com/Md-Thousif
- Project: https://django-job-portal-hkxf.onrender.com

---

If you find this project useful, feel free to explore the repository and share your feedback.
