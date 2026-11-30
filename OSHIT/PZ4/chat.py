from ollama import chat
from time import perf_counter
from pathlib import Path

# Список локальних мовних моделей
models = ['gemma3:4b', 'qwen2.5vl:3b']

# Запитання для перевірки відповідей та розуміння контексту
questions = [
    'Поясни українською мовою, що таке фішинг та як від нього захиститися.',
    'Назви три ознаки такого повідомлення.'
]

# Послідовне тестування кожної моделі
for model in models:

    # Окрема історія діалогу для кожної моделі
    messages = []

    # Формування назви та шляху до файлу результатів
    filename = model.split(':')[0] + '_results.txt'
    path = Path(__file__).with_name(filename)

    # Створення або перезапис файлу результатів
    with open(path, 'w', encoding='utf-8') as file:
        file.write(f'Model: {model}\n')
        file.write('CHAT BOT\n\n')

        for question in questions:

            # Додавання запитання до історії діалогу
            messages.append({
                'role': 'user',
                'content': question
            })

            # Надсилання запиту та вимірювання часу відповіді
            start = perf_counter()
            response = chat(model, messages=messages)
            elapsed = perf_counter() - start

            # Отримання тексту відповіді моделі
            answer = response['message']['content']

            # Збереження відповіді в історії діалогу
            messages.append({
                'role': 'assistant',
                'content': answer
            })

            # Формування результату тестування
            result = (
                f'Model: {model}\n'
                f'Question: {question}\n'
                f'Answer: {answer}\n'
                f'Time: {elapsed:.2f} seconds\n\n'
            )

            # Виведення та збереження результату
            print(result)
            file.write(result)