from typing import Optional
from pydantic import BaseModel, EmailStr
from datetime import date, datetime
from .models import RoleChoices, PROPERTY_TYPE_CHOICES, CONDITION_CHOICES


class UserInputSchema(BaseModel):
    first_name: str
    last_name: str
    user_name: str
    email: EmailStr
    password: str
    avatar: Optional[str]
    phono_number: Optional[str]

class UserOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    user_name: str
    email: EmailStr
    avatar: Optional[str]
    phono_number: Optional[str]
    role: RoleChoices
    data_registered: date

class UserLoginSchema(BaseModel):
    user_name: str
    password: str


class CityInputSchema(BaseModel):
    city_name: str
    city_image: Optional[str]

class CityOutSchema(BaseModel):
    id: int
    city_name: str
    city_image: Optional[str]


class DistrictInputSchema(BaseModel):
    city_id: int
    name: str

class DistrictOutSchema(BaseModel):
    id: int
    city_id: int
    name: str


class PropertyInputSchema(BaseModel):
    title: str
    description: Optional[str]
    property_type: PROPERTY_TYPE_CHOICES
    region: Optional[str]
    city_id: int
    district_id: int
    address: Optional[str]
    price: int
    rooms: Optional[int]
    floor: Optional[int]
    total_floors: Optional[int]
    condition: CONDITION_CHOICES
    seller_id: int

class PropertyOutSchema(BaseModel):
    id: int
    title: str
    description: Optional[str]
    property_type: PROPERTY_TYPE_CHOICES
    region: Optional[str]
    city_id: int
    district_id: int
    address: Optional[str]
    price: int
    rooms: Optional[int]
    floor: Optional[int]
    total_floors: Optional[int]
    condition: CONDITION_CHOICES
    seller_id: int
    created_at: datetime
    updated_at: datetime


class PropertyImageInputSchema(BaseModel):
    property_id: int
    image: str

class PropertyImageOutSchema(BaseModel):
    id: int
    property_id: int
    image: str


class PropertyDocumentInputSchema(BaseModel):
    property_id: int
    document: Optional[str]
    name: str

class PropertyDocumentOutSchema(BaseModel):
    id: int
    property_id: int
    document: Optional[str]
    name: str


class ReviewInputSchema(BaseModel):
    property_id: int
    author_id: int
    seller_id: int
    rating: int
    comment: Optional[str]

class ReviewOutSchema(BaseModel):
    id: int
    property_id: int
    author_id: int
    seller_id: int
    rating: int
    comment: Optional[str]
    created_at: datetime


class HouseSchema(BaseModel):
    GrLivArea:int
    YearBuilt:int
    GarageCars:int
    TotalBsmtSF:int
    FullBath:int
    OverallQual:int
    Neighborhood:str

