class CustomerNotFound(Exception):
    pass


class CPFAlreadyExists(Exception):
    pass


class CNPJAlreadyExists(Exception):
    pass


class EmailAlreadyExists(Exception):
    pass


class PhoneAlreadyExists(Exception):
    pass


class AccountNotFound(Exception):
    pass


class NotEnoughMoney(Exception):
    pass


class LimitExceeded(Exception):
    pass


class InvalidTransfer(Exception):
    pass
