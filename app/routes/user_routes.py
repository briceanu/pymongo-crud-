from typing import Annotated
from app.services.user_services import UserService
from app.repositories.user_repositories import UserRepository
from fastapi import APIRouter, Body, HTTPException, Path, Query, status
from app import user_schemas


router = APIRouter(prefix="/v1")


@router.post(
    "/create-account",
    status_code=status.HTTP_201_CREATED,
    response_model=user_schemas.UserCreatedSchemaOut,
)
async def create_user_account(
    user_data: user_schemas.UserSignUpSchemaIn,
) -> user_schemas.UserCreatedSchemaOut:
    """
    Create a new user account in the database.

    Args:
        user_data (UserSignUpSchemaIn): The data required to create a user, including:
            - username: str - The user's username
            - email: EmailStr - The user's email address
            - password: str - The user's password
            - confirm_password: str - Confirmation of the password (must match password)
            - scopes: list[UserEnum] - Roles/scopes assigned to the user (e.g., 'user', 'admin')
            - age: int - The age of the user

    Returns:
        dict: A success message and the created user's ID, for example:
            {
                "success": "your account has been created",
                "user_id": "64a1b2c3d4e5f6a7b8c9d0e1"
            }

    Raises:
        HTTPException:
            - 400 Bad Request if user data is missing or invalid
            - 500 Internal Server Error if the creation fails for any other reason
    """
    try:
        repo = UserRepository(user_data=user_data)
        service = UserService(repo)
        return await service.create_user_service()

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"{str(e)}"
        )


@router.get(
    "/get-users",
    response_model=list[user_schemas.UserSchemaOut],
    status_code=status.HTTP_200_OK,
)
async def get_users() -> list[user_schemas.UserSchemaOut]:
    """
    Retrieve all users from the database.

    Returns:
        List[UserSchemaOut]: A list of users, each containing:
            - id: str - The user ID as a string
            - username: str - The username of the user
            - email: str - The email address of the user
            - age: int - The age of the user

    Raises:
        HTTPException:
            - 500 Internal Server Error if fetching users fails
    """
    try:
        repo = UserRepository()
        service = UserService(repo)
        return await service.get_all_users()

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"{str(e)}"
        )


@router.get(
    "/get-user/{user_id}",
    response_model=user_schemas.UserSchemaOut,
    status_code=status.HTTP_200_OK,
)
async def get_single_user(
    user_id: Annotated[str, Path()],
) -> user_schemas.UserSchemaOut:
    """
    Retrieve a single user by ID.

    This endpoint fetches a user from the database using the provided
    MongoDB ObjectId and returns the user details in a structured format.

    Args:
        user_id (str): The MongoDB ObjectId of the user to retrieve.

    Returns:
        UserSchemaOut: A user object containing:
            - id (str): The MongoDB ObjectId as a string
            - username (str): The user's username
            - email (str): The user's email address
            - age (int): The user's age

    Raises:
        HTTPException:
            - 404: If no user exists with the given ID.
            - 500: If an unexpected server error occurs.
    """
    try:
        repo = UserRepository(user_id=user_id)
        service = UserService(repo)
        return await service.get_single_user()
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"{str(e)}"
        )


@router.patch(
    "/update-user-age",
    response_model=user_schemas.UpdateAgeSchemaOut,
    status_code=status.HTTP_200_OK,
)
async def update_user_age(
    new_value_for_age: Annotated[int, Body(ge=18, le=70)],
    user_id: Annotated[str, Query()],
) -> user_schemas.UpdateAgeSchemaOut:
    """
    Update a user's age.

    This endpoint updates the `age` field of an existing user identified
    by their MongoDB ObjectId. Only the age field is modified.

    Args:
        user_id (str): The MongoDB ObjectId of the user to update.
        new_value_for_age (int): The new age value (must be between 18 and 70).

    Returns:
        UpdateAgeSchemaOut: A response object containing:
            - success (str): Confirmation message indicating the update result

    Raises:
        HTTPException:
            - 400: If the user ID format is invalid or the request is malformed.
            - 404: If no user is found with the given ID.
            - 500: If an unexpected server error occurs.
    """
    try:
        repo = UserRepository(
            new_value_for_age=new_value_for_age, user_id=user_id)
        service = UserService(repo)
        return await service.update_age()
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"{str(e)}"
        )


@router.delete(
    "/delete-user-account",
    response_model=user_schemas.RemoveUserSchemaOut,
    status_code=status.HTTP_200_OK,
)
async def delete_user_account(
    user_id: Annotated[str, Query()],
) -> user_schemas.RemoveUserSchemaOut:
    """
    Delete a user account by user ID.

    This endpoint deletes a user from the system using their MongoDB ObjectId.
    The request delegates the deletion logic to the service and repository layers.

    Query Parameters:
        user_id (str): The MongoDB ObjectId of the user to be deleted.

    Returns:
        RemoveUserSchemaOut: A response object containing:
            - success (str): Confirmation message indicating the account was deleted.

    Raises:
        HTTPException:
            - 400: If no user exists with the given ID.
            - 500: If an unexpected server error occurs.
    """

    try:
        repo = UserRepository(user_id=user_id)
        service = UserService(repo)
        return await service.remove_user()
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"{str(e)}"
        )


@router.get(
    "/filter-users",
    response_model=list[user_schemas.UserSchemaOut],
    status_code=status.HTTP_200_OK,
)
async def filter_users() -> list[user_schemas.UserSchemaOut]:
    """
    Retrieve all users from the system.

    This endpoint fetches all users from the MongoDB `users` collection.
    The request is handled asynchronously and delegates database access to
    the repository and service layers.

    Returns:
        list[UserSchemaOut]: A list of users, each containing:
            - id (str): The string representation of the MongoDB ObjectId
            - username (str): The user's username
            - email (str): The user's email address
            - age (int): The user's age

    Raises:
        HTTPException:
            - 500: If an unexpected server error occurs while fetching users.
    """
    try:
        repo = UserRepository()
        service = UserService(repo)
        return await service.fitler_users()

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"{str(e)}"
        )


@router.post(
    "/perform-transaction",
    response_model=user_schemas.TransactionOut,
    status_code=status.HTTP_200_OK,
)
async def perform_transaction(
) -> user_schemas.TransactionOut:
    """
    Perform a user transaction.

    This endpoint triggers a transaction operation via the `UserService`.
    It uses the `UserRepository` to access user data and returns the result
    of the transaction.

    Returns:
        TransactionOut: A Pydantic model containing the details of the transaction,
                        such as transaction ID, status, amount, and timestamp.

    Raises:
        HTTPException: If an internal error occurs during the transaction,
                       a 500 Internal Server Error is returned with the exception message.
    """
    try:
        repo = UserRepository()
        service = UserService(repo)
        return await service.perform_transaction()
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"{str(e)}"
        )
