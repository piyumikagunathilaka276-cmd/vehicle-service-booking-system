import enum
import uuid

from sqlalchemy import Boolean, Column, DateTime, Enum, Integer, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func

from app.database import Base


# BookingStatus enum defines the fixed status values allowed for a booking
class BookingStatus(str, enum.Enum):
    PENDING = "PENDING"
    CONFIRMED = "CONFIRMED"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"

# Each object of this class represents one booking record
class Booking(Base):
    __tablename__ = "bookings"

    # UUID is used instead of normal integer ID for better uniqueness.
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    # Booking reference must be unique.
    booking_reference = Column(String(50), unique=True, nullable=False)

    # Customer details
    # These fields are required.
    customer_name = Column(String(255), nullable=False)
    customer_email = Column(String(255), nullable=False)
    customer_phone = Column(String(20), nullable=False)

    # Vehicle details
    # Chassis number is unique because one vehicle should not have duplicate active records
    vehicle_registration_number = Column(String(50), nullable=False)
    chassis_number = Column(String(100), unique=True, nullable=False)
    vehicle_make = Column(String(100), nullable=False)
    vehicle_model = Column(String(100), nullable=False)

    # Vehicle condition/details
    manufacturing_year = Column(Integer, nullable=False)
    mileage = Column(Integer, nullable=False)

    # Booking status and booking date
    booking_status = Column(Enum(BookingStatus), nullable=False, default=BookingStatus.PENDING)
    booking_date = Column(DateTime(timezone=True), nullable=False)

    # Optional remarks from staff/customer
    remarks = Column(Text, nullable=True)

    # Soft delete field
    is_deleted = Column(Boolean, default=False, nullable=False)

    # Timestamp fields
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)