from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime

class StudentResponse(BaseModel):
    """
    Maps the raw DB tuple row → a typed Python object.
    Column order from your SELECT *:
      0=id, 1=name, 2=email, 3=roll_number, 4=department, 5=year, 6=created_at
    Wait — check models.py column order:
      id, name, email, roll_number, department, year, created_at
    """
    id: int
    name: str
    email: Optional[str] = None
    roll_number: str
    department: Optional[str] = None
    year: Optional[int] = None
    created_at: Optional[datetime] = None

    @classmethod
    def from_row(cls, row: tuple) -> "StudentResponse":
        """
        Converts a raw psycopg2 tuple into a StudentResponse."""
        return cls(
            id=row[0],
            name=row[1],
            email=row[2],
            roll_number=row[3],
            department=row[4],
            year=row[5],
            created_at=row[6] if len(row) > 6 else None,
        )

    class Config:
        from_attributes = True  


class StudentUpdateRequest(BaseModel):
    """
    Used for PATCH /students/{id}.
    Only send the fields you want to change — everything else stays as-is.
    """
    name: Optional[str] = Field(None, example="Rahul Sharma")
    email: Optional[EmailStr] = Field(None, example="rahul@example.com")
    department: Optional[str] = Field(None, example="Computer Science")
    year: Optional[int] = Field(None, ge=1, le=6, example=3)
