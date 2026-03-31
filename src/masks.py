from typing import Union


def get_mask_card_number(number_card: Union[str]) -> Union[str]:
    """Маскирует номер карты, оставляя первые 6 и последние 4 цифры видимыми."""

    if len(number_card) < 10:
        raise ValueError("Номер карты должен содержать минимум 10 цифр.")
    masked = number_card[:6] + "*" * (len(number_card) - 10) + number_card[-4:]

    return " ".join(masked[i : i + 4] for i in range(0, len(masked), 4))


def get_mask_account(account_number: Union[str]) -> Union[str]:
    """Маскирует номер счёта, видны последние 4 цифры"""

    if len(account_number) < 4:
        raise ValueError("Номер счёта должен содержать минимум 4 цифры.")

    return f"**{account_number[-4:]}"
