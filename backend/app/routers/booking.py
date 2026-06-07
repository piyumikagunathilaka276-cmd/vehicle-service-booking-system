from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.booking import (
    BookingCreate,
    BookingUpdate,
    BookingResponse,
    BookingStatusUpdate,
)
from app.crud import booking as booking_crud


# Create a router for all booking-related API endpoints.
router = APIRouter(
    prefix="/bookings",
    tags=["Bookings"]
)


# Create a new booking.
@router.post("/", response_model=BookingResponse, status_code=status.HTTP_201_CREATED)
def create_booking(booking_data: BookingCreate, db: Session = Depends(get_db)):
    existing_reference = booking_crud.get_booking_by_reference(
        db, booking_data.booking_reference
    )

    if existing_reference:
        raise HTTPException(
            status_code=400,
            detail="Booking reference already exists"
        )

    existing_chassis = booking_crud.get_active_booking_by_chassis_number(
        db, booking_data.chassis_number
    )

    if existing_chassis:
        raise HTTPException(
            status_code=400,
            detail="Chassis number already exists in active bookings"
        )

    return booking_crud.create_booking(db, booking_data)


# Get all active bookings
@router.get("/", response_model=list[BookingResponse])
def get_active_bookings(db: Session = Depends(get_db)):
    return booking_crud.get_active_bookings(db)


# Get all archived bookings
@router.get("/archived", response_model=list[BookingResponse])
def get_archived_bookings(db: Session = Depends(get_db)):
    return booking_crud.get_archived_bookings(db)


# Search active bookings
@router.get("/search", response_model=list[BookingResponse])
def search_bookings(q: str, db: Session = Depends(get_db)):
    return booking_crud.search_bookings(db, q)


# Get details of one booking using booking ID
@router.get("/{booking_id}", response_model=BookingResponse)
def get_booking_details(booking_id: UUID, db: Session = Depends(get_db)):
    booking = booking_crud.get_booking_by_id(db, booking_id)

    if not booking:
        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    return booking


# Update an active booking
@router.put("/{booking_id}", response_model=BookingResponse)
def update_booking(
    booking_id: UUID,
    booking_data: BookingUpdate,
    db: Session = Depends(get_db)
):
    booking = booking_crud.get_active_booking_by_id(db, booking_id)

    if not booking:
        raise HTTPException(
            status_code=404,
            detail="Active booking not found"
        )

    return booking_crud.update_booking(db, booking, booking_data)


# Update only the booking status
@router.patch("/{booking_id}/status", response_model=BookingResponse)
def update_booking_status(
    booking_id: UUID,
    status_data: BookingStatusUpdate,
    db: Session = Depends(get_db)
):
    booking = booking_crud.get_active_booking_by_id(db, booking_id)

    if not booking:
        raise HTTPException(
            status_code=404,
            detail="Active booking not found"
        )

    update_data = BookingUpdate(booking_status=status_data.booking_status)
    return booking_crud.update_booking(db, booking, update_data)


# Archive a booking using soft delete
@router.patch("/{booking_id}/archive", response_model=BookingResponse)
def archive_booking(booking_id: UUID, db: Session = Depends(get_db)):
    booking = booking_crud.get_active_booking_by_id(db, booking_id)

    if not booking:
        raise HTTPException(
            status_code=404,
            detail="Active booking not found"
        )

    return booking_crud.archive_booking(db, booking)


# Restore an archived booking
@router.patch("/{booking_id}/restore", response_model=BookingResponse)
def restore_booking(booking_id: UUID, db: Session = Depends(get_db)):
    booking = booking_crud.get_booking_by_id(db, booking_id)

    if not booking:
        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    if not booking.is_deleted:
        raise HTTPException(
            status_code=400,
            detail="Booking is already active"
        )

    return booking_crud.restore_booking(db, booking)