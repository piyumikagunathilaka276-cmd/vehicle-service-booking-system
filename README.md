# Vehicle Service Booking Management System

This is a full-stack vehicle service booking management system built for the Software Engineer Intern practical assessment.

The system allows staff members to create, view, search, update, archive, and restore vehicle service bookings.

## Tech Stack

### Backend
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- Pydantic

### Frontend
- React
- TypeScript
- Tailwind CSS
- Zustand
- Axios

## Completed Features

### Backend
- Create vehicle service booking
- View active bookings
- Search bookings
- View booking details
- Update booking details
- Update booking status
- Archive booking using soft delete
- Restore archived booking
- View archived bookings
- Pydantic validation
- Error handling
- Alembic database migration

### Frontend
- Create booking form
- Active bookings table
- Search bookings
- Archive booking button
- Zustand state management
- Tailwind CSS basic responsive UI

## Backend Setup

Go to the backend folder:

```bash
cd backend

Create and activate virtual environment:
python -m venv venv
.\venv\Scripts\Activate.ps1

Install dependencies:
pip install -r requirements.txt

Create a .env file inside the backend folder:
DATABASE_URL=postgresql://postgres:12345@localhost:5432/vehicle_booking_db

Run Alembic migration:
alembic upgrade head

Start backend server:
python -m uvicorn app.main:app --reload

Backend API documentation:
http://127.0.0.1:8000/docs


Frontend Setup

Go to the frontend folder:
cd frontend

Install dependencies:
npm install

Start frontend server:
npm run dev

Frontend URL:
http://localhost:5173/


API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /bookings/ | Create booking |
| GET | /bookings/  | Get active bookings |
| GET | /bookings/archived | Get archived bookings |
| GET | /bookings/search?q=value | Search bookings |
| PUT | /bookings/{booking_id}   | Update booking |
| PATCH | /bookings/{booking_id}/archive | Archive booking |
| PATCH | /bookings/{booking_id}/restore | Restore booking |

Soft Delete

Bookings are not permanently deleted.

When a booking is archived, the system updates:
is_deleted = true

Active booking APIs only return records where:
is_deleted = false


Notes

The frontend is kept simple and focused on the main required workflow.
The backend contains the main business logic, validation, database operations, migrations, search, update, and soft delete functionality.