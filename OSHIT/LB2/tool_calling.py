from pathlib import Path
from ollama import chat
from datetime import datetime
import hashlib

# Вибір мовної моделі
MODEL = "qwen3:4b-instruct"

# Визначення шляху до робочої теки
WORKSPACE = Path(__file__).resolve().parent / "workspace"


def list_files() -> str:
    """Повертає список файлів у робочій теці."""
    files = [file.name for file in WORKSPACE.iterdir()
             if file.is_file()]

    return "\n".join(files)
def read_file(filename: str) -> str:
    """Читає вміст текстового файла за його назвою."""
    file_path = (WORKSPACE / filename).resolve()

    # Перевірка доступу до файла в межах робочої теки
    if file_path.parent != WORKSPACE.resolve():
        return "Помилка: доступ за межами робочої теки заборонено."

    # Перевірка існування файла
    if not file_path.is_file():
        return "Помилка: файл не знайдено."

    # Читання вмісту файла
    return file_path.read_text(encoding="utf-8")

def get_file_info(filename: str) -> str:
    """Отримує інформацію про файл за його назвою."""
    file_path = (WORKSPACE / filename).resolve()

    # Перевірка доступу до робочої теки
    if file_path.parent != WORKSPACE.resolve():
        return "Помилка: доступ за межами робочої теки заборонено."

    # Перевірка існування файла
    if not file_path.is_file():
        return "Помилка: файл не знайдено."

    # Отримання метаданих файла
    file_stat = file_path.stat()

    # Перетворення часу останньої модифікації
    modified = datetime.fromtimestamp(file_stat.st_mtime)

    return (
        f"Назва: {file_path.name}\n"
        f"Розширення: {file_path.suffix}\n"
        f"Розмір: {file_stat.st_size} байт\n"
        f"Дата модифікації: {modified:%d.%m.%Y %H:%M:%S}"
    )

def calculate_sha256(filename: str) -> str:
    """Обчислює контрольну суму SHA-256 файла за його назвою."""
    file_path = (WORKSPACE / filename).resolve()

    # Перевірка доступу до робочої теки
    if file_path.parent != WORKSPACE.resolve():
        return "Помилка: доступ за межами робочої теки заборонено."

    # Перевірка існування файла
    if not file_path.is_file():
        return "Помилка: файл не знайдено."

    # Читання файла у двійковому форматі
    file_data = file_path.read_bytes()

    # Обчислення контрольної суми SHA-256
    file_hash = hashlib.sha256(file_data).hexdigest()

    return file_hash

# Основний цикл програми
while True:
    prompt = input("\nВведіть запит: ").strip()

    # Завершення роботи програми
    if prompt.lower() == "exit":
        print("Роботу програми завершено.")
        break

    # Перевірка порожнього запиту
    if not prompt:
        continue

    # Формування історії повідомлень
    messages = [
        {
            "role": "system",
            "content": "Ти помічник для роботи з файлами. "
                       "Відповідай українською мовою. "
                       "Відповідай коротко та точно."
        },
        {
            "role": "user",
            "content": prompt
        }
    ]

    # Передавання запиту та інструментів моделі
    print("Аналіз запиту моделлю...")

    # Послідовна взаємодія моделі з інструментами
    for step in range(8):
        print(f"\nЕтап виконання: {step + 1}")

        # Передавання запиту та доступних інструментів
        response = chat(
            model=MODEL,
            messages=messages,
            tools=[
                list_files,
                read_file,
                get_file_info,
                calculate_sha256
            ],
            options={
                "temperature": 0.3,
                "num_predict": 1024
            }
        )

        # Збереження відповіді моделі
        messages.append(response.message)

        # Завершення, якщо інструменти більше не потрібні
        if not response.message.tool_calls:
            print("\nВідповідь моделі:")
            print(response.message.content)
            break

        # Виконання обраних інструментів
        for tool in response.message.tool_calls:
            print("Обраний інструмент:", tool.function.name)
            print("Аргументи:", tool.function.arguments)

            if tool.function.name == "list_files":
                result = list_files()

            elif tool.function.name == "read_file":
                result = read_file(**tool.function.arguments)

            elif tool.function.name == "get_file_info":
                result = get_file_info(**tool.function.arguments)

            elif tool.function.name == "calculate_sha256":
                result = calculate_sha256(**tool.function.arguments)

            else:
                result = "Невідомий інструмент."

            print("Результат виконання інструмента:")
            print(result)

            # Передавання результату моделі
            messages.append({
                "role": "tool",
                "tool_name": tool.function.name,
                "content": result
            })

    else:
        print("Досягнуто максимальну кількість етапів виконання.")