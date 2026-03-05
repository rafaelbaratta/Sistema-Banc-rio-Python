from datetime import date

from dateutil.relativedelta import relativedelta


class Validations:

    @staticmethod
    def cpf_valid(cpf: str) -> bool:
        if len(cpf) != 11:
            return False

        if not cpf.isdigit():
            return False

        if Validations.verify_digits_cpf(cpf, 10) != int(cpf[9]):
            return False

        if Validations.verify_digits_cpf(cpf, 11) != int(cpf[10]):
            return False

        return True

    @staticmethod
    def verify_digits_cpf(cpf: str, multiplier: int) -> int:
        acc = 0
        stop_digit = multiplier - 1
        for i, digit in enumerate(cpf):
            if i == stop_digit:
                break
            acc += int(digit) * multiplier
            multiplier -= 1

        acc %= 11

        if acc < 2:
            return 0
        else:
            return 11 - acc

    @staticmethod
    def cnpj_valid(cnpj: str) -> bool:
        if len(cnpj) != 14:
            return False

        if not cnpj.isalnum():
            return False

        cnpj = cnpj.upper()

        NOT_ALLOWED_CHARACTERS = [chr(x) for x in range(75, 91)]

        for character in cnpj:
            if character.isalpha() and character in NOT_ALLOWED_CHARACTERS:
                return False

        cnpj_numbers = []

        for digit in cnpj:
            if digit.isalpha():
                digit = ord(digit) - ord("A")
            else:
                digit = int(digit)

            cnpj_numbers.append(digit)

        if Validations.verify_digits_cnpj(cnpj_numbers, 12) != int(cnpj_numbers[12]):
            return False

        if Validations.verify_digits_cnpj(cnpj_numbers, 13) != int(cnpj_numbers[13]):
            return False

        return True

    @staticmethod
    def verify_digits_cnpj(cnpj: str, stop_digit: int) -> int:
        acc = 0
        if stop_digit == 12:
            multiplier = 5
        else:
            multiplier = 6

        for digit in cnpj[:stop_digit]:

            acc += digit * multiplier

            if multiplier == 2:
                multiplier = 9
            else:
                multiplier -= 1

        acc %= 11

        if acc < 2:
            return 0
        else:
            return 11 - acc

    @staticmethod
    def phone_valid(phone: str) -> bool:
        if len(phone) != 11 and len(phone) != 10:
            return False

        if not phone.isdigit():
            return False

        DDD = [
            "11",
            "12",
            "13",
            "14",
            "15",
            "16",
            "17",
            "18",
            "19",
            "21",
            "22",
            "24",
            "27",
            "28",
            "31",
            "32",
            "33",
            "34",
            "35",
            "37",
            "38",
            "41",
            "42",
            "43",
            "44",
            "45",
            "46",
            "47",
            "48",
            "49",
            "51",
            "53",
            "54",
            "55",
            "61",
            "62",
            "63",
            "64",
            "65",
            "66",
            "67",
            "68",
            "69",
            "71",
            "73",
            "74",
            "75",
            "77",
            "79",
            "81",
            "82",
            "83",
            "84",
            "85",
            "86",
            "87",
            "88",
            "89",
            "91",
            "92",
            "93",
            "94",
            "95",
            "96",
            "97",
            "98",
            "99",
        ]

        if phone[0:2] not in DDD:
            return False

        return True

    @staticmethod
    def state_valid(state: str) -> bool:
        STATES_ACRONYM = [
            "AC",
            "AL",
            "AM",
            "AP",
            "BA",
            "CE",
            "DF",
            "ES",
            "GO",
            "MA",
            "MT",
            "MS",
            "MG",
            "PA",
            "PB",
            "PE",
            "PR",
            "PI",
            "RJ",
            "RN",
            "RS",
            "RO",
            "RR",
            "SC",
            "SP",
            "SE",
            "TO",
        ]

        if state not in STATES_ACRONYM:
            return False

        return True

    @staticmethod
    def birth_date_valid(birth_date: date) -> bool:
        return relativedelta(date.today(), birth_date).years >= 18
