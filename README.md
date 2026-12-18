# Billing Refactor (v1 -> v2)

Проект демонстрирует рефакторинг монолитной логики из
`legacy_billing.py` на отдельные модули модели, стратегии, хранения и сервиса.

## Метрики состояния проекта

| Метрика | Было (v1) | Стало (v2) |
| --- | ---: | ---: |
| Файлов с логикой биллинга | 1 | 6 |
| Модули в `src/billing` | Нет | 6 |
| Строковая God-функция | Да, 119 строк файла | Нет |
| God-функция с расчётом и I/O | 1 | 0 |
| Сложность `process_billing_god_function` (radon) | 19 (`C`) | Не применимо |
| Максимальная сложность модулей v2 (radon) | Не применимо | 4 (`A`) |
| Предупреждения/ошибки Ruff в legacy-файле | 13 | Исключён из lint как исходный артефакт v1 |
| Предупреждения Ruff в итоговом коде | Не применимо | 0 |
| Изменяемые аргументы по умолчанию | 1 (`history=[]`) | 0 |
| Golые `except` | 1 | 0 |
| Модульных тестов pytest | 0 | 24 |
| Покрытие кода v2 | Не применимо | 89% |
| Pre-commit охранник | Нет | Есть |
| GitHub Actions | Нет | Есть в `.github/workflows/ci.yml` |

Метрики Radon получены командами:

```powershell
python -m radon cc legacy_billing.py -s
python -m radon cc src/billing -s
```

Максимальная цикломатическая сложность legacy-функции равна 19.
В новой архитектуре максимальная сложность основного кода равна 4.

## Требования

- Python 3.10 или новее;
- Git;
- для запуска тестов установлен пакет `pytest`;
- для проверки стиля дополнительно нужен `ruff`.

## Быстрый запуск в Windows PowerShell

```powershell
# Перейти в каталог проекта
cd C:\Users\itstart\Desktop\billing-refactor-main

# Создать и активировать виртуальное окружение
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1

# Установить инструменты разработки
python -m pip install --upgrade pip
python -m pip install pytest ruff
```

Альтернативно окружение можно активировать через стандартную командную строку:

```bat
.venv\Scripts\activate.bat
```

## Запуск и расширение тестов

Все команды запускаются из корня проекта.

```powershell
# Полный набор тестов
python -m pytest -q

# Подробный вывод по каждому тесту
python -m pytest -v

# Запустить только один файл
python -m pytest -q tests/test_models.py

# Запустить тесты по имени или ключевому слову
python -m pytest -v -k "discount"
```

Рекомендуемая структура тестов:

```text
tests/
  test_models.py
  test_strategies.py
  test_storage.py
  test_service.py
```

Новые тестовые файлы должны начинаться с `test_` или заканчиваться на
`_test.py`. Тестовые функции должны начинаться с `test_`.

Для измерения покрытия установите дополнительный плагин:

```powershell
python -m pip install pytest-cov
python -m pytest --cov=src/billing --cov-report=term-missing
```

Отчет покрытия не считается обязательным для прохождения тестов. Основными
признаками успешной проверки являются нулевой код возврата и отсутствие
failed/error тестов.

## Проверка стиля

Конфигурация линтера находится в `pyproject.toml`.

```powershell
python -m ruff check .
python -m ruff format --check .
```

Автоматическое исправление простых ошибок и форматирование:

```powershell
python -m ruff check . --fix
python -m ruff format .
```

## Установка охранника pre-commit

Скрипт охранника запускает полный набор pytest перед созданием коммита.

### Git Bash

```bash
hook="$(git rev-parse --git-path hooks/pre-commit)"
mkdir -p "$(dirname "$hook")"
cp scripts/scripts/pre-commit "$hook"
chmod +x "$hook"
```

### PowerShell

```powershell
$hook = git rev-parse --git-path hooks/pre-commit
New-Item -ItemType Directory -Force -Path (Split-Path $hook) | Out-Null
Copy-Item scripts/scripts/pre-commit $hook -Force
```

После установки обычный коммит в Git запускает проверку:

```bash
git add .
git commit -m "Refactor billing calculation"
```

Чтобы временно пропустить охранник:

```bash
git commit --no-verify -m "..."
```

Не используйте `--no-verify` для окончательной проверки перед pull request.