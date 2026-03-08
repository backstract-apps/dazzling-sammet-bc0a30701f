from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    from fastapi import HTTPException

    # ISO format with timezone handling
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            pass
    # supported datetime formats
    formats_to_try = [
        "%Y-%m-%dT%H:%M:%S.%f",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d %H:%M:%S.%f",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d",
        "%d-%m-%YT%H:%M:%S",
        "%d-%m-%Y %H:%M:%S",
        "%d-%m-%Y",
    ]
    for fmt in formats_to_try:
        try:
            return datetime.strptime(date_string, fmt)
        except ValueError:
            continue

    raise HTTPException(
        status_code=422,
        detail=f"Improper format in datetime: {date_string}. Expected formats: ISO 8601, YYYY-MM-DD [HH:MM:SS[.ffffff]], or DD-MM-YYYY [HH:MM:SS]",
    )


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_campaigns_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Campaigns)
    query = query.filter(and_(models.Campaigns.id == id))

    campaigns_one = query.first()

    campaigns_one = (
        (
            campaigns_one.to_dict()
            if hasattr(campaigns_one, "to_dict")
            else vars(campaigns_one)
        )
        if campaigns_one
        else campaigns_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_one": campaigns_one},
    }
    return res


async def post_campaigns(
    request: Request,
    db: Session,
    raw_data: schemas.PostCampaigns,
):
    user_id: Union[int, float] = raw_data.user_id
    list_id: Union[int, float] = raw_data.list_id
    subject: str = raw_data.subject
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "list_id": list_id,
        "subject": subject,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
    }
    new_campaigns = models.Campaigns(**record_to_be_added)
    db.add(new_campaigns)
    db.commit()
    # db.refresh(new_campaigns)
    campaigns_inserted_record = new_campaigns.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_inserted_record": campaigns_inserted_record},
    }
    return res


async def put_mailing_lists_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMailingListsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.MailingLists)
    query = query.filter(and_(models.MailingLists.id == id))
    mailing_lists_edited_record = query.first()

    if mailing_lists_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(mailing_lists_edited_record, key, value)

        db.commit()

        # db.refresh(mailing_lists_edited_record)

        mailing_lists_edited_record = (
            mailing_lists_edited_record.to_dict()
            if hasattr(mailing_lists_edited_record, "to_dict")
            else vars(mailing_lists_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mailing_lists_edited_record": mailing_lists_edited_record},
    }
    return res


async def get_mailing_lists(request: Request, db: Session):

    query = db.query(models.MailingLists)

    mailing_lists_all = query.all()
    mailing_lists_all = (
        [new_data.to_dict() for new_data in mailing_lists_all]
        if mailing_lists_all
        else mailing_lists_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mailing_lists_all": mailing_lists_all},
    }
    return res


async def post_subscribers(
    request: Request,
    db: Session,
    raw_data: schemas.PostSubscribers,
):
    list_id: Union[int, float] = raw_data.list_id
    email: str = raw_data.email
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "status": status,
        "list_id": list_id,
        "created_at_dt": created_at_dt,
    }
    new_subscribers = models.Subscribers(**record_to_be_added)
    db.add(new_subscribers)
    db.commit()
    # db.refresh(new_subscribers)
    subscribers_inserted_record = new_subscribers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscribers_inserted_record": subscribers_inserted_record},
    }
    return res


async def put_campaigns_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCampaignsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    list_id: Union[int, float] = raw_data.list_id
    subject: str = raw_data.subject
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Campaigns)
    query = query.filter(and_(models.Campaigns.id == id))
    campaigns_edited_record = query.first()

    if campaigns_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "list_id": list_id,
            "subject": subject,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(campaigns_edited_record, key, value)

        db.commit()

        # db.refresh(campaigns_edited_record)

        campaigns_edited_record = (
            campaigns_edited_record.to_dict()
            if hasattr(campaigns_edited_record, "to_dict")
            else vars(campaigns_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_edited_record": campaigns_edited_record},
    }
    return res


async def get_mailing_lists_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.MailingLists)
    query = query.filter(and_(models.MailingLists.id == id))

    mailing_lists_one = query.first()

    mailing_lists_one = (
        (
            mailing_lists_one.to_dict()
            if hasattr(mailing_lists_one, "to_dict")
            else vars(mailing_lists_one)
        )
        if mailing_lists_one
        else mailing_lists_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mailing_lists_one": mailing_lists_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    company_name: str = raw_data.company_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "company_name": company_name,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def get_campaigns(request: Request, db: Session):

    query = db.query(models.Campaigns)

    campaigns_all = query.all()
    campaigns_all = (
        [new_data.to_dict() for new_data in campaigns_all]
        if campaigns_all
        else campaigns_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_all": campaigns_all},
    }
    return res


async def put_subscribers_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSubscribersId,
):
    id: Union[int, float] = raw_data.id
    list_id: Union[int, float] = raw_data.list_id
    email: str = raw_data.email
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Subscribers)
    query = query.filter(and_(models.Subscribers.id == id))
    subscribers_edited_record = query.first()

    if subscribers_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "status": status,
            "list_id": list_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(subscribers_edited_record, key, value)

        db.commit()

        # db.refresh(subscribers_edited_record)

        subscribers_edited_record = (
            subscribers_edited_record.to_dict()
            if hasattr(subscribers_edited_record, "to_dict")
            else vars(subscribers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscribers_edited_record": subscribers_edited_record},
    }
    return res


async def delete_subscribers_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Subscribers)
    query = query.filter(and_(models.Subscribers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        subscribers_deleted = record_to_delete.to_dict()
    else:
        subscribers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscribers_deleted": subscribers_deleted},
    }
    return res


async def delete_campaigns_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Campaigns)
    query = query.filter(and_(models.Campaigns.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        campaigns_deleted = record_to_delete.to_dict()
    else:
        campaigns_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"campaigns_deleted": campaigns_deleted},
    }
    return res


