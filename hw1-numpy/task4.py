"""
Задание 4. Недельный отчёт по магазинам.

Вы готовите для сети магазинов еженедельный отчёт: как выручка распределяется
по дням недели, как меняется от недели к неделе и насколько сильно проседала.
Работаете с матрицей daily - дневной выручкой, форма (n_stores, n_days):
строка - магазин, столбец - день. Все магазины считаются за одни и те же дни.
"""

import numpy as np


def weekly_report(daily: np.ndarray, first_weekday: int) -> dict:
    """
    first_weekday - день недели первого столбца daily: 0 - понедельник, ..., 6 - воскресенье.

    Разложите выручку по календарным неделям с понедельника по воскресенье.
    Неполные недели в начале и в конце периода отбросьте. Гарантируется, что есть
    хотя бы одна полная неделя. Верните словарь:
        "weeks" - выручка по неделям, форма (n_stores, n_weeks, 7): элемент [s, w, d] -
            выручка магазина s в день недели d (0 - понедельник) недели w;
        "profile" - средняя выручка магазина в каждый день недели, форма (n_stores, 7);
        "best_weekday" - день недели с наибольшей средней выручкой, форма (n_stores,);
            при равенстве - меньший номер дня;
        "growth" - прирост недельной выручки к предыдущей неделе:
            (total[w] - total[w-1]) / total[w-1], форма (n_stores, n_weeks - 1);
            если total[w-1] == 0, на этом месте np.nan.

    Пример:
        daily = np.arange(16).reshape(1, 16)    # первый день - среда
        weekly_report(daily, 2)["weeks"] -> [[[5, 6, 7, 8, 9, 10, 11]]]
    """
    num_stores, num_days = daily.shape

    start = (7 - first_weekday) % 7
    num_weeks = (num_days - start) // 7
    end = start + num_weeks * 7

    weeks = daily[:, start:end].reshape(num_stores, num_weeks, 7)
    profile = weeks.mean(axis=1)
    best_weekday = profile.argmax(axis=1)

    totals = weeks.sum(axis=2)
    previous = totals[:, :-1]
    current = totals[:, 1:]

    growth = np.full(previous.shape, np.nan)
    valid = previous != 0
    growth[valid] = (current[valid] - previous[valid]) / previous[valid]

    return {
        "weeks": weeks,
        "profile": profile,
        "best_weekday": best_weekday,
        "growth": growth,
    }


def drawdown_report(daily: np.ndarray) -> dict:
    """
    Для каждого магазина найдите максимальную просадку выручки. Просадка в день t -
    насколько выручка в этот день ниже максимума за дни 0..t. Верните словарь
    массивов формы (n_stores,):
        "depth" - наибольшая просадка;
        "trough_day" - день, в который она достигнута (дно);
        "peak_day" - день максимума, от которого отсчитана эта просадка (пик);
        "relative" - depth в долях от выручки в день пика.
    При равенстве везде выбирайте более ранний день. Если просадки не было,
    depth = 0, relative = 0.0, peak_day = trough_day = 0.

    Пример:
        r = drawdown_report(np.array([[5, 8, 3, 9, 7], [1, 2, 3, 4, 5]]))
        r["depth"] -> [5, 0], r["peak_day"] -> [1, 0], r["trough_day"] -> [2, 0],
        r["relative"] -> [0.625, 0.0]
    """
    num_stores, num_days = daily.shape

    depth = np.zeros(num_stores, dtype=daily.dtype)
    peak_day = np.zeros(num_stores, dtype=int)
    trough_day = np.zeros(num_stores, dtype=int)
    relative = np.zeros(num_stores)

    for store in range(num_stores):
        peak = 0

        for day in range(1, num_days):
            if daily[store, day] > daily[store, peak]:
                peak = day

            drop = daily[store, peak] - daily[store, day]

            if drop > depth[store]:
                depth[store] = drop
                peak_day[store] = peak
                trough_day[store] = day
                relative[store] = drop / daily[store, peak]

    return {
        "depth": depth,
        "peak_day": peak_day,
        "trough_day": trough_day,
        "relative": relative,
    }


if __name__ == "__main__":
    # Готовый код запуска - менять не нужно.
    from pathlib import Path

    DATA = Path(__file__).parent / "data"
    daily = np.loadtxt(DATA / "stores_daily.csv", delimiter=",")
    report = weekly_report(daily, first_weekday=3)  # период начинается с четверга
    print("Недель:", report["weeks"].shape)
    print("Профиль недели магазина 0:", report["profile"][0].round())
    print("Лучший день недели:", report["best_weekday"])
    print("Прирост неделя к неделе, магазин 5:", report["growth"][5].round(3))
    drawdown = drawdown_report(daily)
    for key, value in drawdown.items():
        print(key, value.round(3))
