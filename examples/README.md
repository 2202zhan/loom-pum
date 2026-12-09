# Наши плагины

| Плагин | Папка | Статус |
|---|---|---|
| Chat Stats | `chat-stats/v3/` | v1 ✅ работает · v3 ⚠️ не запускалась |
| Что я пропустил | `catch-up/` | ⚠️ не запускался |
| Досье чата | `chat-dossier/` | ⚠️ не запускался |
| Виджет «Непрочитанное» | `unread-widget/` | ⚠️ не запускался · ставится в проект из шаблона **Widget** |

Каждый проект устроен как в Loom Developer:

```
plugin.json
documents/main.loom
tests/main.mock.json
tests/main.test.loom
```

## Как установить (надёжный способ)

Формат ключей `plugin.json` в виде JSON мы ещё не видели (только форму редактора), поэтому наш `plugin.json` — реконструкция. Надёжнее так:

1. Loom Developer → **Create New Project…** → шаблон **Chart** → имя плагина → **Create**. Шаблон сам создаст правильный `plugin.json` с панелью, пунктом в меню чата и правом `messages.read`. Это ровно то, что нужно всем трём плагинам.
2. Заменить содержимое `documents/main.loom`, `tests/main.mock.json`, `tests/main.test.loom` файлами из папки плагина.
3. В `plugin.json` (вкладка Form) поменять Name на название плагина.

Чтобы следующие проекты открывались целиком через **Open Existing…**, нужно один раз прислать содержимое вкладки **JSON** у `plugin.json`. После этого реконструкцию можно заменить точным форматом.

## Проверки перед отправкой кода

```
python3 tools/check_brackets.py examples/<плагин>/documents/main.loom
python3 tools/check_api.py examples/<плагин>/documents/main.loom
```
