from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, EmailStr, Field, field_validator
import re

from app.models.booking import BookingStatus


# BookingBase contains the common fields used for booking creation and response
class BookingBase(BaseModel):
    booking_reference: str = Field(..., max_length=50)
    customer_name: str = Field(..., max_length=255)
    customer_email: EmailStr
    customer_phone: str = Field(..., max_length=20)

    vehicle_registration_number: str = Field(..., max_length=50)
    chassis_number: str = Field(..., max_length=100)
    vehicle_make: str = Field(..., max_length=100)
    vehicle_model: str = Field(..., max_length=100)

    manufacturing_year: int
    mileage: int

    booking_status: BookingStatus = BookingStatus.PENDING
    booking_date: datetime
    remarks: str | None = None

    # Validate phone number.
    # Only numbers, spaces, +, -, and brackets are allowed
    @field_validator("customer_phone")
    @classmethod
    def validate_phone(cls, value):
        pattern = r"^[0-9+\-\s()]+$"
        if not re.match(pattern, value):
            raise ValueError("Phone number contains invalid characters")
        return value

    # Validate manufacturing year.
    @field_validator("manufacturing_year")
    @classmethod
    def validate_manufacturing_year(cls, value):
        current_year = datetime.now().year
        if value > current_year:
            raise ValueError("Manufacturing year cannot be greater than current year")
        return value

    # Validate mileage.
    @field_validator("mileage")
    @classmethod
    def validate_mileage(cls, value):
        if value < 0:
            raise ValueError("Mileage cannot be negative")
        return value


# BookingCreate is used when creating a new booking.
class BookingCreate(BookingBase):
    pass


# BookingUpdate is used when updating an existing booking
class BookingUpdate(BaseModel):
    booking_reference: str | None = Field(None, max_length=50)
    customer_name: str | None = Field(None, max_length=255)
    customer_email: EmailStr | None = None
    customer_phone: str | None = Field(None, max_length=20)

    vehicle_registration_number: str | None = Field(None, max_length=50)
    chassis_number: str | None = Field(None, max_length=100)
    vehicle_make: str | None = Field(None, max_length=100)
    vehicle_model: str | None = Field(None, max_length=100)

    manufacturing_year: int | None = None
    mileage: int | None = None

    booking_status: BookingStatus | None = None
    booking_date: datetime | None = None
    remarks: str | None = None

    # Validate phone number only if phone number is provided in update request
    @field_validator("customer_phone")
    @classmethod
    def validate_phone(cls, value):
        if value is None:
            return value

        pattern = r"^[0-9+\-\s()]+$"
        if not re.match(pattern, value):
            raise ValueError("Phone number contains invalid characters")
        return value

    # Validate manufacturing year only if it is provided in update request
    @field_validator("manufacturing_year")
    @classmethod
    def validate_manufacturing_year(cls, value):
        if value is None:
            return value

        current_year = datetime.now().year
        if value > current_year:
            raise ValueError("Manufacturing year cannot be greater than current year")
        return value

    # Validate mileage only if it is provided in update request
    @field_validator("mileage")
    @classmethod
    def validate_mileage(cls, value):
        if value is None:
            return value

        if value < 0:
            raise ValueError("Mileage cannot be negative")
        return value


class BookingStatusUpdate(BaseModel):
    booking_status: BookingStatus


# BookingResponse defines the data format returned by the API
class BookingResponse(BookingBase):
    id: UUID
    is_deleted: bool
    created_at: datetime
    updated_at: datetime

    # Allows Pydantic to convert SQLAlchemy model objects into response data
    model_config = {
        "from_attributes": True
    }