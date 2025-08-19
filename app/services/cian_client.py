from typing import List, Dict

def fetch_ads(city_code: str, query: str, limit: int = 50) -> List[Dict]:
    """
    Возвращает список словарей объявлений.
    Поля: title, price, url, city, address, contact, source
    """
    sample = []
    for i in range(1, min(limit, 50) + 1):
        sample.append({
            "title": f"{query} — услуга #{i}",
            "price": 1000 * i,
            "url": f"https://example.com/{city_code.lower()}/{i}",
            "city": city_code,
            "address": f"Улица Примерная, дом {i}",
            "contact": f"+7 (900) 000-00-{i:02d}",
            "source": "DEMO",
        })
    return sample
