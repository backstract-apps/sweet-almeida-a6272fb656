from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class ConstructionGuides(BaseModel):
    title: str
    content: str
    phase: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadConstructionGuides(BaseModel):
    title: str
    content: str
    phase: str
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class LandListings(BaseModel):
    title: str
    description: Optional[str]=None
    locality: str
    city: str
    plot_size_sqft: int
    listing_price: float
    land_type: str
    owner_contact: Optional[str]=None
    images_url: Optional[str]=None
    is_available: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadLandListings(BaseModel):
    title: str
    description: Optional[str]=None
    locality: str
    city: str
    plot_size_sqft: int
    listing_price: float
    land_type: str
    owner_contact: Optional[str]=None
    images_url: Optional[str]=None
    is_available: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class LandRates(BaseModel):
    locality: str
    city: str
    state: str
    zone_type: str
    rate_per_sqft: float
    rate_per_sqmeter: float
    trend_data: Optional[str]=None
    last_updated_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadLandRates(BaseModel):
    locality: str
    city: str
    state: str
    zone_type: str
    rate_per_sqft: float
    rate_per_sqmeter: float
    trend_data: Optional[str]=None
    last_updated_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MaterialEstimates(BaseModel):
    user_id: Optional[Union[int, float]]=None
    construction_area_sqft: int
    building_type: str
    floors: Optional[Union[int, float]]=None
    estimated_cement_bags: Optional[Union[int, float]]=None
    estimated_bricks: Optional[Union[int, float]]=None
    estimated_steel_kg: Optional[float]=None
    estimated_sand_cft: Optional[float]=None
    estimated_aggregate_cft: Optional[float]=None
    total_estimated_cost: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadMaterialEstimates(BaseModel):
    user_id: Optional[Union[int, float]]=None
    construction_area_sqft: int
    building_type: str
    floors: Optional[Union[int, float]]=None
    estimated_cement_bags: Optional[Union[int, float]]=None
    estimated_bricks: Optional[Union[int, float]]=None
    estimated_steel_kg: Optional[float]=None
    estimated_sand_cft: Optional[float]=None
    estimated_aggregate_cft: Optional[float]=None
    total_estimated_cost: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    city: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    city: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserSavedListings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    land_listing_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadUserSavedListings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    land_listing_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    city: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    city: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLandRates(BaseModel):
    locality: str = Field(..., max_length=100)
    city: str = Field(..., max_length=50)
    state: str = Field(..., max_length=50)
    zone_type: str = Field(..., max_length=50)
    rate_per_sqft: Any = Field(...)
    rate_per_sqmeter: Any = Field(...)
    trend_data: Optional[str]=None
    last_updated_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLandRatesId(BaseModel):
    id: str = Field(..., max_length=100)
    locality: str = Field(..., max_length=100)
    city: str = Field(..., max_length=50)
    state: str = Field(..., max_length=50)
    zone_type: str = Field(..., max_length=50)
    rate_per_sqft: Any = Field(...)
    rate_per_sqmeter: Any = Field(...)
    trend_data: Optional[str]=None
    last_updated_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUserSavedListings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    land_listing_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserSavedListingsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    land_listing_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLandListings(BaseModel):
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    locality: str = Field(..., max_length=100)
    city: str = Field(..., max_length=50)
    plot_size_sqft: Union[int, float] = Field(...)
    listing_price: Any = Field(...)
    land_type: str = Field(..., max_length=50)
    owner_contact: Optional[str]=None
    images_url: Optional[str]=None
    is_available: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLandListingsId(BaseModel):
    id: str = Field(..., max_length=100)
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    locality: str = Field(..., max_length=100)
    city: str = Field(..., max_length=50)
    plot_size_sqft: Union[int, float] = Field(...)
    listing_price: Any = Field(...)
    land_type: str = Field(..., max_length=50)
    owner_contact: Optional[str]=None
    images_url: Optional[str]=None
    is_available: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostConstructionGuides(BaseModel):
    title: str = Field(..., max_length=255)
    content: str = Field(..., max_length=100)
    phase: str = Field(..., max_length=50)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutConstructionGuidesId(BaseModel):
    id: str = Field(..., max_length=100)
    title: str = Field(..., max_length=255)
    content: str = Field(..., max_length=100)
    phase: str = Field(..., max_length=50)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMaterialEstimates(BaseModel):
    user_id: Optional[Union[int, float]]=None
    construction_area_sqft: Union[int, float] = Field(...)
    building_type: str = Field(..., max_length=50)
    floors: Optional[Union[int, float]]=None
    estimated_cement_bags: Optional[Union[int, float]]=None
    estimated_bricks: Optional[Union[int, float]]=None
    estimated_steel_kg: Optional[Any]=None
    estimated_sand_cft: Optional[Any]=None
    estimated_aggregate_cft: Optional[Any]=None
    total_estimated_cost: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMaterialEstimatesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    construction_area_sqft: Union[int, float] = Field(...)
    building_type: str = Field(..., max_length=50)
    floors: Optional[Union[int, float]]=None
    estimated_cement_bags: Optional[Union[int, float]]=None
    estimated_bricks: Optional[Union[int, float]]=None
    estimated_steel_kg: Optional[Any]=None
    estimated_sand_cft: Optional[Any]=None
    estimated_aggregate_cft: Optional[Any]=None
    total_estimated_cost: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLandRatesIdQueryParams(BaseModel):
    """Query parameter validation for get_land_rates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLandListingsIdQueryParams(BaseModel):
    """Query parameter validation for get_land_listings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLandRatesIdQueryParams(BaseModel):
    """Query parameter validation for delete_land_rates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserSavedListingsIdQueryParams(BaseModel):
    """Query parameter validation for get_user_saved_listings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserSavedListingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_saved_listings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLandListingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_land_listings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetConstructionGuidesIdQueryParams(BaseModel):
    """Query parameter validation for get_construction_guides_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteConstructionGuidesIdQueryParams(BaseModel):
    """Query parameter validation for delete_construction_guides_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMaterialEstimatesIdQueryParams(BaseModel):
    """Query parameter validation for get_material_estimates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMaterialEstimatesIdQueryParams(BaseModel):
    """Query parameter validation for delete_material_estimates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
