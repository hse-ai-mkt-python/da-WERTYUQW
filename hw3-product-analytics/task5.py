"""
Задание 5. Воронка.

Работаете с очищенным логом events (data/clean_events.csv).
"""

import pandas as pd


def funnel(events: pd.DataFrame, steps: list[str]) -> pd.DataFrame:
    """
    Постройте воронку по шагам steps - списку типов событий, например
    ["view_item", "add_to_cart", "checkout", "purchase"].

    Пользователь проходит первый шаг, если у него есть такое событие; время прохождения - первое
    такое событие. Следующий шаг он проходит, если прошёл предыдущий и у него есть событие этого
    шага не раньше, чем он прошёл предыдущий; время прохождения - первое такое событие.

    Верните DataFrame с индексом steps (в том же порядке) и столбцами:
        "users" - сколько пользователей прошли шаг (целое число);
        "conv_prev" - users / users предыдущего шага, у первого шага - 1.0;
        "conv_first" - users / users первого шага.
    Где делить на 0, - NaN.

    Пример: steps ["view_item", "purchase"]; a посмотрел товар и купил, b только посмотрел ->
    users 2, 1; conv_prev 1.0, 0.5; conv_first 1.0, 0.5.
    """
    counts = []
    previous_times = None

    for step in steps:
        step_events = events.loc[events["event"] == step]
        step_events = step_events.dropna(subset=["event_ts"])

        if previous_times is not None:
            previous_step = step_events["user_id"].map(previous_times)
            step_events = step_events.loc[step_events["event_ts"] >= previous_step]

        previous_times = step_events.groupby("user_id")["event_ts"].min()
        counts.append(len(previous_times))

    users = pd.Series(counts, index=steps, dtype=int)

    previous_users = users.shift(1).replace(0, float("nan"))
    conv_prev = users / previous_users
    conv_first = pd.Series(float("nan"), index=users.index)

    if not users.empty:
        conv_prev.iloc[0] = 1.0
        if users.iloc[0] > 0:
            conv_first = users / users.iloc[0]

    return pd.DataFrame({
        "users": users,
        "conv_prev": conv_prev,
        "conv_first": conv_first,
    })


if __name__ == "__main__":
    # Готовый код запуска - менять не нужно.
    from pathlib import Path

    events = pd.read_csv(
        Path(__file__).parent / "data" / "clean_events.csv",
        dtype={"user_id": "str"},
        parse_dates=["event_ts", "event_date"],
    )
    print(funnel(events, ["app_open", "view_item", "add_to_cart", "checkout", "purchase"]))
