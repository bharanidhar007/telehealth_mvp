
Backend (Django REST) - quickstart:

cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata seed_data.json
python manage.py createsuperuser  # optional
python manage.py runserver
API:
GET /api/doctors/
POST /api/appointments/  (body: {"doctor":{"id":1},"datetime":"2025-08-27T15:00:00Z","notes":"..."})
