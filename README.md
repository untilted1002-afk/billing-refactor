# Billing Refactor (v1 -> v2)

| Метрика | Было (v1) | Стало (v2) |
| --- | --- | --- |
| Файлов с логикой | 1 | 4 |
| Тесты pytest | 0 | 9 |
| Охранник pre-commit | Нет | Да |

## Установка охранника (pre-commit)
Скопируй `scripts/pre-commit` в `.git/hooks/pre-commit` и дай права на запуск.