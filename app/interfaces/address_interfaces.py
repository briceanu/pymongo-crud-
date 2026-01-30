from abc import ABC, abstractmethod


class AddressInterface(ABC):

    @abstractmethod
    def create_address_interface(self):
        pass

    @abstractmethod
    def get_addresses_interface(self):
        pass

    @abstractmethod
    def get_user_addresses(self):
        pass
