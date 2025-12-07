# app/schemas.py
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr

from app.models import EnquiryStatus, EnquiryType


# ---------- Product Schemas ----------

class ProductBase(BaseModel):
    name: str
    category: Optional[str] = None
    description: Optional[str] = None
    is_featured: bool = False
    is_active: bool = True


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    description: Optional[str] = None
    is_featured: Optional[bool] = None
    is_active: Optional[bool] = None


class ProductRead(ProductBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True


# ---------- Enquiry Schemas ----------

class EnquiryBase(BaseModel):
    name: str
    country: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    interested_products: Optional[str] = None
    message: Optional[str] = None
    enquiry_type: EnquiryType = EnquiryType.CONTACT


class EnquiryCreate(EnquiryBase):
    product_id: Optional[int] = None


class EnquiryRead(EnquiryBase):
    id: int
    status: EnquiryStatus
    created_at: datetime
    product_id: Optional[int] = None

    class Config:
        orm_mode = True


# ---------- User Schemas ----------

class UserBase(BaseModel):
    username: str


class UserCreate(UserBase):
    password: str


class UserRead(UserBase):
    id: int
    is_active: bool
    is_superuser: bool
    created_at: datetime

    class Config:
        orm_mode = True