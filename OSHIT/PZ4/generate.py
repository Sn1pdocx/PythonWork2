from ollama import generate
from time import perf_counter
from pathlib import Path

# Список локальних мовних моделей
models = ['gemma3:4b', 'qwen2.5vl:3b']

# Однаковий промпт для порівняння моделей
prompt = (
    'Створи українською мовою коротку пам’ятку '
    'з п’яти правил кібербезпеки для працівників підприємства.'
)

# Послідовне тестування кожної моделі
for model in models:

    # Формування назви та шляху до файлу результатів
    filename = model.split(':')[0] + '_results.txt'
    path = Path(__file__).with_name(filename)

    # Генерація тексту та вимірювання часу виконання
    start = perf_counter()
    response = generate(model, prompt)
    elapsed = perf_counter() - start

    # Отримання згенерованого тексту
    answer = response['response']

    # Формування результату тестування
    result = (
        f'TEXT GENERATION\n'
        f'Model: {model}\n'
        f'Prompt: {prompt}\n'
        f'Answer: {answer}\n'
        f'Time: {elapsed:.2f} seconds\n\n'
    )

    # Виведення результату в консоль
    print(result)

    # Доповнення файлу без видалення попередніх результатів
    with open(path, 'a', encoding='utf-8') as file:
        file.write(result)