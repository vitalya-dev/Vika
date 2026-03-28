import os
import sys
import subprocess
from playwright.sync_api import sync_playwright

def create_and_process_card():
    # 1. Задаем адрес нашего локального сервера
    target_url = "http://localhost:8000/"
    
    # Пути для сохранения картинок (сохраняем в папку, откуда запущен скрипт)
    current_dir = os.path.dirname(os.path.abspath(__file__))
    temp_img = os.path.join(current_dir, "temp_card.png")
    final_img = os.path.join(current_dir, "final_card.png")

    print(f"Бро, запускаю браузер и перехожу на {target_url} ...")
    
    # 2. Делаем скриншот через Playwright
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        
        # Увеличиваем разрешение в 3 раза
        context = browser.new_context(device_scale_factor=3) 
        page = context.new_page()

        print("Загружаю визитку, шрифты и текстуру кожи...")
        page.goto(target_url)
        
        # Ждем полной загрузки сети
        page.wait_for_load_state("networkidle")

        print("Делаю скриншот узла...")
        card_element = page.locator(".card")
        card_element.screenshot(path=temp_img)
        
        browser.close()

    print("Скриншот готов! Передаю магию ImageMagick...")

    # 3. Формируем команду для ImageMagick
    command = [
        "magick", 
        temp_img, 
        "-fuzz", "15%", 
        "-transparent", "#00ff00", 
        final_img
    ]
    
    # 4. Запускаем вырезание фона и открываем результат
    try:
        subprocess.run(command, check=True)
        print("Успех, бро! Зеленый фон удален.")
        
        # Удаляем черновик с зелеными углами
        if os.path.exists(temp_img):
            os.remove(temp_img)
            
        print(f"🎉 Твоя идеальная визитка сохранена как: {final_img}")
        
        # Открываем готовую картинку
        print("Открываю картинку, чтобы ты заценил результат...")
        if sys.platform == "win32":
            os.startfile(final_img)
        elif sys.platform == "darwin":
            subprocess.run(["open", final_img])
        else:
            subprocess.run(["xdg-open", final_img])
            
    except FileNotFoundError:
        print("Ошибка: Система не видит команду 'magick'.")
    except subprocess.CalledProcessError:
        print("Ошибка: ImageMagick ругается на файл. Проверь команду.")

if __name__ == "__main__":
    create_and_process_card()