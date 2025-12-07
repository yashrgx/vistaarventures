# app/models.py
from __future__ import annotations

from datetime import datetime
import enum
from typing import Optional

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Enum,
    ForeignKey,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import relationship

from app.database import Base


class EnquiryType(str, enum.Enum):
    CONTACT = "contact"
    QUOTE = "quote"


class EnquiryStatus(str, enum.Enum):
    NEW = "new"
    IN_PROGRESS = "in_progress"
    CLOSED = "closed"


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    category = Column(String(255), nullable=True, index=True)
    description = Column(Text, nullable=True)
    is_featured = Column(Boolean, nullable=False, default=False)
    is_active = Column(Boolean, nullable=False, default=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(
        DateTime,
        nullable=False,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )

    # Relationship to enquiries (optional, one product → many enquiries)
    enquiries = relationship(
        "Enquiry",
        back_populates="product",
        lazy="selectin",
    )


class Enquiry(Base):
    __tablename__ = "enquiries"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    country = Column(String(255), nullable=True)
    phone = Column(String(50), nullable=True)
    email = Column(String(255), nullable=True, index=True)
    interested_products = Column(String(255), nullable=True)
    message = Column(Text, nullable=True)

    enquiry_type = Column(
        Enum(EnquiryType),
        nullable=False,
        default=EnquiryType.CONTACT,
    )
    status = Column(
        Enum(EnquiryStatus),
        nullable=False,
        default=EnquiryStatus.NEW,
    )

    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)

    # Optional link to a specific product
    product_id = Column(Integer, ForeignKey("products.id"), nullable=True)
    product = relationship("Product", back_populates="enquiries")


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    is_active = Column(Boolean, nullable=False, default=True)
    is_superuser = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)