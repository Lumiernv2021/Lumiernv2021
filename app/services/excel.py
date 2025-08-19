import pandas as pd
from io import BytesIO
from typing import List, Dict

def build_excel(ads: List[Dict], query: str, city_label: str) -> BytesIO:
    df = pd.DataFrame(ads)

    # Порядок и имена столбцов
    cols = ["title", "price", "city", "address", "contact", "url", "source"]
    for c in cols:
        if c not in df.columns:
            df[c] = ""
    df = df[cols].rename(columns={
        "title": "Название",
        "price": "Цена",
        "city": "Город",
        "address": "Адрес",
        "contact": "Контакт",
        "url": "Ссылка",
        "source": "Источник",
    })

    buf = BytesIO()
    with pd.ExcelWriter(buf, engine="openpyxl") as writer:
        # Основной лист
        df.to_excel(writer, index=False, sheet_name="Объявления")
        # Сводка (чтобы не затирать A1 на «Объявления»)
        meta = pd.DataFrame(
            {"Параметр": ["Запрос", "Город"], "Значение": [query, city_label]}
        )
        meta.to_excel(writer, index=False, sheet_name="Сводка")

    buf.seek(0)
    return buf
