from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    company_name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    company_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MailingLists(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadMailingLists(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Subscribers(BaseModel):
    list_id: Optional[Union[int, float]]=None
    email: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadSubscribers(BaseModel):
    list_id: Optional[Union[int, float]]=None
    email: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Campaigns(BaseModel):
    user_id: Optional[Union[int, float]]=None
    list_id: Optional[Union[int, float]]=None
    subject: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCampaigns(BaseModel):
    user_id: Optional[Union[int, float]]=None
    list_id: Optional[Union[int, float]]=None
    subject: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AnalyticsEvents(BaseModel):
    campaign_id: Optional[Union[int, float]]=None
    subscriber_id: Optional[Union[int, float]]=None
    event_type: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadAnalyticsEvents(BaseModel):
    campaign_id: Optional[Union[int, float]]=None
    subscriber_id: Optional[Union[int, float]]=None
    event_type: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostCampaigns(BaseModel):
    user_id: Optional[Union[int, float]]=None
    list_id: Optional[Union[int, float]]=None
    subject: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMailingListsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSubscribers(BaseModel):
    list_id: Optional[Union[int, float]]=None
    email: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCampaignsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    list_id: Optional[Union[int, float]]=None
    subject: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    company_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSubscribersId(BaseModel):
    id: Union[int, float] = Field(...)
    list_id: Optional[Union[int, float]]=None
    email: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAnalyticsEvents(BaseModel):
    campaign_id: Optional[Union[int, float]]=None
    subscriber_id: Optional[Union[int, float]]=None
    event_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAnalyticsEventsId(BaseModel):
    id: Union[int, float] = Field(...)
    campaign_id: Optional[Union[int, float]]=None
    subscriber_id: Optional[Union[int, float]]=None
    event_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    company_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMailingLists(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetCampaignsIdQueryParams(BaseModel):
    """Query parameter validation for get_campaigns_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMailingListsIdQueryParams(BaseModel):
    """Query parameter validation for get_mailing_lists_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSubscribersIdQueryParams(BaseModel):
    """Query parameter validation for delete_subscribers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCampaignsIdQueryParams(BaseModel):
    """Query parameter validation for delete_campaigns_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAnalyticsEventsIdQueryParams(BaseModel):
    """Query parameter validation for get_analytics_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAnalyticsEventsIdQueryParams(BaseModel):
    """Query parameter validation for delete_analytics_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSubscribersIdQueryParams(BaseModel):
    """Query parameter validation for get_subscribers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMailingListsIdQueryParams(BaseModel):
    """Query parameter validation for delete_mailing_lists_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
