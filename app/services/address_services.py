from app.repositories.address_repositories import AddressRepository


class AddressService:
    def __init__(self, repository: AddressRepository):
        self.repository = repository

    async def create_address_service(self):
        return await self.repository.create_address_interface()

    async def get_all_addresses(self):
        return await self.repository.get_addresses_interface()

    async def get_all_user_addresses(self):
        return await self.repository.get_user_addresses()

    # async def update_age(self):
    #     return await self.repository.update_user_age()

    # async def remove_user(self):
    #     return await self.repository.delete_user()

    # async def fitler_users(self):
    #     return await self.repository.filter_users_interface()
