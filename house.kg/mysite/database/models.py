from .db import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Text, Boolean, Date, ForeignKey, DateTime, Enum
from datetime import date, datetime
from enum import Enum as PyEnum
from typing import List


class RoleChoices(str, PyEnum):
    admin = 'admin'
    seller = 'seller'
    buyer = 'buyer'


class PROPERTY_TYPE_CHOICES(str, PyEnum):
    apartment = 'apartment'
    house = 'house'
    land = 'land'
    commercial = 'commercial'


class CONDITION_CHOICES(str, PyEnum):
    new = 'new'
    good = 'good'
    needs_repair = 'needs_repair'


class UserProfile(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(30))
    last_name: Mapped[str] = mapped_column(String(50))
    user_name: Mapped[str] = mapped_column(String, unique=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    password: Mapped[str] = mapped_column(String)
    avatar: Mapped[str | None] = mapped_column(String, nullable=True)
    phono_number: Mapped[str | None] = mapped_column(String, nullable=True, unique=True)
    data_registered: Mapped[date] = mapped_column(Date, default=date.today)
    role: Mapped[RoleChoices] = mapped_column(Enum(RoleChoices), default=RoleChoices.buyer)

    seller: Mapped[List['Property']] = relationship(back_populates='seller', cascade='all,delete-orphan')
    author_review: Mapped[List['Review']] = relationship(back_populates='author', foreign_keys='Review.author_id', cascade='all,delete-orphan')
    seller_review: Mapped[List['Review']] = relationship(back_populates='seller_rev', foreign_keys='Review.seller_id', cascade='all,delete-orphan')
    user_token: Mapped[List['RefreshToken']] = relationship(back_populates='token_user', cascade='all,delete-orphan')


class City(Base):
    __tablename__ = 'city'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    city_name: Mapped[str] = mapped_column(String)
    city_image: Mapped[str | None] = mapped_column(String, nullable=True)
    city: Mapped[List['District']] = relationship(back_populates='city_dis', cascade='all,delete-orphan')
    city_prop: Mapped[List['Property']] = relationship(back_populates='city_property', cascade='all,delete-orphan')


class District(Base):
    __tablename__ = 'district'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    city_id: Mapped[int] = mapped_column(ForeignKey('city.id'))
    city_dis: Mapped[City] = relationship(back_populates='city')
    name: Mapped[str] = mapped_column(String(100))
    district: Mapped[List['Property']] = relationship(back_populates='district_property', cascade='all,delete-orphan')


class Property(Base):
    __tablename__ = 'property'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    property_type: Mapped[PROPERTY_TYPE_CHOICES] = mapped_column(Enum(PROPERTY_TYPE_CHOICES), default=PROPERTY_TYPE_CHOICES.apartment)
    region: Mapped[str | None] = mapped_column(String, nullable=True)
    city_id: Mapped[int] = mapped_column(ForeignKey('city.id'))
    city_property: Mapped[City] = relationship(back_populates='city_prop')
    district_id: Mapped[int] = mapped_column(ForeignKey('district.id'))
    district_property: Mapped[District] = relationship(back_populates='district')
    address: Mapped[str | None] = mapped_column(String, nullable=True)
    price: Mapped[int] = mapped_column(Integer)
    rooms: Mapped[int | None] = mapped_column(Integer, nullable=True)
    floor: Mapped[int | None] = mapped_column(Integer, nullable=True)
    total_floors: Mapped[int | None] = mapped_column(Integer, nullable=True)
    condition: Mapped[CONDITION_CHOICES] = mapped_column(Enum(CONDITION_CHOICES), default=CONDITION_CHOICES.needs_repair)
    seller_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    seller: Mapped[UserProfile] = relationship(back_populates='seller')
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    property_image: Mapped[List['PropertyImage']] = relationship(back_populates='property', cascade='all,delete-orphan')
    property_document: Mapped[List['PropertyDocument']] = relationship(back_populates='property_doc', cascade='all,delete-orphan')
    property_review: Mapped[List['Review']] = relationship(back_populates='property_rew', cascade='all,delete-orphan')


class PropertyImage(Base):
    __tablename__ = 'property_image'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    property_id: Mapped[int] = mapped_column(ForeignKey('property.id'))
    property: Mapped[Property] = relationship(back_populates='property_image')
    image: Mapped[str] = mapped_column(String)


class PropertyDocument(Base):
    __tablename__ = 'property_document'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    property_id: Mapped[int] = mapped_column(ForeignKey('property.id'))
    property_doc: Mapped[Property] = relationship(back_populates='property_document')
    document: Mapped[str | None] = mapped_column(String)
    name: Mapped[str] = mapped_column(String, nullable=True)


class Review(Base):
    __tablename__ = 'review'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    property_id: Mapped[int] = mapped_column(ForeignKey('property.id'))
    property_rew: Mapped[Property] = relationship(back_populates='property_review')
    author_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    author: Mapped[UserProfile] = relationship(back_populates='author_review', foreign_keys=[author_id])
    seller_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    seller_rev: Mapped[UserProfile] = relationship(back_populates='seller_review', foreign_keys=[seller_id])
    rating: Mapped[int] = mapped_column(Integer)
    comment: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class RefreshToken(Base):
    __tablename__ = 'refresh_token'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    token_user: Mapped[UserProfile] = relationship(back_populates='user_token')
    token: Mapped[str] = mapped_column(String)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)