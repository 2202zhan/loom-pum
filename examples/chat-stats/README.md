# Chat Stats

Плагин Loom: плавающая панель со статистикой открытого чата. Создан из шаблона **Chart**.

## plugin.json (как видно в форме редактора)

- Name: `Chat Stats` / display name `Chart`, identifier `dev.chart`, version `1.0.0`, author `Loom Developer`
- Permissions: `messages.read` (required) — «Count who wrote the recent messages in the chat you open it from»
- Entries:
  - `Chart` — `floatingPanel` · `chart`
  - `Chart` — `chatMenu` · `menu`

Точный JSON-формат plugin.json ещё не сохранён — при случае скопировать из вкладки JSON.

## Версии

| Папка | Статус | Что делает |
|---|---|---|
| `v1/` | ✅ работает в живом чате (2026-12-09) | Топ-10 авторов по последним 200 сообщениям, счётчик выборки |
| `v2/` | ⚠️ не запускалась | Вкладки «Авторы / По часам», период 24ч / 7дн / всё, фильтр по автору, пиковый час, ваши/медиа |
| `v3/` | ⚠️ не запускалась | Полный проект: `plugin.json`, `documents/`, `tests/`. `analytics.messageStats` (до 2000 сообщений): авторы и топ слов за период (24ч / 7дн / 30дн / всё); часы по `lastMessages(count: 1000)`. Формат `countsBySender` неизвестен: при неудаче откат на локальный подсчёт, «ⓘ» внизу показывает сырой элемент. Тесты в `v3/tests/` |

## Как запускать

1. ▶ в Loom Developer запускает проект. Окно, открытое самим ▶, получает пустой `context`, и данных там нет.
2. Нужно открыть живой чат → ••• → пункт **Chart**. Тогда `context.peerId` заполнится.
3. `tests/main.mock.json` подменяет `telegram.chats.lastMessages` для превью и тестов.
