from enum import Enum


class UserEnum(str, Enum):

    user = 'user'
    admin = 'admin'


# admin accounts are created when a app is first deployed