async def get_analytics_events_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.AnalyticsEvents)
    query = query.filter(and_(models.AnalyticsEvents.id == id))

    analytics_events_one = query.first()

    analytics_events_one = (
        (
            analytics_events_one.to_dict()
            if hasattr(analytics_events_one, "to_dict")
            else vars(analytics_events_one)
        )
        if analytics_events_one
        else analytics_events_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analytics_events_one": analytics_events_one},
    }
    return res


async def post_analytics_events(
    request: Request,
    db: Session,
    raw_data: schemas.PostAnalyticsEvents,
):
    campaign_id: Union[int, float] = raw_data.campaign_id
    subscriber_id: Union[int, float] = raw_data.subscriber_id
    event_type: str = raw_data.event_type
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "event_type": event_type,
        "campaign_id": campaign_id,
        "created_at_dt": created_at_dt,
        "subscriber_id": subscriber_id,
    }
    new_analytics_events = models.AnalyticsEvents(**record_to_be_added)
    db.add(new_analytics_events)
    db.commit()
    # db.refresh(new_analytics_events)
    analytics_events_inserted_record = new_analytics_events.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analytics_events_inserted_record": analytics_events_inserted_record},
    }
    return res


async def put_analytics_events_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAnalyticsEventsId,
):
    id: Union[int, float] = raw_data.id
    campaign_id: Union[int, float] = raw_data.campaign_id
    subscriber_id: Union[int, float] = raw_data.subscriber_id
    event_type: str = raw_data.event_type
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.AnalyticsEvents)
    query = query.filter(and_(models.AnalyticsEvents.id == id))
    analytics_events_edited_record = query.first()

    if analytics_events_edited_record:
        for key, value in {
            "id": id,
            "event_type": event_type,
            "campaign_id": campaign_id,
            "created_at_dt": created_at_dt,
            "subscriber_id": subscriber_id,
        }.items():
            setattr(analytics_events_edited_record, key, value)

        db.commit()

        # db.refresh(analytics_events_edited_record)

        analytics_events_edited_record = (
            analytics_events_edited_record.to_dict()
            if hasattr(analytics_events_edited_record, "to_dict")
            else vars(analytics_events_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analytics_events_edited_record": analytics_events_edited_record},
    }
    return res


async def delete_analytics_events_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.AnalyticsEvents)
    query = query.filter(and_(models.AnalyticsEvents.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        analytics_events_deleted = record_to_delete.to_dict()
    else:
        analytics_events_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analytics_events_deleted": analytics_events_deleted},
    }
    return res


async def get_subscribers(request: Request, db: Session):

    query = db.query(models.Subscribers)

    subscribers_all = query.all()
    subscribers_all = (
        [new_data.to_dict() for new_data in subscribers_all]
        if subscribers_all
        else subscribers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscribers_all": subscribers_all},
    }
    return res


async def get_subscribers_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Subscribers)
    query = query.filter(and_(models.Subscribers.id == id))

    subscribers_one = query.first()

    subscribers_one = (
        (
            subscribers_one.to_dict()
            if hasattr(subscribers_one, "to_dict")
            else vars(subscribers_one)
        )
        if subscribers_one
        else subscribers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscribers_one": subscribers_one},
    }
    return res


async def get_analytics_events(request: Request, db: Session):

    query = db.query(models.AnalyticsEvents)

    analytics_events_all = query.all()
    analytics_events_all = (
        [new_data.to_dict() for new_data in analytics_events_all]
        if analytics_events_all
        else analytics_events_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analytics_events_all": analytics_events_all},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    company_name: str = raw_data.company_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "company_name": company_name,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def post_mailing_lists(
    request: Request,
    db: Session,
    raw_data: schemas.PostMailingLists,
):
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
    }
    new_mailing_lists = models.MailingLists(**record_to_be_added)
    db.add(new_mailing_lists)
    db.commit()
    # db.refresh(new_mailing_lists)
    mailing_lists_inserted_record = new_mailing_lists.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mailing_lists_inserted_record": mailing_lists_inserted_record},
    }
    return res


async def delete_mailing_lists_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.MailingLists)
    query = query.filter(and_(models.MailingLists.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        mailing_lists_deleted = record_to_delete.to_dict()
    else:
        mailing_lists_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mailing_lists_deleted": mailing_lists_deleted},
    }
    return res
