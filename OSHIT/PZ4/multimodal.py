from ollama import chat
from time import perf_counter
from pathlib import Path

# Список локальних мультимодальних моделей
models = ['gemma3:4b', 'qwen2.5vl:3b']

# Формування шляху до зображення
image_path = Path(__file__).with_name('mustaine.jpg')

# Промпт для аналізу зображення
prompt = (
    'Проаналізуй зображення. '
    'Опиши, що на ньому зображено. '
    'Визнач музичний інструмент, опиши зовнішній вигляд людини, '
    'одяг, написи на одязі та загальний стиль зображення. '
    'Також зроби висновок, з яким музичним напрямом може бути пов’язане це фото. '
    'Якщо якусь деталь неможливо точно визначити, не вигадуй її. '
    'Відповідай українською мовою.'
)

# Формування повідомлення з текстом та зображенням
messages = [
    {
        'role': 'user',
        'content': prompt,
        'images': [image_path]
    }
]

# Послідовне тестування кожної моделі
for model in models:

    # Формування шляху до файлу результатів
    filename = model.split(':')[0] + '_results.txt'
    path = Path(__file__).with_name(filename)

    # Аналіз зображення та вимірювання часу
    start = perf_counter()
    response = chat(model, messages=messages)
    elapsed = perf_counter() - start

    # Отримання відповіді моделі
    answer = response['message']['content']

    # Формування результату тестування
    result = (
        f'MULTIMODAL ANALYSIS\n'
        f'Model: {model}\n'
        f'Image: {image_path.name}\n'
        f'Prompt: {prompt}\n'
        f'Answer: {answer}\n'
        f'Time: {elapsed:.2f} seconds\n\n'
    )

    # Виведення результату в консоль
    print(result)

    # Доповнення файлу результатів
    with open(path, 'a', encoding='utf-8') as file:
        file.write(result)