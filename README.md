# Billing Refactor (v1 -> v2)

Проект демонстрирует рефакторинг монолитной логики из
`legacy_billing.py` на отдельные модули модели, стратегии, хранения и сервиса.

## Метрики состояния проекта

| Метрика | v1 | v2 / текущее состояние |
| --- | ---: | ---: |
| Основной файл логики | 1 (`legacy_billing.py`) | 4 модуля в `src/billing/` |
| Модули модели | Нет | 1: `models.py` |
| Модуля стратегий расчета | Нет | 1: `strategies.py` |
| Модуля хранения | Нет | 1: `storage.py` |
| Модуля сервиса | Нет | 1: `service.py` |
| Автотесты pytest | Нет | 0 обнаружено |
| Конфигурация Ruff | Нет | Есть в `pyproject.toml` |
| Pre-commit охранник | Нет | Скрипт есть в `scripts/scripts/pre-commit` |

Число модулей отражает структуру рефакторинга, а не фактическую
наполняемость: в текущей версии файлы модулей могут быть заготовками.
Метрика тестов получена запуском `python -m pytest -q`; если тестов нет,
pytest завершает запуск с кодом `5` и выводит `no tests ran`.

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