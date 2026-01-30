from app.repositories.user_repositories import UserRepository


class UserService:
    def __init__(self, repository: UserRepository):
        self.repository = repository

    async def create_user_service(self):
        return await self.repository.create_user_interface()

    async def get_all_users(self):
        return await self.repository.get_users_interface()

    async def get_single_user(self):
        return await self.repository.get_user_interface()

    async def update_age(self):
        return await self.repository.update_user_age()

    async def remove_user(self):
        return await self.repository.delete_user()

    async def fitler_users(self):
        return await self.repository.filter_users_interface()

    async def perform_transaction(self):
        return await self.repository.perform_transaction_interface()

    async def sum_of_all_ages(self):
        return await self.repository.sum_of_age()
