from abc import ABC, abstractmethod


class AddressInterface(ABC):

    @abstractmethod
    def create_address_interface(self):
        pass

    @abstractmethod
    def get_users_interface(self):
        pass

    # @abstractmethod
    # def get_user_interface(self):
    #     pass

    # @abstractmethod
    # def update_user_age(self):
    #     pass

    # @abstractmethod
    # def delete_user(self):
    #     pass

    # @abstractmethod
    # def filter_users_interface(slef):
    #     pass
