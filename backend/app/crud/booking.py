from uuid import UUID

from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.models.booking import Booking
from app.schemas.booking import BookingCreate, BookingUpdate


# Get all active bookings
def get_active_bookings(db: Session):
    return db.query(Booking).filter(Booking.is_deleted == False).order_by(Booking.created_at.desc()).all()


# Get all archived bookings
def get_archived_bookings(db: Session):
    return db.query(Booking).filter(Booking.is_deleted == True).order_by(Booking.created_at.desc()).all()


# Get one booking by its unique ID
def get_booking_by_id(db: Session, booking_id: UUID):
    return db.query(Booking).filter(Booking.id == booking_id).first()


# Get one active booking by ID
def get_active_booking_by_id(db: Session, booking_id: UUID):
    return db.query(Booking).filter(
        Booking.id == booking_id,
        Booking.is_deleted == False
    ).first()


# check duplicate booking references
def get_booking_by_reference(db: Session, booking_reference: str):
    return db.query(Booking).filter(
        Booking.booking_reference == booking_reference
    ).first()


# Find an active booking using chassis number
def get_active_booking_by_chassis_number(db: Session, chassis_number: str):
    return db.query(Booking).filter(
        Booking.chassis_number == chassis_number,
        Booking.is_deleted == False
    ).first()


# Create a new booking record in the database
def create_booking(db: Session, booking_data: BookingCreate):
    # Convert Pydantic schema data into a SQLAlchemy Booking object
    new_booking = Booking(**booking_data.model_dump())

    
    db.add(new_booking)

    db.commit()

    db.refresh(new_booking)

    return new_booking


# Update an existing booking
def update_booking(db: Session, booking: Booking, booking_data: BookingUpdate):
   
    # exclude_unset=True means only fields sent by the user will be included.
    update_data = booking_data.model_dump(exclude_unset=True)

    # Update each provided field in the booking object
    for field, value in update_data.items():
        setattr(booking, field, value)

    # Save updated data in the database
    db.commit()

    # Refresh the object with latest database values
    db.refresh(booking)

    return booking


# Archive a booking using soft delete.
def archive_booking(db: Session, booking: Booking):
    booking.is_deleted = True

    db.commit()
    db.refresh(booking)

    return booking


# Restore an archived booking.
def restore_booking(db: Session, booking: Booking):
    booking.is_deleted = False

    db.commit()
    db.refresh(booking)

    return booking


# Search active bookings.
def search_bookings(db: Session, search_text: str):
    search_value = f"%{search_text}%"

    return db.query(Booking).filter(
        Booking.is_deleted == False,
        or_(
            Booking.booking_reference.ilike(search_value),
            Booking.vehicle_registration_number.ilike(search_value),
            Booking.chassis_number.ilike(search_value),
            Booking.customer_name.ilike(search_value),
        )
    ).order_by(Booking.created_at.desc()).all()  