import pandas as pd
from io import BytesIO
from typing import List, Dict

def build_excel(ads: List[Dict], query: str, city_label: str) -> BytesIO:
    df = pd.DataFrame(ads)

    # Переупорядочим и переименуем колонки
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
        df.to_excel(writer, index=False, sheet_name="Объявления")   # <-- обязательно с отступом
        ws = writer.sheets["Объявления"]
        ws.cell(row=1, column=1).value = f"Запрос: {query} | Город: {city_label}"

    buf.seek(0)
    return buf
