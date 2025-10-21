




from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import json


def parse_books(driver, page):
    url = f"https://litportal.ru/knigi_fentezi/page={page}"
    driver.get(url)

    dict_list = []
    try:
        book_list = WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.CLASS_NAME, "BookCardItem_bookCardItem__Wc_IL"))
        )

        for book in book_list:
            try:
                link = book.find_element(By.TAG_NAME, "a").get_attribute("href")
                driver.execute_script("window.open(arguments[0]);", link)
                driver.switch_to.window(driver.window_handles[-1])

                WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.CLASS_NAME, "BookInfo_bookInfo__T1Jdq"))
                )

                books = {}

                books["title"] = driver.find_element(By.CLASS_NAME, "BookInfo_bookInfo__title__sq7JD").text
                books["author"] = driver.find_element(
                    By.CSS_SELECTOR,
                    ".BookInfo_bookInfo__category__Mxnva .BookInfo_bookInfo__categoryLink__JsKwS"
                ).text
                books["description"] = driver.find_element(
                    By.CSS_SELECTOR,
                    ".BookInfo_bookInfo__row__RMd2d.BookInfo_bookInfo__row_desc__bSJFn"
                ).text

                try:
                    format_items = driver.find_elements(By.CLASS_NAME, "BookInfo_bookInfo__formatItem__xWCK0")
                    pdf_link = None
                    for item in format_items:
                        link = item.get_attribute("href")
                        data_download_link = item.get_attribute("data-download-link")
                        if "a4.pdf" in data_download_link:
                            break
                    books["pdf_link"] = link
                except:
                    books["pdf_link"] = None

                dict_list.append(books)

                driver.close()
                driver.switch_to.window(driver.window_handles[0])

            except Exception as e:
                print(f"Ошибка при парсинге карточки: {e}")
                driver.close()
                driver.switch_to.window(driver.window_handles[0])
                continue

    except Exception as e:
        print(f"Ошибка при загрузке страницы: {e}")

    return dict_list


def save_books():
    options = Options()
    options.add_argument("start-maximized")

    driver = webdriver.Chrome(options=options)

    all_books = []

    driver.quit()

    page = 1
    while page<=5:
        with open("books.json", "w", encoding="utf-8") as file:
            json.dump(all_books, file, indent=4, ensure_ascii=False)
        page+=1





save_books()