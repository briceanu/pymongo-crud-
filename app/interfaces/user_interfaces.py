from abc import ABC, abstractmethod


class UserInterface(ABC):

    @abstractmethod
    def create_user_interface(self):
        pass

    @abstractmethod
    def get_users_interface(self):
        pass

    @abstractmethod
    def get_user_interface(self):
        pass

    @abstractmethod
    def update_user_age(self):
        pass

    @abstractmethod
    def delete_user(self):
        pass

    @abstractmethod
    def filter_users_interface(self):
        pass

    @abstractmethod
    def perform_transaction_interface(self):
        pass

    @abstractmethod
    def sum_of_age(self):
        pass
