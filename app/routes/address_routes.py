from typing import Annotated
from app.services.address_services import AddressService
from app.repositories.address_repositories import AddressRepository
from fastapi import APIRouter, Body, HTTPException, Path, Query, status
from app import address_schemas
from app.db.db_connection import db

router = APIRouter(prefix="/v1")


@router.post(
    "/save-address",
    status_code=status.HTTP_201_CREATED,
    # response_model=user_schemas.UserCreatedSchemaOut,
)
async def create_user_address(
    address_data: address_schemas.AddressSchemaIn,
    # ) -> user_schemas.UserCreatedSchemaOut:
):
    try:
        repo = AddressRepository(address_data=address_data)
        service = AddressService(repo)
        return await service.create_address_service()

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"{str(e)}"
        )


# @router.get(
#     "/get-users",
#     response_model=list[user_schemas.UserSchemaOut],
#     status_code=status.HTTP_200_OK,
# )
# async def get_users() -> list[user_schemas.UserSchemaOut]:
#     """
#     Retrieve all users from the database.

#     Returns:
#         List[UserSchemaOut]: A list of users, each containing:
#             - id: str - The user ID as a string
#             - username: str - The username of the user
#             - email: str - The email address of the user
#             - age: int - The age of the user

#     Raises:
#         HTTPException:
#             - 500 Internal Server Error if fetching users fails
#     """
#     try:
#         repo = UserRepository()
#         service = UserService(repo)
#         return await service.get_all_users()

#     except HTTPException:
#         raise
#     except Exception as e:
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"{str(e)}"
#         )


# @router.get(
#     "/get-user/{user_id}",
#     response_model=user_schemas.UserSchemaOut,
#     status_code=status.HTTP_200_OK,
# )
# async def get_single_user(
#     user_id: Annotated[str, Path()],
# ) -> user_schemas.UserSchemaOut:
#     """
#     Retrieve a single user by ID.

#     This endpoint fetches a user from the database using the provided
#     MongoDB ObjectId and returns the user details in a structured format.

#     Args:
#         user_id (str): The MongoDB ObjectId of the user to retrieve.

#     Returns:
#         UserSchemaOut: A user object containing:
#             - id (str): The MongoDB ObjectId as a string
#             - username (str): The user's username
#             - email (str): The user's email address
#             - age (int): The user's age

#     Raises:
#         HTTPException:
#             - 404: If no user exists with the given ID.
#             - 500: If an unexpected server error occurs.
#     """
#     try:
#         repo = UserRepository(user_id=user_id)
#         service = UserService(repo)
#         return await service.get_single_user()
#     except HTTPException:
#         raise
#     except Exception as e:
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"{str(e)}"
#         )


# @router.patch(
#     "/update-user-age",
#     response_model=user_schemas.UpdateAgeSchemaOut,
#     status_code=status.HTTP_200_OK,
# )
# async def get_single_user(
#     new_value_for_age: Annotated[int, Body(ge=18, le=70)],
#     user_id: Annotated[str, Query()],
# ) -> user_schemas.UpdateAgeSchemaOut:
#     """
#     Update a user's age.

#     This endpoint updates the `age` field of an existing user identified
#     by their MongoDB ObjectId. Only the age field is modified.

#     Args:
#         user_id (str): The MongoDB ObjectId of the user to update.
#         new_value_for_age (int): The new age value (must be between 18 and 70).

#     Returns:
#         UpdateAgeSchemaOut: A response object containing:
#             - success (str): Confirmation message indicating the update result

#     Raises:
#         HTTPException:
#             - 400: If the user ID format is invalid or the request is malformed.
#             - 404: If no user is found with the given ID.
#             - 500: If an unexpected server error occurs.
#     """
#     try:
#         repo = UserRepository(
#             new_value_for_age=new_value_for_age, user_id=user_id)
#         service = UserService(repo)
#         return await service.update_age()
#     except HTTPException:
#         raise
#     except Exception as e:
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"{str(e)}"
#         )


# @router.delete(
#     "/delete-user-account",
#     response_model=user_schemas.RemoveUserSchemaOut,
#     status_code=status.HTTP_200_OK,
# )
# async def delete_user_account(
#     user_id: Annotated[str, Query()],
# ) -> user_schemas.RemoveUserSchemaOut:
#     """
#     Delete a user account by user ID.

#     This endpoint deletes a user from the system using their MongoDB ObjectId.
#     The request delegates the deletion logic to the service and repository layers.

#     Query Parameters:
#         user_id (str): The MongoDB ObjectId of the user to be deleted.

#     Returns:
#         RemoveUserSchemaOut: A response object containing:
#             - success (str): Confirmation message indicating the account was deleted.

#     Raises:
#         HTTPException:
#             - 400: If no user exists with the given ID.
#             - 500: If an unexpected server error occurs.
#     """

#     try:
#         repo = UserRepository(user_id=user_id)
#         service = UserService(repo)
#         return await service.remove_user()
#     except HTTPException:
#         raise
#     except Exception as e:
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"{str(e)}"
#         )


# @router.get(
#     "/filter-users",
#     response_model=list[user_schemas.UserSchemaOut],
#     status_code=status.HTTP_200_OK,
# )
# async def filter_users() -> list[user_schemas.UserSchemaOut]:
#     """
#     Retrieve all users from the system.

#     This endpoint fetches all users from the MongoDB `users` collection.
#     The request is handled asynchronously and delegates database access to
#     the repository and service layers.

#     Returns:
#         list[UserSchemaOut]: A list of users, each containing:
#             - id (str): The string representation of the MongoDB ObjectId
#             - username (str): The user's username
#             - email (str): The user's email address
#             - age (int): The user's age

#     Raises:
#         HTTPException:
#             - 500: If an unexpected server error occurs while fetching users.
#     """
#     try:
#         repo = UserRepository()
#         service = UserService(repo)
#         return await service.fitler_users()

#     except HTTPException:
#         raise
#     except Exception as e:
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"{str(e)}"
#         )
