from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import json

def parse_books(page):
    options = Options()
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
    
    service = Service()
    driver = webdriver.Chrome(service=service, options=options)
    url = f"https://litportal.ru/knigi_fentezi/page={page}"
    driver.get(url)
    
    time.sleep(2)

    dict_list = []
    try:
        book_list = driver.find_elements(By.CLASS_NAME, "BookCardItem_bookCardItem__Wc_IL")
        for ind in range(len(book_list)):
            book_list = driver.find_elements(By.CLASS_NAME, "BookCardItem_bookCardItem__Wc_IL")
            book = book_list[ind]
            books = {}
            try:
                button = book.find_element(By.CLASS_NAME, "BookCardItem_bookCardItem__img__jClJI")
                button.click()
                
                WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.CLASS_NAME, "BookInfo_bookInfo__T1Jdq"))
                )

                time.sleep(0.5)

                # Парсинг обложки книги
                try:
                    cover_div = driver.find_element(By.CLASS_NAME, "BookInfo_bookInfo__imageWrap__nTMsH")
                    cover_img = cover_div.find_element(By.CLASS_NAME, "BookInfo_bookInfo__image__hrvh0")
                    cover_url = cover_img.get_attribute("src")
                    if cover_url and cover_url.startswith("/"):
                        cover_url = "https://litportal.ru" + cover_url
                    books["cover_url"] = cover_url
                except Exception:
                    books["cover_url"] = None

                inf = driver.find_element(By.CLASS_NAME, "BookInfo_bookInfo__desc__CTrI9")

                title_element = inf.find_element(By.CLASS_NAME, "BookInfo_bookInfo__title__sq7JD")
                title = title_element.text

                author_element = inf.find_element(By.CSS_SELECTOR, ".BookInfo_bookInfo__category__Mxnva .BookInfo_bookInfo__categoryLink__JsKwS")
                author = author_element.text

                # Парсинг года написания - исправленная версия
                try:
                    # Находим все блоки с метаданными
                    meta_blocks = inf.find_elements(By.CLASS_NAME, "BookInfo_bookInfo__category__Mxnva")
                    for block in meta_blocks:
                        # Проверяем, содержит ли блок текст "Год написания книги"
                        if "Год написания книги" in block.text:
                            # Берем элемент с текстом года
                            year_span = block.find_element(By.CLASS_NAME, "BookInfo_bookInfo__categoryTxt__6Kp4Z")
                            books["realese_year"] = year_span.text
                            break
                    else:
                        books["realese_year"] = "Не указан"
                except Exception:
                    books["realese_year"] = "Не указан"

                description_element = inf.find_element(By.CSS_SELECTOR, ".BookInfo_bookInfo__row__RMd2d.BookInfo_bookInfo__row_desc__bSJFn")
                description = description_element.text

                # Парсинг ссылки на PDF
                try:
                    format_items = inf.find_elements(By.CLASS_NAME, "BookInfo_bookInfo__formatItem__xWCK0")
                    pdf_link = None
                    for item in format_items:
                        if "a4.pdf" in item.text:
                            pdf_link = item.get_attribute("href")
                            break
                    books["pdf_link"] = pdf_link
                except Exception:
                    books["pdf_link"] = None

                books["title"] = title
                books["author"] = author
                books["description"] = description

                dict_list.append(books)

                driver.back()
                time.sleep(0.5)
                
            except Exception as e:
                print(f"Ошибка при парсинге карточки: {e}")
                continue
    
    except Exception as e:
        print(f"Ошибка при загрузке страницы: {e}")
    finally:
        driver.quit()
    
    return dict_list


def to_json(dict_list,page):
    with open(f"books/resources/book{page}.json","w",encoding="utf-8") as file:
        json.dump(dict_list, file, indent=4, ensure_ascii=False)

page = 1
while page<=5:
    books = s(page)
    to_json(books,page)
    page+=1