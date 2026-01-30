from typing import Annotated
from app.services.address_services import AddressService
from app.repositories.address_repositories import AddressRepository
from fastapi import APIRouter, Body, HTTPException, Path, Query, status
from app import address_schemas

router = APIRouter(prefix="/v1")


@router.post(
    "/save-address",
    status_code=status.HTTP_201_CREATED,
    response_model=address_schemas.AddressCreatedSchemaOut,
)
async def create_user_address(
    address_data: address_schemas.AddressSchemaIn,
) -> address_schemas.AddressCreatedSchemaOut:
    """
    Create a new address for a user.

    This endpoint allows adding a new address linked to a specific user.
    The `user_id` field must correspond to an existing user in the system.
    All fields are validated according to the AddressSchemaIn model.

    ### Request Body
    - **user_id**: str - MongoDB ObjectId of the user to whom the address belongs
    - **country**: str - Country name (max length 200)
    - **city**: str - City name (max length 200)
    - **street**: str - Street name (max length 200)
    - **number**: str | int - House or building number
    - **postal_code**: str - Postal code (max length 200)

    ### Returns
    - **AddressCreatedSchemaOut**: A confirmation object containing:
        - **success**: str - Message confirming creation
        - **address_id**: str - The MongoDB ObjectId of the newly created address

    ### Responses
    - **201 Created**: Address successfully created.
    - **400 Bad Request**: Validation failed or required fields missing.
    - **500 Internal Server Error**: Unexpected error during address creation.

    ### Example Response
    ```json
    {
        "success": "Your address has been created",
        "address_id": "65a8f2c9e4b01a12d9e8a123"
    }
    ```
    """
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


@router.get(
    "/get-all-addresses",
    response_model=list[address_schemas.AddressOut],
    status_code=status.HTTP_200_OK,
)
async def get_all_addresses() -> list[address_schemas.AddressOut]:
    """
    Retrieve all addresses stored in the system.

    This endpoint returns a complete list of all address records
    available in the database, regardless of the associated user.
    Each address contains full location details including country,
    city, street, number, and postal code.

    ### Returns
    - **List[AddressOut]**: A list of all addresses in the system.

    ### Responses
    - **200 OK**: Addresses retrieved successfully.
    - **500 Internal Server Error**: Unexpected server-side error.

    ### Example Response
    ```json
    [
      {
        "id": "65a8f2c9e4b01a12d9e8a123",
        "user_id": "65a8f2c9e4b01a12d9e8a999",
        "country": "Germany",
        "city": "Berlin",
        "street": "Alexanderplatz",
        "number": "10A",
        "postal_code": "10178"
      }
    ]
    ```
    """
    try:
        repo = AddressRepository()
        service = AddressService(repo)
        return await service.get_all_addresses()

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"{str(e)}"
        )


@router.get(
    "/get-user-addresses",
    response_model=list[address_schemas.AddressOut],
    status_code=status.HTTP_200_OK,
)
async def get_single_user(
    user_id: Annotated[str, Query(description='the user_id when account was created')],
) -> list[address_schemas.AddressOut]:
    """
    Retrieve all addresses associated with a specific user.

    This endpoint fetches every address linked to the given `user_id`.
    The user ID must correspond to an existing user in the system.
    Each returned address includes full location details such as country,
    city, street, number, and postal code.

    ### Parameters
    - **user_id** (`str`): Unique identifier of the user whose addresses are requested.

    ### Returns
    - **List[AddressOut]**: A list of address objects associated with the user.

    ### Responses
    - **200 OK**: Addresses retrieved successfully.
    - **404 Not Found**: No addresses found for the given user ID.
    - **500 Internal Server Error**: Unexpected server-side error.

    ### Example
    ```json
    [
      {
        "id": "65a8f2c9e4b01a12d9e8a123",
        "user_id": "65a8f2c9e4b01a12d9e8a999",
        "country": "Germany",
        "city": "Berlin",
        "street": "Alexanderplatz",
        "number": "10A",
        "postal_code": "10178"
      }
    ]
    ```
    """
    try:
        repo = AddressRepository(user_id=user_id)
        service = AddressService(repo)
        return await service.get_all_user_addresses()
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"{str(e)}"
        )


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
