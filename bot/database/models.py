from peewee import Model, IntegerField, CharField, DateTimeField
from datetime import datetime
from .db import db


class BaseModel(Model):
    class Meta:
        database = db


class CommandHistory(BaseModel):
    user_id = IntegerField()
    command = CharField()
    created_at = DateTimeField(default=datetime.utcnow)