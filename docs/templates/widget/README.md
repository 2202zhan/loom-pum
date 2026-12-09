# Шаблон Widget (официальный, из Loom Developer)

Карточка в карусели виджетов: одно число или короткий список.

`plugin.json` в форме редактора:
- Name `Widget`, Identifier `dev.widget`, Version `1.0.0`, Author `Loom Developer`
- Permissions: `chats.read` (required): «Count chats with unread messages.»
- Entries: `Widget` — `widget · widget`

Отличия от шаблона Chart:
- корень — обычный `VStack(...).padding(16).fillWidth().fillHeight().background(.surface)`, без `Screen` / `Header` / `Card`;
- право `chats.read`, а не `messages.read`;
- вид входа `widget`.
