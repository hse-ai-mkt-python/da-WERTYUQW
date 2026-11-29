"""
Задание 6. Рекомендации «похожим покупателям нравится».

Вы пишете простой рекомендательный алгоритм для интернет-магазина: найти
покупателей, похожих на данного, и предложить ему то, что покупали они.
Работаете с матрицей ratings - «пользователь × товар», форма (n_users, n_products):
ratings[u, i] - сколько раз пользователь u купил товар i. Строка - вектор
покупок пользователя.
"""

import numpy as np


def similarities(ratings: np.ndarray, user: int) -> np.ndarray:
    """
    Посчитайте косинусную близость вектора покупок пользователя user с вектором
    покупок каждого пользователя (включая самого user). Верните массив формы
    (n_users,). Если у одного из двух пользователей нет покупок, их близость - 0.
    """
    purchases = ratings.astype(float)
    target = purchases[user]
    target_norm = np.linalg.norm(target)
    result = np.zeros(len(purchases))

    if target_norm == 0:
        return result

    for i in range(len(purchases)):
        other = purchases[i]
        other_norm = np.linalg.norm(other)

        if other_norm != 0:
            dot_product = np.sum(target * other)
            result[i] = dot_product / (target_norm * other_norm)

    return result


def similar_users(ratings: np.ndarray, user: int, k: int) -> np.ndarray:
    """
    Найдите k пользователей, наиболее похожих на user по косинусной близости.
    Сам user не считается. Верните их индексы по убыванию близости; при равной
    близости раньше идёт меньший индекс. Если других пользователей меньше k,
    верните всех.
    """
    scores = similarities(ratings, user)
    order = np.argsort(-scores, kind="stable")
    other_users = order[order != user]

    return other_users[:max(k, 0)]


def recommend(ratings: np.ndarray, user: int, k_users: int, n_items: int) -> np.ndarray:
    """
    Порекомендуйте пользователю user товары:
        1. возьмите k_users самых похожих на него пользователей (как в similar_users);
        2. для каждого товара посчитайте оценку - сумму по этим пользователям
           величин «близость с user × сколько раз пользователь купил товар»;
        3. уберите товары, которые user уже покупал, и товары с нулевой оценкой;
        4. верните индексы не более n_items товаров с наибольшей оценкой по убыванию
           оценки; при равной оценке раньше идёт меньший индекс.

    Пример:
        ratings = np.array([[1, 0, 0, 0], [1, 1, 0, 0], [1, 0, 1, 1], [0, 0, 0, 5]])
        recommend(ratings, 0, 2, 2) -> [1, 2]
    """
    neighbors = similar_users(ratings, user, k_users)
    scores = similarities(ratings, user)
    item_scores = np.zeros(ratings.shape[1])

    for neighbor in neighbors:
        item_scores += scores[neighbor] * ratings[neighbor]

    available = (ratings[user] == 0) & (item_scores > 0)
    items = np.where(available)[0]

    order = np.argsort(-item_scores[items], kind="stable")
    ranked_items = items[order]

    return ranked_items[:max(n_items, 0)]


if __name__ == "__main__":
    # Готовый код запуска - менять не нужно.
    from pathlib import Path

    DATA = Path(__file__).parent / "data"
    ratings = np.loadtxt(DATA / "ratings.csv", delimiter=",", dtype=int)
    print("Близость с пользователем 0, первые 5:", similarities(ratings, 0)[:5].round(3))
    print("Похожие на пользователя 0:", similar_users(ratings, 0, 5))
    print("Рекомендации пользователю 0:", recommend(ratings, 0, k_users=10, n_items=5))
