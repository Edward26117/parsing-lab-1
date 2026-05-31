import requests
from bs4 import BeautifulSoup

def parse_omgtu_faculties():
    url = "https://omgtu.ru/general_information/faculties/"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, features="html.parser")

    faculty_list = soup.select_one("#pagecontent > ul")

    faculties = [li.get_text(strip=True) for li in faculty_list.find_all("li")]

    with open("faculties.txt", "w", encoding="utf-8") as f:
        for i, faculty in enumerate(faculties, 1):
            f.write(f"{i}. {faculty}\n")

    print(f"Сохранено {len(faculties)} факультетов в faculties.txt")

if __name__ == "__main__":
    parse_omgtu_faculties()
