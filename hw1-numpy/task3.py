"""
Задание 3. Чистка чеков.

Вы пишете функции, которые считают метрики по чекам и не ломаются на грязных
данных. Работаете с массивом amounts - суммами заказов за месяц. Валидный чек -
положительное число. Кроме валидных, в выгрузке встречаются:
- np.nan - сумма не записалась;
- отрицательные числа - возвраты;
- 0 - тестовые заказы.
"""

import numpy as np


def average_check(amounts: np.ndarray) -> float:
    """
    Посчитайте средний чек по валидным заказам. Если валидных нет, верните 0.0.

    Пример:
        average_check(np.array([100.0, np.nan, -50.0, 0.0, 300.0])) -> 200.0
    """
    valid = amounts[amounts > 0]

    if len(valid) == 0:
        return 0.0

    return float(valid.mean())


def clip_outliers(amounts: np.ndarray, cap: float) -> np.ndarray:
    """
    Ограничьте выбросы сверху: верните массив, в котором значения больше cap
    заменены на cap, а остальные (включая NaN и отрицательные) остались как были.
    Исходный массив менять нельзя.

    Пример:
        clip_outliers(np.array([10.0, 5000.0, np.nan]), 1000.0) -> [10.0, 1000.0, nan]
    """
    return np.minimum(amounts, cap)


def top_share(amounts: np.ndarray, k: int) -> float:
    """
    Посчитайте, какую долю выручки дают k самых крупных валидных чеков: их сумму,
    делённую на сумму всех валидных чеков. Если валидных нет или k <= 0, верните 0.0.

    Пример:
        top_share(np.array([100.0, 300.0, np.nan, 600.0]), 1) -> 0.6
    """
    valid = amounts[amounts > 0]

    if len(valid) == 0 or k <= 0:
        return 0.0

    sorted_checks = np.sort(valid)
    largest = sorted_checks[-k:]
    return float(largest.sum() / valid.sum())


if __name__ == "__main__":
    # Готовый код запуска - менять не нужно.
    from pathlib import Path

    DATA = Path(__file__).parent / "data"
    amounts = np.loadtxt(DATA / "amounts.csv")
    print("Средний чек:", average_check(amounts))
    print("После обрезки, первые 10:", clip_outliers(amounts, 20_000)[:10])
    print("Доля топ-50 чеков:", top_share(amounts, 50))
