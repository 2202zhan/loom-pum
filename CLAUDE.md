# loom-pum: рабочая база по Telegram Loom

Loom — язык и UI-фреймворк Telegram для macOS (представлен 2 декабря 2026). В приложении он открывается через Настройки → Общие → Loom Developer. Публичной документации по языку нет, поэтому здесь собраны официальные демо из самого редактора.

## Порядок работы

1. Перед тем как писать Loom-код, прочитать `docs/CHEATSHEET.md`.
2. Если чего-то нет в шпаргалке, искать по демо: `grep -rn "Segments\|Chart(" docs/`.
3. Не выдумывать API. Если конструкции нет в демо, так и сказать и пометить код как непроверенный.
4. Перед отправкой кода прогнать `python3 tools/check_brackets.py <файл>` и `python3 tools/check_api.py <файл>`. Вторая проверка ищет функции, модификаторы и вызовы API, которых нет ни в одном демо и ни в проверенном коде.
5. Проект отдавать целиком: `plugin.json`, `documents/main.loom`, `tests/main.mock.json`, `tests/main.test.loom`. JSON-формат `plugin.json` пока реконструирован по форме редактора, см. `examples/README.md`.
6. После того как пользователь проверил код в Loom, обновить статус в README примера и дописать в шпаргалку, что подтвердилось и что сломалось. Проверенный код добавить в `VERIFIED` в `tools/check_api.py`.

## Структура

- `docs/CHEATSHEET.md` — выжимка синтаксиса и API
- `docs/basics/` — демо из раздела Basics (Layout, Text, Controls, Charts, Visuals, Motion, Media, State and logic, Storage, Loom Language, Async & Await, JSON/dates/types, Parallel work)
- `docs/developer-tools/` — демо инструментов редактора
- `docs/games/` — игровые демо: 2D-физика `p2d` (арканоид, платформер, тайлмапы, спрайты, A*), 3D `g3d` (Scene3D, navmesh)
- `docs/telegram/` — 26 демо с реальными данными Telegram (чаты, сообщения, поиск, события, профили, стикеры, истории, звонки, статистика)
- `docs/TELEGRAM-API.md` — **сгенерированный** справочник по всем методам `telegram.*` и `inbox.*` с аргументами и режимами. Чтобы узнать, есть ли метод, смотреть сюда. Руками не править: после добавления демо запустить `python3 tools/gen_telegram_api.py`
- `docs/templates/` — официальные шаблоны проектов из Loom Developer (пока Widget)
- `tools/` — скрипты для работы с базой
- `examples/` — наши плагины: `chat-stats` (v1 проверен), `catch-up`, `chat-dossier`, `unread-widget`; статусы в `examples/README.md`

## Контекст пользователя

Пользователь — Жанибек, Mac M4, Алматы (UTC+5). Код в Loom вставляет сам и присылает скриншоты или ошибки. Ассистент внутри Loom (Dictator) требует логина, которого у пользователя пока нет.
