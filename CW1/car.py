"""Класс-элемент для АВЛ-дерева — автомобиль (Car).

Экземпляры Car хранятся в АВЛ-дереве, а ключом при добавлении выступает
СТОИМОСТЬ (price). Здесь же лежат вспомогательные методы сериализации
(to_dict / from_dict) для сохранения дерева в файл и демонстрационный
набор данных SAMPLE_CARS (минимум 10 автомобилей).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List


@dataclass
class Car:
    """Автомобиль.

    Поля (по условию задания):
    - brand         — марка;
    - vin           — VIN (уникальный идентификатор);
    - engine_volume — объём двигателя (литры);
    - price         — стоимость (КЛЮЧ для АВЛ-дерева);
    - avg_speed     — средняя скорость (км/ч).
    """

    brand: str
    vin: str
    engine_volume: float
    price: float
    avg_speed: float

    def to_dict(self) -> Dict[str, Any]:
        """Представить автомобиль как словарь — удобно для записи в JSON."""
        return {
            "brand": self.brand,
            "vin": self.vin,
            "engine_volume": self.engine_volume,
            "price": self.price,
            "avg_speed": self.avg_speed,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Car":
        """Восстановить автомобиль из словаря (обратная операция к to_dict)."""
        return cls(
            brand=data["brand"],
            vin=data["vin"],
            engine_volume=data["engine_volume"],
            price=data["price"],
            avg_speed=data["avg_speed"],
        )


# Демонстрационный набор из 12 автомобилей (>= 10 по условию).
# Стоимости специально идут вперемешку, чтобы дерево реально балансировалось.
SAMPLE_CARS: List[Car] = [
    Car("Toyota", "JT1AAAAA0A0000001", 2.0, 25_000.0, 180.0),
    Car("BMW", "WBA0BBBB0B0000002", 3.0, 55_000.0, 250.0),
    Car("Lada", "XTA0CCCC0C0000003", 1.6, 12_000.0, 150.0),
    Car("Audi", "WAU0DDDD0D0000004", 2.5, 48_000.0, 240.0),
    Car("Kia", "KNA0EEEE0E0000005", 1.8, 22_000.0, 190.0),
    Car("Mercedes", "WDD0FFFF0F0000006", 4.0, 75_000.0, 260.0),
    Car("Hyundai", "KMH0GGGG0G0000007", 2.0, 21_000.0, 185.0),
    Car("Ford", "1FA0HHHH0H0000008", 2.3, 33_000.0, 210.0),
    Car("Porsche", "WP00IIII0I0000009", 3.8, 120_000.0, 300.0),
    Car("Skoda", "TMB0JJJJ0J0000010", 1.4, 19_000.0, 175.0),
    Car("Nissan", "JN10KKKK0K0000011", 2.0, 27_000.0, 195.0),
    Car("Volvo", "YV10LLLL0L0000012", 2.0, 45_000.0, 230.0),
]
