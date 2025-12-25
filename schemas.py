from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Pools(BaseModel):
    code: Optional[str]=None
    name: Optional[str]=None
    is_assigned: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadPools(BaseModel):
    code: Optional[str]=None
    name: Optional[str]=None
    is_assigned: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Participants(BaseModel):
    pool_id: Optional[int]=None
    name: Optional[str]=None
    gift_preferences: Optional[str]=None
    assigned_to_participant_id: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadParticipants(BaseModel):
    pool_id: Optional[int]=None
    name: Optional[str]=None
    gift_preferences: Optional[str]=None
    assigned_to_participant_id: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PutPoolsId(BaseModel):
    id: int = Field(...)
    code: Optional[str]=None
    name: Optional[str]=None
    is_assigned: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostParticipants(BaseModel):
    pool_id: Optional[int]=None
    name: Optional[str]=None
    gift_preferences: Optional[str]=None
    assigned_to_participant_id: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutParticipantsId(BaseModel):
    id: int = Field(...)
    pool_id: Optional[int]=None
    name: Optional[str]=None
    gift_preferences: Optional[str]=None
    assigned_to_participant_id: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPools(BaseModel):
    code: Optional[str]=None
    name: Optional[str]=None
    is_assigned: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetParticipantsIdQueryParams(BaseModel):
    """Query parameter validation for get_participants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPoolsIdQueryParams(BaseModel):
    """Query parameter validation for get_pools_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePoolsIdQueryParams(BaseModel):
    """Query parameter validation for delete_pools_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParticipantsIdQueryParams(BaseModel):
    """Query parameter validation for delete_participants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
