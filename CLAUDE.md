# loom-pum: рабочая база по Telegram Loom

Loom — язык и UI-фреймворк Telegram для macOS (представлен 2 декабря 2026). В приложении он открывается через Настройки → Общие → Loom Developer. Публичной документации по языку нет, поэтому здесь собраны официальные демо из самого редактора.

## Порядок работы

1. Перед тем как писать Loom-код, прочитать `docs/CHEATSHEET.md`.
2. Если чего-то нет в шпаргалке, искать по демо: `grep -rn "Segments\|Chart(" docs/`.
3. Не выдумывать API. Если конструкции нет в демо, так и сказать и пометить код как непроверенный.
4. После того как пользователь проверил код в Loom, обновить статус в README примера и дописать в шпаргалку, что подтвердилось и что сломалось.

## Структура

- `docs/CHEATSHEET.md` — выжимка синтаксиса и API
- `docs/basics/` — демо из раздела Basics (Layout, Text, Controls, Charts, Visuals, Motion, Media, State and logic, Storage, Loom Language, Async & Await, JSON/dates/types, Parallel work)
- `docs/developer-tools/` — демо инструментов редактора
- `docs/games/` — игровые демо: 2D-физика `p2d` (арканоид, платформер, тайлмапы, спрайты, A*), 3D `g3d` (Scene3D, navmesh)
- `docs/telegram/` — демо с реальными данными Telegram (Message Finder: `inbox`, `finder`)
- `examples/` — наши плагины (`chat-stats`)

## Контекст пользователя

Пользователь — Жанибек, Mac M4, Алматы (UTC+5). Код в Loom вставляет сам и присылает скриншоты или ошибки. Ассистент внутри Loom (Dictator) требует логина, которого у пользователя пока нет.
