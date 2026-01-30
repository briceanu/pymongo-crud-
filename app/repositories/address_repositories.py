from app.interfaces.address_interfaces import AddressInterface
from dataclasses import dataclass
from app.db.db_connection import db
from fastapi import HTTPException, status
from app import user_schemas, address_schemas
from bson import ObjectId
import pymongo


@dataclass
class AddressRepository(AddressInterface):
    # user_data: user_schemas.UserSignUpSchemaIn | None = None
    address_data: address_schemas.AddressCreatedSchemaOut | None = None
    user_id: str | None = None
    # new_value_for_age: int | None = None

    async def create_address_interface(self) -> address_schemas.AddressCreatedSchemaOut:
        """
        Create a new address in the database for a specific user.

        This method takes the validated address data from `self.address_data`,
        converts the `user_id` from a string to a MongoDB `ObjectId`, and inserts
        the address document into the `addresses` collection. It returns a confirmation
        including the newly created address ID.

        ### Returns
        - **AddressCreatedSchemaOut**: An object containing:
            - **success**: str - Confirmation message indicating the address was saved
            - **address_id**: str - The MongoDB ObjectId of the newly created address

        ### Raises
        - **HTTPException (400 Bad Request)**: If there is an error inserting the
        address into the database (e.g., validation failure, missing fields, or
        database error).

        ### Example
        ```python
        {
            "success": "your address has been saved",
            "address_id": "65a8f2c9e4b01a12d9e8a123"
        }
        ```
        """
        try:
            address_dict = self.address_data.model_dump()
            address_dict["user_id"] = ObjectId(
                address_dict["user_id"]
            )  # <-- convert to ObjectId

            result = await db.addresses.insert_one(address_dict)

            return address_schemas.AddressCreatedSchemaOut(
                success="your address has been saved",
                address_id=str(result.inserted_id),
            )

        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Failed to create user: {str(e)}",
            )

    async def get_addresses_interface(self) -> list[address_schemas.AddressOut]:
        """
        Retrieve all addresses from the database.

        This method fetches all documents from the `addresses` collection,
        converts MongoDB `ObjectId` fields (`_id` and `user_id`) to strings,
        and returns a list of `AddressOut` Pydantic models.

        ### Returns
        - **List[AddressOut]**: A list of address objects, each containing:
            - **id**: str - The MongoDB ObjectId of the address as a string
            - **user_id**: str - The MongoDB ObjectId of the associated user as a string
            - **country**: str - Country name
            - **city**: str - City name
            - **street**: str - Street name
            - **number**: str | int - House/building number
            - **postal_code**: str - Postal code

        ### Raises
        - **HTTPException (400 Bad Request)**: If there is an error fetching
        addresses from the database.

        ### Example
        ```python
        [
            {
                "id": "65a8f2c9e4b01a12d9e8a123",
                "user_id": "65a8f2c9e4b01a12d9e8a122",
                "country": "Germany",
                "city": "Berlin",
                "street": "Alexanderplatz",
                "number": "12A",
                "postal_code": "10178"
            },
            ...
        ]
        ```
        """
        try:
            cursor = db.addresses.find({})
            addresses = []
            async for address in cursor:
                address["_id"] = str(address["_id"])
                address["user_id"] = str(address["user_id"])
                addresses.append(
                    address_schemas.AddressOut(
                        id=address["_id"],
                        user_id=address["user_id"],
                        country=address["country"],
                        city=address["city"],
                        street=address["street"],
                        number=address["number"],
                        postal_code=address["postal_code"],
                    )
                )
            return addresses

        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Failed to create user: {str(e)}",
            )

    async def get_user_addresses(self) -> list[address_schemas.AddressOut]:
        """
        Retrieve all addresses associated with a specific user.

        This method queries the `addresses` collection for all documents
        where the `user_id` matches the given user. MongoDB `ObjectId` fields
        (`_id` and `user_id`) are converted to strings before returning.

        ### Returns
        - **List[AddressOut]**: A list of addresses for the specified user, each containing:
            - **id**: str - The MongoDB ObjectId of the address as a string
            - **user_id**: str - The MongoDB ObjectId of the associated user as a string
            - **country**: str - Country name
            - **city**: str - City name
            - **street**: str - Street name
            - **number**: str | int - House/building number
            - **postal_code**: str - Postal code

        ### Raises
        - **HTTPException (400 Bad Request)**: If an error occurs while fetching
        the addresses from the database.

        ### Example
        ```python
        [
            {
                "id": "65a8f2c9e4b01a12d9e8a123",
                "user_id": "65a8f2c9e4b01a12d9e8a122",
                "country": "Germany",
                "city": "Berlin",
                "street": "Alexanderplatz",
                "number": "12A",
                "postal_code": "10178"
            },
            ...
        ]
        ```
        """
        addresses = []
        cursor = db.addresses.find({"user_id": ObjectId(self.user_id)})
        async for address in cursor:
            address["_id"] = str(address["_id"])
            address["user_id"] = str(address["user_id"])
            addresses.append(
                address_schemas.AddressOut(
                    id=str(address["_id"]),
                    user_id=str(address["user_id"]),
                    country=address["country"],
                    city=address["city"],
                    street=address["street"],
                    number=address["number"],
                    postal_code=address["postal_code"],
                )
            )

        return addresses

    async def get_user_data_and_addresses(self):
        """
        Retrieve a single user along with all their associated addresses.

        This method uses a MongoDB aggregation pipeline to:
        1. Match the user with the given `user_id`.
        2. Perform a `$lookup` to join the `addresses` collection on `user_id`.

        All MongoDB `ObjectId` fields (`_id` and `user_id`) are converted to strings
        for JSON serialization before returning.

        ### Returns
        - **List[dict]**: A list containing a single user dictionary with the following structure:
            - **_id**: str - User ID as a string
            - **username**: str - Username of the user
            - **email**: str - Email of the user
            - **age**: int - Age of the user
            - **addresses**: List[dict] - List of addresses associated with the user, each containing:
                - **_id**: str - Address ID
                - **user_id**: str - User ID reference
                - **country**: str - Country name
                - **city**: str - City name
                - **street**: str - Street name
                - **number**: str | int - House/building number
                - **postal_code**: str - Postal code

        ### Raises
        - **HTTPException (404 Not Found)**: If the user with the specified ID does not exist.
        - **HTTPException (500 Internal Server Error)**: If any other error occurs during
        the database query.

        ### Example
        ```python
        [
            {
                "_id": "65a8f2c9e4b01a12d9e8a122",
                "username": "teodor",
                "email": "teodor@example.com",
                "age": 28,
                "addresses": [
                    {
                        "_id": "65a8f2c9e4b01a12d9e8a123",
                        "user_id": "65a8f2c9e4b01a12d9e8a122",
                        "country": "Germany",
                        "city": "Berlin",
                        "street": "Alexanderplatz",
                        "number": "12A",
                        "postal_code": "10178"
                    },
                    ...
                ]
            }
        ]
        ```
        """
        pipeline = [
            {"$match": {"_id": ObjectId(self.user_id)}},
            {
                "$lookup": {
                    "from": "addresses",
                    "localField": "_id",
                    "foreignField": "user_id",
                    "as": "addresses",
                }
            },
        ]
        users = []
        cursor = await db.users.aggregate(pipeline)

        async for user in cursor:
            user["_id"] = str(user["_id"])

            for addr in user.get("addresses", []):
                addr["_id"] = str(addr["_id"])
                addr["user_id"] = str(addr["user_id"])

            users.append(user)

        return users

    # async def update_user_age(self) -> user_schemas.UpdateAgeSchemaOut:
    #     """
    #     Update a user's age in the database.

    #     This method updates the `age` field of a user identified by their
    #     MongoDB ObjectId. Only the age field is modified.

    #     Returns:
    #         UpdateAgeSchemaOut: A response object containing:
    #             - success (str): Confirmation message indicating the age was updated.

    #     Raises:
    #         HTTPException:
    #             - 400: If no user exists with the given ID.
    #             - 400: If the update operation fails.
    #     """
    #     result = await db.users.update_one(filter={'_id': ObjectId(self.user_id)}, update={
    #         '$set': {'age': self.new_value_for_age}})
    #     if not result.matched_count:
    #         raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
    #                             detail=f'Could not update age.')
    #     if result.matched_count == 1:
    #         return user_schemas.UpdateAgeSchemaOut(success='Your age has been updated')

    # async def delete_user(self) -> user_schemas.RemoveUserSchemaOut:
    #     """
    #     Delete a user from the MongoDB `users` collection.

    #     This method removes a single user identified by their MongoDB ObjectId.
    #     If no document matches the provided ID, an error is raised.

    #     Returns:
    #         RemoveUserSchemaOut: A response object containing:
    #             - success (str): Confirmation message indicating the user was deleted.

    #     Raises:
    #         HTTPException:
    #             - 400: If no user exists with the given ID.
    #             - 400: If the delete operation fails.
    #     """
    #     result = await db.users.delete_one(filter={'_id': ObjectId(self.user_id)})
    #     if not result.deleted_count:
    #         raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
    #                             detail=f'No user with the id {self.user_id} found.')
    #     if result.deleted_count == 1:
    #         return user_schemas.RemoveUserSchemaOut(success='Your account has been deleted.')

    # async def filter_users_interface(self) -> list[user_schemas.UserSchemaOut]:

    #     try:
    #         # cursor = db.users.find({})
    #         # cursor = db.users.find({'$and': [
    #         #     {'username': 'ion'},
    #         #     {'age': {'$gte': 35}}

    #         # ]})
    #         cursor = db.users.find({
    #             "username": {"$regex": "ion", "$options": "i"}
    #         })

    #         users = []
    #         async for user in cursor:
    #             user["_id"] = str(user["_id"])
    #             users.append(
    #                 user_schemas.UserSchemaOut(
    #                     id=user[str("_id")],
    #                     username=user["username"],
    #                     email=user["email"],
    #                     age=user["age"],
    #                 )
    #             )
    #         return users

    #     except Exception as e:
    #         raise HTTPException(
    #             status_code=status.HTTP_400_BAD_REQUEST,
    #             detail=f"Failed to create user: {str(e)}",
    #         )
