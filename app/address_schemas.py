from pydantic import BaseModel, Field


class AddressCreatedSchemaOut(BaseModel):
    success: str
    address_id: str


class AddressSchemaIn(BaseModel):
    user_id: str = Field(..., description="Reference to the User ID")
    country: str = Field(...,
                         description="Country of the address", max_length=200)
    city: str = Field(..., description="City of the address", max_length=200)
    street: str = Field(...,
                        description="Street name of the address", max_length=200)
    number: str | int = Field(...,
                              description="House/building number", max_length=200)
    postal_code: str = Field(...,
                             description="Postal code of the address", max_length=200)


class AddressOut(BaseModel):
    id: str
    user_id: str
    country: str
    city: str
    street: str
    number: str | int
    postal_code: str


class UserWithAddressesOut(BaseModel):
    id: str
    username: str
    email: str
    age: int
    addresses: list[AddressOut] = []
