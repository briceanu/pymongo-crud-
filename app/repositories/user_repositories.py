from app.interfaces.user_interfaces import UserInterface
from dataclasses import dataclass
from app.db.db_connection import db
from fastapi import HTTPException, status
from app import user_schemas
from bson import ObjectId


@dataclass
class UserRepository(UserInterface):
    user_data: user_schemas.UserSignUpSchemaIn | None = None
    user_id: str | None = None
    new_value_for_age: int | None = None

    async def create_user_interface(self) -> user_schemas.UserCreatedSchemaOut:
        """
        Create a new user in the MongoDB `users` collection.

        This method takes the validated user data from `self.user_data`,
        excludes the `confirm_password` field, and inserts the document
        into the database. On success, it returns a `UserCreatedSchemaOut`
        instance containing a success message and the newly created user's ID.

        Returns:
            UserCreatedSchemaOut: An object containing:
                - success (str): Confirmation message
                - user_id (str): The MongoDB ObjectId of the newly created user

        Raises:
            HTTPException: If insertion into the database fails, an HTTP 400
                        error is raised with details of the failure.
        """
        try:
            user_dict = self.user_data.model_dump(exclude={"confirm_password"})

            result = await db.users.insert_one(user_dict)

            return user_schemas.UserCreatedSchemaOut(
                success="your account has been created", user_id=str(result.inserted_id)
            )

        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Failed to create user: {str(e)}",
            )

    async def get_users_interface(self) -> list[user_schemas.UserSchemaOut]:
        """
        Retrieve all users from the MongoDB `users` collection.

        This method queries the `users` collection asynchronously,
        converts MongoDB ObjectIds to strings, and returns a list
        of `UserSchemaOut` objects representing each user.

        Returns:
            list[UserSchemaOut]: A list of users with the following fields:
                - id (str): The string representation of the MongoDB ObjectId
                - username (str): The user's username
                - email (str): The user's email address
                - age (int): The user's age

        Raises:
            HTTPException: If the database query fails, an HTTP 400
                        error is raised with details of the failure.
        """

        try:
            cursor = db.users.find({})
            users = []
            async for user in cursor:
                user["_id"] = str(user["_id"])
                users.append(
                    user_schemas.UserSchemaOut(
                        id=user[str("_id")],
                        username=user["username"],
                        email=user["email"],
                        age=user["age"],
                    )
                )
            return users

        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Failed to create user: {str(e)}",
            )

    async def get_user_with_addresses(self):
        try:
            pipeline = [
                {
                    "$match": {
                        # collection to join
                        "_id": ObjectId(self.user_id)
                    }
                },
                {
                    "$lookup": {                    # only fields we need
                        "from": 'addresses',
                        'localField': '_id',
                        'foreignField': 'user_id',
                        'as': 'addresses'
                    }
                }
            ]

            # fetch results as a list
            users_list = await db.users.aggregate(pipeline).to_list(length=1)

            if not users_list:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"User with id {self.user_id} not found."
                )

            # take the first (and only) item
            user_with_addresses = users_list[0]

            # Convert ObjectIds to strings
            user_with_addresses["_id"] = str(user_with_addresses["_id"])
            for addr in user_with_addresses.get("addresses", []):
                addr["_id"] = str(addr["_id"])
                addr["user_id"] = str(addr["user_id"])

            return user_with_addresses

        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to fetch users with addresses: {str(e)}"
            )

    async def get_user_interface(self) -> user_schemas.UserSchemaOut:
        """
        Retrieve a single user from the MongoDB `users` collection by username.

        This method queries the `users` collection asynchronously for a user
        with the username "adw", converts the MongoDB ObjectId to a string,
        and returns a `UserSchemaOut` object representing the user.

        Returns:
            UserSchemaOut: A user object containing:
                - id (str): The string representation of the MongoDB ObjectId
                - username (str): The user's username
                - email (str): The user's email address
                - age (int): The user's age

        Raises:
            HTTPException:
                - If no user is found with the given username, raises an HTTP 400 error.
                - If any other database-related error occurs, raises an HTTP 400 error with details.
        """

        user = await db.users.find_one({"_id": ObjectId(self.user_id)})
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User not found with the id {self.user_id}"
            )
        user["_id"] = str(user["_id"])
        return user_schemas.UserSchemaOut(id=user['_id'], username=user['username'], email=user['email'],
                                          age=user['age'])

    async def update_user_age(self) -> user_schemas.UpdateAgeSchemaOut:
        """
        Update a user's age in the database.

        This method updates the `age` field of a user identified by their
        MongoDB ObjectId. Only the age field is modified.

        Returns:
            UpdateAgeSchemaOut: A response object containing:
                - success (str): Confirmation message indicating the age was updated.

        Raises:
            HTTPException:
                - 400: If no user exists with the given ID.
                - 400: If the update operation fails.
        """
        result = await db.users.update_one(filter={'_id': ObjectId(self.user_id)}, update={
            '$set': {'age': self.new_value_for_age}})
        if not result.matched_count:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                                detail=f'Could not update age.')
        if result.matched_count == 1:
            return user_schemas.UpdateAgeSchemaOut(success='Your age has been updated')

    async def delete_user(self) -> user_schemas.RemoveUserSchemaOut:
        """
        Delete a user from the MongoDB `users` collection.

        This method removes a single user identified by their MongoDB ObjectId.
        If no document matches the provided ID, an error is raised.

        Returns:
            RemoveUserSchemaOut: A response object containing:
                - success (str): Confirmation message indicating the user was deleted.

        Raises:
            HTTPException:
                - 400: If no user exists with the given ID.
                - 400: If the delete operation fails.
        """
        result = await db.users.delete_one(filter={'_id': ObjectId(self.user_id)})
        if not result.deleted_count:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                                detail=f'No user with the id {self.user_id} found.')
        if result.deleted_count == 1:
            return user_schemas.RemoveUserSchemaOut(success='Your account has been deleted.')

    async def filter_users_interface(self) -> list[user_schemas.UserSchemaOut]:

        try:
            # cursor = db.users.find({})
            # cursor = db.users.find({'$and': [
            #     {'username': 'ion'},
            #     {'age': {'$gte': 35}}

            # ]})
            cursor = db.users.find({
                "username": {"$regex": "ion", "$options": "i"}
            })

            users = []
            async for user in cursor:
                user["_id"] = str(user["_id"])
                users.append(
                    user_schemas.UserSchemaOut(
                        id=user[str("_id")],
                        username=user["username"],
                        email=user["email"],
                        age=user["age"],
                    )
                )
            return users

        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Failed to create user: {str(e)}",
            )
