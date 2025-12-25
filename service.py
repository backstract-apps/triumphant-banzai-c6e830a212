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
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_pools(db: Session):

    query = db.query(models.Pools)

    pools_all = query.all()
    pools_all = (
        [new_data.to_dict() for new_data in pools_all] if pools_all else pools_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pools_all": pools_all},
    }
    return res


async def get_participants_id(db: Session, id: int):

    query = db.query(models.Participants)
    query = query.filter(and_(models.Participants.id == id))

    participants_one = query.first()

    participants_one = (
        (
            participants_one.to_dict()
            if hasattr(participants_one, "to_dict")
            else vars(participants_one)
        )
        if participants_one
        else participants_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"participants_one": participants_one},
    }
    return res


async def get_pools_id(db: Session, id: int):

    query = db.query(models.Pools)
    query = query.filter(and_(models.Pools.id == id))

    pools_one = query.first()

    pools_one = (
        (pools_one.to_dict() if hasattr(pools_one, "to_dict") else vars(pools_one))
        if pools_one
        else pools_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pools_one": pools_one},
    }
    return res


async def put_pools_id(db: Session, raw_data: schemas.PutPoolsId):
    id: int = raw_data.id
    code: str = raw_data.code
    name: str = raw_data.name
    is_assigned: int = raw_data.is_assigned
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Pools)
    query = query.filter(and_(models.Pools.id == id))
    pools_edited_record = query.first()

    if pools_edited_record:
        for key, value in {
            "id": id,
            "code": code,
            "name": name,
            "is_assigned": is_assigned,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(pools_edited_record, key, value)

        db.commit()

        # db.refresh(pools_edited_record)

        pools_edited_record = (
            pools_edited_record.to_dict()
            if hasattr(pools_edited_record, "to_dict")
            else vars(pools_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pools_edited_record": pools_edited_record},
    }
    return res


async def delete_pools_id(db: Session, id: int):

    query = db.query(models.Pools)
    query = query.filter(and_(models.Pools.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        pools_deleted = record_to_delete.to_dict()
    else:
        pools_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pools_deleted": pools_deleted},
    }
    return res


async def post_participants(db: Session, raw_data: schemas.PostParticipants):
    pool_id: int = raw_data.pool_id
    name: str = raw_data.name
    gift_preferences: str = raw_data.gift_preferences
    assigned_to_participant_id: int = raw_data.assigned_to_participant_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "pool_id": pool_id,
        "created_at_dt": created_at_dt,
        "gift_preferences": gift_preferences,
        "assigned_to_participant_id": assigned_to_participant_id,
    }
    new_participants = models.Participants(**record_to_be_added)
    db.add(new_participants)
    db.commit()
    # db.refresh(new_participants)
    participants_inserted_record = new_participants.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"participants_inserted_record": participants_inserted_record},
    }
    return res


async def put_participants_id(db: Session, raw_data: schemas.PutParticipantsId):
    id: int = raw_data.id
    pool_id: int = raw_data.pool_id
    name: str = raw_data.name
    gift_preferences: str = raw_data.gift_preferences
    assigned_to_participant_id: int = raw_data.assigned_to_participant_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Participants)
    query = query.filter(and_(models.Participants.id == id))
    participants_edited_record = query.first()

    if participants_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "pool_id": pool_id,
            "created_at_dt": created_at_dt,
            "gift_preferences": gift_preferences,
            "assigned_to_participant_id": assigned_to_participant_id,
        }.items():
            setattr(participants_edited_record, key, value)

        db.commit()

        # db.refresh(participants_edited_record)

        participants_edited_record = (
            participants_edited_record.to_dict()
            if hasattr(participants_edited_record, "to_dict")
            else vars(participants_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"participants_edited_record": participants_edited_record},
    }
    return res


async def delete_participants_id(db: Session, id: int):

    query = db.query(models.Participants)
    query = query.filter(and_(models.Participants.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        participants_deleted = record_to_delete.to_dict()
    else:
        participants_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"participants_deleted": participants_deleted},
    }
    return res


async def get_participants(db: Session):

    query = db.query(models.Participants)

    participants_all = query.all()
    participants_all = (
        [new_data.to_dict() for new_data in participants_all]
        if participants_all
        else participants_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"participants_all": participants_all},
    }
    return res


async def post_pools(db: Session, raw_data: schemas.PostPools):
    code: str = raw_data.code
    name: str = raw_data.name
    is_assigned: int = raw_data.is_assigned
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "code": code,
        "name": name,
        "is_assigned": is_assigned,
        "created_at_dt": created_at_dt,
    }
    new_pools = models.Pools(**record_to_be_added)
    db.add(new_pools)
    db.commit()
    # db.refresh(new_pools)
    pools_inserted_record = new_pools.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"pools_inserted_record": pools_inserted_record},
    }
    return res
