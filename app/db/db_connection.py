from pymongo import AsyncMongoClient
from pymongo.asynchronous.database import AsyncDatabase
from typing import TypedDict

MONGO_URI = "mongodb://admin:root@mongodb:27017/test-db?authSource=admin"

client = AsyncMongoClient(MONGO_URI)


# ---------- Type hints (ONLY for typing, not validation) ----------
class User(TypedDict):
    username: str
    email: str
    password: str
    scopes: list[str]
    age: int


db: AsyncDatabase = client["test_db"]


# ---------- Database-level schema validation ----------
async def create_users_collection():
    collections = await db.list_collection_names()

    # ---------- Create users collection ----------
    if "users" not in collections:
        await db.create_collection(
            "users",
            validator={
                "$jsonSchema": {
                    "bsonType": "object",
                    "required": ["username", "email", "password", "scopes", "age"],
                    "additionalProperties": False,
                    "properties": {
                        "_id": {},
                        "username": {
                            "bsonType": "string",
                            "minLength": 3,
                            "maxLength": 50,
                        },
                        "email": {
                            "bsonType": "string",
                            "pattern": "^.+@.+\\..+$",
                        },
                        "password": {
                            "bsonType": "string",
                            "minLength": 8,
                        },
                        "scopes": {
                            "bsonType": "array",
                            "items": {"bsonType": "string"},
                        },
                        "age": {
                            "bsonType": "int",
                            "minimum": 18,
                            "maximum": 70,
                        },
                    },
                }
            },
            validationLevel="strict",
            validationAction="error",
        )

        # unique indexes for users
        await db.users.create_index("username", unique=True)
        await db.users.create_index("email", unique=True)

    # ---------- Create addresses collection ----------
    if "addresses" not in collections:
        await db.create_collection(
            "addresses",
            validator={
                "$jsonSchema": {
                    "bsonType": "object",
                    "required": [
                        "user_id",
                        "country",
                        "city",
                        "street",
                        "number",
                        "postal_code",
                    ],
                    "additionalProperties": False,
                    "properties": {
                        "_id": {},
                        "user_id": {
                            "bsonType": "objectId",
                            "description": "Reference to users._id",
                        },
                        "country": {
                            "bsonType": "string",
                            "minLength": 2,
                            "maxLength": 200,
                        },
                        "city": {
                            "bsonType": "string",
                            "minLength": 2,
                            "maxLength": 200,
                        },
                        "street": {
                            "bsonType": "string",
                            "minLength": 2,
                            "maxLength": 200,
                        },
                        "number": {
                            "bsonType": ["string", "int"],
                        },
                        "postal_code": {
                            "bsonType": "string",
                            "minLength": 3,
                            "maxLength": 20,
                        },
                    },
                }
            },
            validationLevel="strict",
            validationAction="error",
        )

        # indexes for addresses
        await db.addresses.create_index("city")
        await db.addresses.create_index("postal_code")
