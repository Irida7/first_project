from dotenv import load_dotenv
import os

def print_author():
    load_dotenv()  # загружаем переменные из .env
    author = os.getenv('AUTHOR')  # получаем значение AUTHOR
    print(f"Автор проекта: {author}")

# Проверяем работу функции
print_author()
