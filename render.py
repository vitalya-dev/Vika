import os
from playwright.sync_api import sync_playwright

def create_card_screenshot():
    print("Бро, запускаю браузер в высоком разрешении...")
    
    with sync_playwright() as p:
        # Запускаем браузер
        browser = p.chromium.launch(headless=True)
        
        # --- ВОТ ОНА, МАГИЯ ВЫСОКОГО РАЗРЕШЕНИЯ ---
        # device_scale_factor=3 увеличит разрешение ровно в 3 раза. 
        # Карточка 800x500 сохранится в шикарном размере 2400x1500!
        # Можешь поставить 4, если нужна прям гигантская картинка.
        context = browser.new_context(device_scale_factor=4) 
        
        # Создаем страницу в этом "прокачанном" контексте
        page = context.new_page()

        # Получаем полный путь к твоему index.html
        current_dir = os.path.dirname(os.path.abspath(__file__))
        file_url = f"file://{current_dir}/index.html"

        print(f"Открываю файл: {file_url}")
        page.goto(file_url)

        # Ждем, пока загрузятся крутые шрифты и текстура кожи
        page.wait_for_load_state("networkidle")

        print("Делаю кристально четкий скриншот...")
        card_element = page.locator(".card")

        # Сохраняем результат
        output_filename = "ready_card_hires.png"
        card_element.screenshot(path=output_filename)

        print(f"Готово! Скриншот высокого разрешения сохранен как {output_filename}")
        
        browser.close()

if __name__ == "__main__":
    create_card_screenshot()