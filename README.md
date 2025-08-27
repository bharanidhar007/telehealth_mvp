
Telehealth MVP - Full-stack (Django REST backend + React frontend)

What's included:
- backend/ : Django REST Framework API with basic models (User, DoctorProfile, Appointment) and simple auth.
- frontend/ : React app (created with Vite) with simple pages to list doctors, book an appointment, and a placeholder for video consult.
- docker-compose.yml and Dockerfiles (optional) to run services in containers.
- README with setup instructions and environment variables.

Notes:
- This MVP uses SQLite for simplicity.
- Video consult is a placeholder iframe (replace with Jitsi/Agora/Twilio integration and env vars).
- Fill in environment variables in backend/.env before running in production.

How to run (development):
1) Backend:
   cd backend
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py loaddata seed_data.json
   python manage.py runserver

2) Frontend:
   cd frontend
   npm install
   npm run dev

Downloadable zip included in this package.

