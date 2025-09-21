# log-analyzer

CLI лог-анализатор для Nginx/Apache (Combined Log).

## Установка (локально)
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -e .
pip install pytest
```

## Тесты
```bash
pytest
```

## Использование
```bash
loganalyzer analyze access.log --top 10 --format json
loganalyzer analyze access.log --since 2025-09-22T00:00:00Z --until 2025-09-23T00:00:00Z
```

## Формат входных логов
Поддерживается Combined Log Format (Apache/Nginx).
```
127.0.0.1 - - [10/Oct/2000:13:55:36 +0300] "GET /index.html HTTP/1.1" 200 123 "-" "UA"
```
