# Translator App

Учебный проект, состоящий из backend на Python и frontend на React,
предназначенный для трансляции пользовательского псевдокода **в Python и
далее в C++**, а также выполнения результата.

## Описание проекта

Translator App --- это интерпретатор и частично компилятор: backend
реализует лексический анализ, парсинг, семантический анализ, генерацию
Python-кода и трансляцию в C++, а также возможность выполнения
полученного Python-кода. Frontend предоставляет интерфейс для ввода
кода, отправки его на сервер и отображения результата.

## Возможности

### Backend (Python)

-   Лексический анализ входного текста\
-   Парсинг выражений, циклов, условий\
-   Семантический анализ\
-   Генерация Python-кода\
-   Генерация эквивалентного C++-кода\
-   Тестовые примеры (циклы, арифметика)

### Frontend (React)

-   Текстовый редактор кода\
-   Запросы к API backend\
-   Получение и отображение результата\
-   Простая минималистичная структура

## Технологии

### Backend

-   Python\
-   Собственный lexer / parser / semantic analyzer\
-   Code generator для Python и C++\
-   Flask / FastAPI (если используется `api/app.py`)

### Frontend

-   React\
-   JavaScript\
-   Fetch API

## Структура проекта

    backend/
    ├── trans/
    │   ├── ast_nodes.py
    │   ├── code_generator.py
    │   ├── debug.py
    │   ├── fix_parser.py
    │   ├── lexer.py
    │   ├── main.py
    │   ├── parser.py
    │   ├── parse_table.py
    │   ├── semantic_analyzer.py
    │   ├── simple_parser.py
    │   └── tests/
    │       └── test_loops.py
    └── api/
        └── app.py

    frontend/
    ├── public/
    ├── src/
    │   ├── components/
    │   │   └── CodeEditor.jsx
    │   ├── services/
    │   │   └── api.js
    │   ├── styles/
    │   ├── App.js
    │   ├── App.css
    │   └── index.js
    └── package.json

## Краткое содержание

Этот проект --- учебный транслятор псевдокода, который анализирует
программе подобный текст, переводит его в Python, затем в C++, и
позволяет выполнять Python-версию кода. Фронтенд служит интерфейсом для
запуска и отображения результата трансляции.


## Быстрый старт (Dev)
```bash
# backend
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
uvicorn api.app:app --reload --port 8000

# frontend
cd ../frontend/translator-frontend
npm install
npm start  # откроется http://localhost:3000
```

Фронтенд отправляет запросы на `http://localhost:8000` (см. `src/services/api.js`).

## Продакшен (один сервер)
```bash
cd frontend/translator-frontend
npm run build

cd ../../backend
uvicorn api.app:app --host 0.0.0.0 --port 8000  # http://localhost:8000
```
