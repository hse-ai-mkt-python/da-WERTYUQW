"""
Задание 1. Топ и ранги.

Маркетинг просит рейтинги товаров для витрины. Вы пишете функции, которые строят
топы и считают места в рейтинге. Работаете с продажами в штуках:
- sales - форма (n_products,): sales[i] - продажи товара i;
- store_sales - продажи по магазинам, форма (n_stores, n_products).
"""

import numpy as np


def top_k(sales: np.ndarray, k: int) -> np.ndarray:
    """
    Найдите k самых продаваемых товаров и верните их индексы по убыванию продаж.
    При равных продажах раньше идёт меньший индекс. Если k больше числа товаров,
    верните индексы всех товаров.

    Пример:
        top_k(np.array([5, 9, 5, 1]), 2) -> [1, 0]
    """
    remaining = np.arange(len(sales))
    result = []
    count = min(k, len(sales))

    for i in range(count):
        position = np.argmax(sales[remaining])
        product_index = remaining[position]
        result.append(product_index)
        remaining = np.delete(remaining, position)

    return np.array(result, dtype=int)


def ranks(sales: np.ndarray) -> np.ndarray:
    """
    Посчитайте место каждого товара в рейтинге продаж: 1 - самый продаваемый.
    Товары с равными продажами делят одно место, следующее место пропускается
    (1, 2, 2, 4). Верните массив мест формы (n_products,).

    Пример:
        ranks(np.array([10, 30, 20, 30])) -> [4, 1, 3, 1]
    """
    result = np.zeros(len(sales), dtype=int)

    for i in range(len(sales)):
        better = np.sum(sales > sales[i])
        result[i] = better + 1

    return result


def top_k_per_row(store_sales: np.ndarray, k: int) -> np.ndarray:
    """
    Для каждого магазина найдите k самых продаваемых товаров. Верните их индексы
    по убыванию продаж, форма (n_stores, k). При равенстве раньше идёт меньший индекс.

    Пример:
        top_k_per_row(np.array([[1, 7, 7], [9, 0, 4]]), 2) -> [[1, 2], [0, 2]]
    """
    num_stores, num_products = store_sales.shape
    count = min(max(k, 0), num_products)
    result = np.zeros((num_stores, count), dtype=int)

    for i in range(num_stores):
        result[i] = top_k(store_sales[i], count)

    return result


if __name__ == "__main__":
    # Готовый код запуска - менять не нужно.
    sales = np.array([120, 340, 90, 340, 15, 200])
    print("Топ-3:", top_k(sales, 3))
    print("Места:", ranks(sales))
    store_sales = np.array([[5, 0, 12, 7], [3, 3, 1, 9]])
    print("Топ-2 по магазинам:\n", top_k_per_row(store_sales, 2))
