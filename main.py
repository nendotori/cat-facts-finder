import requests

def main():
    url = "https://catfact.ninja/facts"

    # 1. Делаем первый запрос
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()

    # 2. Получаем общее количество фактов и параметры
    total = data["total"]
    per_page = data["per_page"]

    # 3. Вычисляем последнюю страницу
    last_page = (total + per_page - 1) // per_page

    # 4. Делаем запрос к последней странице
    last_page_response = requests.get(url, params={"page": last_page})
    last_page_response.raise_for_status()
    last_page_data = last_page_response.json()

    facts = [item["fact"] for item in last_page_data["data"]]

    # 5. Находим самый короткий факт
    shortest_fact = min(facts, key=len)

    print("Самый короткий факт с последней страницы:")
    print(shortest_fact)

if __name__ == "__main__":
    main()
