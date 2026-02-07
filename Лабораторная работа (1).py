# TODO Написать 3 класса с документацией и аннотацией типов
from typing import Optional, List, Dict, Union
from datetime import datetime


class Person:
    """
    Класс для представления человека.

    Examples:
        >>> person = Person("Иван", 25, "ivan@example.com")
        >>> person.name
        'Иван'
        >>> person.get_info()
        'Иван, 25 лет'
        >>> person.is_adult()
        True
    """

    def __init__(self, name: str, age: int, email: Optional[str] = None) -> None:
        if age < 0:
            raise ValueError("Возраст не может быть отрицательным")

        self.name: str = name
        self.age: int = age
        self.email: Optional[str] = email

    def get_info(self) -> str:
        return f"{self.name}, {self.age} лет"

    def is_adult(self, adult_age: int = 18) -> bool:
        return self.age >= adult_age

    def update_email(self, new_email: str) -> None:
        self.email = new_email


class BankAccount:
    """
    Класс для представления банковского счета.

    Examples:
        >>> person = Person("Алиса", 30)
        >>> account = BankAccount("KZ123456789", person, 1000.0)
        >>> account.account_number
        'KZ123456789'
        >>> account.get_balance()
        'Баланс: 1000.0 KZT'
    """

    def __init__(self, account_number: str, owner: Person,
                 initial_balance: float = 0.0, currency: str = "KZT") -> None:
        self.account_number: str = account_number
        self.owner: Person = owner
        self.balance: float = initial_balance
        self.currency: str = currency
        self.transaction_history: List[Dict[str, Union[str, float, datetime]]] = []

        self._add_transaction("INITIAL", initial_balance)

    def deposit(self, amount: float) -> str:
        if amount <= 0:
            raise ValueError("Сумма для внесения должна быть положительной")

        self.balance += amount
        self._add_transaction("DEPOSIT", amount)
        return f"Внесено: {amount} {self.currency}. Новый баланс: {self.balance} {self.currency}"

    def withdraw(self, amount: float) -> str:
        if amount <= 0:
            return "Ошибка: Сумма для снятия должна быть положительной"

        if amount > self.balance:
            return "Ошибка: Недостаточно средств"

        self.balance -= amount
        self._add_transaction("WITHDRAW", -amount)
        return f"Снято: {amount} {self.currency}. Новый баланс: {self.balance} {self.currency}"

    def get_balance(self) -> str:
        return f"Баланс: {self.balance} {self.currency}"

    def _add_transaction(self, transaction_type: str, amount: float) -> None:
        transaction = {
            'type': transaction_type,
            'amount': amount,
            'balance_after': self.balance,
            'timestamp': datetime.now(),
            'currency': self.currency
        }
        self.transaction_history.append(transaction)


class Product:
    """
    Класс для представления товара в магазине.

    Examples:
        >>> product = Product(1, "Ноутбук", 150000.0, "Электроника")
        >>> product.name
        'Ноутбук'
        >>> product.get_price_with_discount()
        150000.0
    """

    def __init__(self, product_id: int, name: str, price: float,
                 category: str, in_stock: bool = True) -> None:
        if price < 0:
            raise ValueError("Цена не может быть отрицательной")

        self.id: int = product_id
        self.name: str = name
        self.price: float = price
        self.category: str = category
        self.in_stock: bool = in_stock
        self.discount: float = 0.0

    def apply_discount(self, discount_percent: float) -> str:
        if not 0 <= discount_percent <= 100:
            raise ValueError("Скидка должна быть в диапазоне от 0 до 100 процентов")

        self.discount = discount_percent
        discounted_price = self.get_price_with_discount()
        return f"Скидка {discount_percent}% применена. Новая цена: {discounted_price}"

    def get_price_with_discount(self) -> float:
        if self.discount == 0:
            return self.price

        discount_amount = self.price * (self.discount / 100)
        return round(self.price - discount_amount, 2)

    def update_stock_status(self, in_stock: bool) -> None:
        self.in_stock = in_stock

    def get_info(self) -> str:
        status = "в наличии" if self.in_stock else "нет в наличии"
        price_info = f"{self.get_price_with_discount()} KZT"

        if self.discount > 0:
            price_info += f" (скидка {self.discount}%, старая цена: {self.price} KZT)"

        return (f"Товар #{self.id}: {self.name}\n"
                f"Категория: {self.category}\n"
                f"Цена: {price_info}\n"
                f"Статус: {status}")

    if __name__ == "__main__":
        import doctest
        doctest.testmod(verbose=True)
