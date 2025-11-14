import qrcode
from PIL import Image
import os

def generate_qr_with_logo(data, logo_path=None, filename="qr_logo.png", box_size=10, border=4):
    # Создание QR-кода
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,  # Высокая коррекция для логотипа
        box_size=box_size,
        border=border,
    )
    qr.add_data(data)
    qr.make(fit=True)
    
    # Основное изображение
    img = qr.make_image(fill_color="black", back_color="white").convert('RGBA')
    
    if logo_path and os.path.exists(logo_path):
        try:
            logo = Image.open(logo_path).convert('RGBA')
            # Масштабируем логотип
            qr_width, qr_height = img.size
            logo_size = min(qr_width, qr_height) // 5
            logo = logo.resize((logo_size, logo_size), Image.Resampling.LANCZOS)
            
            # Вставляем по центру
            pos = ((qr_width - logo_size) // 2, (qr_height - logo_size) // 2)
            img.paste(logo, pos, logo)
        except Exception as e:
            print(f"Ошибка с логотипом: {e}")
    
    img.save(filename)
    return os.path.abspath(filename)

def main():
    print("Генератор QR-кодов с логотипом")
    data = input("Введите данные (URL, текст): ").strip()
    if not data:
        print("Данные обязательны.")
        return
    
    logo = input("Путь к логотипу (или Enter — без): ").strip()
    logo = logo if logo and os.path.exists(logo) else None
    
    filename = input("Имя файла (по умолчанию qr_logo.png): ").strip() or "qr_logo.png"
    
    try:
        saved = generate_qr_with_logo(data, logo, filename)
        print(f"QR-код сохранён: {saved}")
        print("Готов к сканированию!")
    except Exception as e:
        print(f"Ошибка: {e}")

if __name__ == "__main__":
    main()
