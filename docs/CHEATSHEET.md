# Loom: шпаргалка по языку

Собрано из официальных демо Loom Developer (Telegram для macOS, декабрь 2026). Источник у каждого пункта: файл в `docs/basics/` или `docs/developer-tools/`. Всё, чего нет в демо, помечено как **догадка**.

## Файл экрана

```loom
title "Name"                 // заголовок демо-страницы (в плагинах не обязателен)
import telegram              // библиотеки: telegram, ui, store, time, events, journal
import gallery from "./other.loom"   // импорт своего файла как модуля

type Message { id: string, text: string, date: int? }   // структура, ? = optional
enum Tab { all, unread }                                  // enum
enum Selection { empty, ticket(Ticket) }                  // enum с payload

state count = 0                                // реактивный слот
state tab: Tab = .all                          // с типом
state ticks = 0 from time.tick(cadence, 0)     // слот, привязанный к источнику (source)
state messages = [] from telegram.chats.lastMessages(peerId: context.peerId, count: 200)
state context = [:]                            // плагин: хост кладёт сюда peerId и т.п.

func label(n) = n == 0 ? "Done" : plural(n, "# task", "# tasks")   // функция-выражение
func identity<T>(value: T) -> T = value                             // generics
async func load(ms) { await time.sleep(ms); return "ok" }           // async функция с телом

on reset() { count = 0 }                 // обработчик события (вызывается emit("reset"))
on chosen(value) { picked = value }      // ответ ui.menu("chosen", ...)
on message(topic, payload) { ... }       // events.send(...) → сюда
on storeError(reason, key) { ... }       // ошибка store

component Demo(title, note) {            // компонент; `content` = переданные дети
    VStack { Text(title); content }
}
// слоты в компонентах: slot header { ... }, slot footer(label) { ... }

ScrollView { ... }        // корень демо-страниц
Screen { ... }            // корень плагина-панели (prelude: SectionGap, Header, Card, Footer)
```

## Синтаксис выражений

- Строки: `"Hi \(name)"`, многострочные `"""..."""`
- Словари: `["id": 1, "name": "A"]`, пустой `[:]`; доступ `m.author.title`, `list[i]`
- Лямбды: `x => x * 2`, `(v, i) => ...`, `let f = x => "[\(x)]"`
- Nil: `nil`, `a ?? b`, optional `int?`
- Тернарный: `a ? b : c` (можно вкладывать)
- `let x = ...` внутри view-блока и в action
- Циклы во view: `for x in list key x.id { }`, `for v, i in list key i { }`, `if cond { } else { }`
- Сортировка по убыванию: `sortBy(list, b => 0 - b.count)`
- enum: `.all`, `Tab.all`, `Selection.ticket(item)`, `match(sel, Selection.ticket, item => ..., default)`

## Встроенные функции (что встречалось)

`count`, `filter`, `map`, `sortBy`, `groupBy` (→ [{key, value}]), `first`, `slice(list, from, to)`, `range(n)`, `join(list, sep)`, `max`, `round`, `random(seed)`, `str`, `upper`, `trim`, `utf16(s)` (длина), `padStart(s, n, "0")`, `plural(n, "# one", "# many")`, `formatNumber`, `formatDuration`, `hsl(h, s, l)`, `color(.accent, opacity:)`, `l10n(key)`, `jsonDecode(str, Type)`, `dateParse(iso)`, `dateFormat(date, "Asia/Dubai")`, `all(a, b)` (параллельный await)

Мутации списков в action: `list.append(x)`, `list.remove(at: i)`, `todos[i].done = true`, `tiles = [next] + tiles`

## Actions, время, async

```loom
Button("Go") { count += 1 }
withAnimation(0.3) { shown = !shown }
emit("name", args…)                     // событие хосту / своему `on name`
after(0.5) { ... }                      // таймер, секунды
let c = every(1) { tick += 1 }; c.cancel()
debounce("key", 0.35) { ... }
await time.sleep(500)                   // миллисекунды!
let _ = await(timeout: 0.2) time.sleep(2000)
try { ... } catch err { ... }
time.cancelAwaits()
Button("X", exclusive: true) { await ... }   // игнор повторных нажатий
let ok = await ui.confirm("Title", "Text", "Delete", true)
ui.menu("chosen", ["A", ["title": "B", "id": "b", "destructive": true], ["separator": true]])
journal.print(x)                        // в вкладку Journal
events.send("topic", payload)
```

## store (персистентное хранилище аккаунта)

```loom
import store
state counter = 0 from store.watch("count", 0)   // реактивно
store.get("k"); store.set("k", v); store.remove("k"); store.clear(); store.usage()
```

## Layout

`VStack(spacing:, alignment: .leading)`, `HStack(spacing:, alignment: .top/.bottom)`, `ZStack(alignment: .bottomLeading)`, `Spacer()`, `Grid(columns: 4, spacing: 8)`, `LazyGrid(columns:, spacing:, rowSpacing:)`, `List(spacing:)` (ленивый), `ScrollView(.horizontal)`, `Pager(selection: $page)`, `Wrap(spacing:)` (flow), `ViewThatFits { A; B }`

Модификаторы раскладки: `.padding(14)`, `.padding(h:, v:)`, `.margin(10)`, `.frame(width:, height:, minWidth:, alignment:)`, `.fillWidth()`, `.fillHeight()`, `.grow()`, `.alignSelf(.center)`, `.justify(.start/.center/.end)`, `.offset(x:, y:)`, `.sticky()` (липкий заголовок в List), `.clip()`

## Текст

`Text(s)` + `.font(.largeTitle/.title/.headline/.body/.caption)`, `.font(size:, weight: .bold, design: .rounded)`, `.bold()`, `.strikethrough(cond)`, `.underline()`, `.monospaced()`, `.monospaced("digits")`, `.lineLimit(1)`, `.lineBreak(.middle)`, `.textAlign(.center/.trailing)`, `.selectable()`, `.markdown(.rich)`, `.counter()` (анимированные цифры), `.contentTransition("push")`

`Text { Span("a"); Span("b").code().bold().color(.red).link(url).spoiler().emoji(fileId) }.onLink { x = url }`

Готовые: `Quote(text:)`, `CodeBlock(code:, language:)`

## Контролы

`Button("T") { }`, `Button { label }.onTap { }`, `.disabled(b)`, `.pressScale(0.97)`, `.hoverColor(.highlight)`, `.cursor("pointingHand")`
`Toggle(isOn: $b)`, `Switch(on: b).onTap`, `Checkbox(selected:)`, `Radio(selected:)`
`Slider(value: $v, min:, max:, step:, vertical:)`, `Slider(p, lineWidth: 3).onChange { p = newValue }`, `Progress(v).tint(.green)`, `StepSlider(value:, steps: [...])`
`Segments(titles: [...], selected: i, compact: true).onChange { i = newValue }`
`TextField("ph", text: $s)`, `.secure()`, `SearchField("ph", text: $q)`, `CodeField(count: 5, code: $c)`, `RichInputRow(text:, id:, entities:, placeholder:, limit:, counter:, linkHosts:)`
`DatePicker(title:, width:, label:)`, `TimePicker(time:)`, `ColorPicker(color:)`, `Menu(items:, selected:, hovered:)`, `Spinner()`
`.tooltip("...")`, `.onMenu { }` (правый клик), `.reveal(leading: [...], trailing: [...]) { action }` (свайп-действия в List)

Паттерн: в `.onChange { }` новое значение лежит в `newValue`; в `.onLink { }` в `url`; в `.onZoom { }` в `x`; в `.reveal {}` в `action`.

## Визуал

Фигуры: `Rect()` (в шаблоне плагина было `Rectangle()`, тоже работает), `Circle()`, `Path("M.. L..")`, `Svg("""<svg…>""")`, `Image("sf:symbol")` / `Image("star.fill")`
`.fill(.accent)`, `.background(.card)`, `.background(.accent, opacity: 0.12)`, `.color(...)`, `.cornerRadius(12)`, `.cornerRadius(topLeading:, bottomTrailing:)`, `.cornerRadius(4, curve: "continuous")`, `.border(.accent, 2)`, `.dash([6,4])`, `.gradient(colors:, angle:, type: "radial"/"wallpaper"/"shimmer")`, `.shadow(color:, radius:, y:, opacity:)`, `.blur(8)`, `.glass(radius:, tint:, interactive:)`, `.glassGroup(spacing:)`, `.backdrop(blur:, saturation:)`, `.backdrop(material: "ultraDark")`, `.particles(...)`, `.replicate(count:, rotation:, delay:)`, `MetalView("aurora", ...)`, `.shader("wave", ...)`, `.layerEffect("pixellate"/"glow", ...)`, `.colorEffect("shimmer", ...)`, `Waveform(peaks, progress:, ...)`, `.mask("circle")`, `.contentMode("fill")`, `.crossfade(0.3)`
`.stroke(end: 0..1)` для анимации рисования линии, `.lineCap("round")`, `.lineJoin("round")`

Цвета-токены: `.accent .accentText .text .secondary .card .surface .background .separator .highlight .red .green .orange .yellow .purple .blue …`, строки `"#hex"`, `"accent@0.35"` (с прозрачностью), `.color(light: "#..", dark: "#..")`

Медиа: `Media("lottie:name")`, `Media("lottie:name:tint")`, `Media("sticker:id")`, `Media("emoji:fileId")`, `Media("video")`, `.aboveNatives()`

## Анимация

`.animation(.spring/.bouncy/.smooth/.snappy)`, `.animation(duration: 0.2, curve: "easeOut")`, `.animation(0.5)`, `withAnimation(0.3) { }`
`.transition(.fade/.pop/.slide/.bounce)`, `.transition("grow|shrink")`
`.rotation3D(180, axis: "y", perspective: 600)`, `.backface(false)`
`.keyframes(scale: [...], rotation: [...], opacity: [...], x:, y:, times: [...], duration:, repeat: true, restart: n, curve:)`, `.scrub(by: progress)`
`.matchedGeometry("pill")`

## Графики

Нативный (в стиле статистики каналов Telegram):
```loom
state range = [0.0, 1.0]
state visible = ["y0", "y1"]
state series = [["id": "y0", "name": "Joined", "color": "#34C759", "darkColor": "#30D158", "values": [ ... ]]]
Chart(type: "line"|"area"|"stackedArea"|"bars"|"stackedBars"|.percent|.step|.pie, series:, x: unixDays, range: $range, visible: $visible, style: "glass"|"classic",
      dualAxis:, zoomToPie:, xFormat: .hour/.day, zoomable:, zoomed:, currency: "TON"/"XTR", rate:, loading:, skeletonSeries:, error:)
    .onZoom { day = x } .onZoomOut { }
ChartPreview(...те же...)    // мини-график с ручками диапазона
ChartLegend(series:, visible: $visible, style:)
```
`x` — unix-время (секунды). `values` у каждой серии такой же длины, как `x`.

Простые: `PieChart(items [{id, count, color}], text: "860 MB").onChange { picked = newValue }`; бары/линии собираются руками из `Rect`/`Path`.

## Плагин и данные Telegram

- `import telegram`; `telegram.chats.lastMessages(peerId:, count:)` → список сообщений `{id, peerId, author: {title}, text, timestamp, isIncoming, media: []}`
- Права в `plugin.json` (например, `messages.read`). Окно, запущенное через ▶, получает пустой `context`. Нужно открыть живой чат → меню → свой пункт.
- Шаблоны входов (entries): Empty add-on, Panel, Side panel, Menu action, Header button, Chat badge, Widget, Bubble, Settings page, Page, Modal window, Overlay, Automation (по расписанию 60 с – 24 ч), Watcher (на каждое входящее), Command (/команда), Chart, Confirmed action.
- Виды входов, которые встречались: `floatingPanel`, `chatMenu` (шаблон Chart), `widget` (шаблон Widget, см. `docs/templates/widget/`).
- Права, которые встречались в шаблонах: `messages.read` (Chart), `chats.read` (Widget).
- У виджета корень — обычный `VStack(...).padding(16).fillWidth().fillHeight().background(.surface)`, без `Screen`.

### Полный Telegram API: `docs/TELEGRAM-API.md`

Это 210 методов в 20 пространствах: `chats, messages, search, analytics, events, profile, contacts, bots, stickers, reactions, stories, gifts, stars, calls, savedMessages, stats, themes, localization, feed`. Справочник генерируется командой `python3 tools/gen_telegram_api.py`, после новых демо её запускают заново.

Паттерн из всех Telegram-демо:
```loom
state chats = "__loading__" from telegram.chats.list(folder: "root", count: 25)
// "__loading__" → загрузка, nil → ошибка/нет прав, иначе данные; chats.status == "suspended" → пауза (chats.reason)
// пагинация: {items, hasEarlier, nextCursor} → cursor = x.nextCursor; x = "__loading__"
// выбранный чат делят между демо через store: store.watch("telegram.demo.peerId", nil)
on change(name) { if name == "chats" && chats != "__loading__" && chats != nil { ... } }
```
id-формат: `peer:2:42` (чат), `message:2:42:0:7` (сообщение). Права в plugin.json: `messages.read`, `contacts.read`, `stories.read`, `calls.read`, `stats.read`, `gifts.read`, `themes.read`. Это видно по текстам ошибок в демо.

Полезное для наших плагинов:
- `telegram.analytics.messageStats(peerId:, from:, to:, maxMessages: 2000, topWordsLimit: 12)` → `{scannedCount, countsBySender, topWords: [{word, count}], computeMs}`. Это готовая статистика чата, считается вне главного потока.
- `telegram.messages.inRange(peerId:, from:, to:, count:, cursor:)` выдаёт сообщения за период (unix-секунды), `forDay(peerId:, date: "2026-11-23", tzOffset:, count:, cursor:)` — за день.
- `telegram.events.onNewMessage(filter: "all"|"mentions"|"media", peerId:)` — живой поток новых сообщений.
- `telegram.messages.translate(messageId:, toLang:, tone:)` и `summarize(messageId:, toLang:)` — перевод и пересказ.
- `telegram.chats.unreadSummary()` → `{unreadMessages, unreadChats}`.

Новые функции из этих демо: `formatDate(ts, "time"|"short")`, `formatDuration(sec)`, `reduce(list, init, (acc, v) => …)`, `sum(list, "key")`, `compact(n)` (1.2K), `keys(dict)`, `dict[key]`, `.bold(cond)`, `.grow(1)`, `SearchField(...).loading(b)`, `Toggle(...).disabled(b).onChange {}`. Компоненты принимают параметры по умолчанию: `component PanelBox(heading, note = "")`.

### Библиотеки `inbox` и `finder` (из `docs/telegram/01-message-finder.loom`)

```loom
import inbox
import finder
state recent = nil from inbox.messages.recent()        // последние сообщения по всем чатам; при ошибке/паузе recent.status != nil ("suspended" = чтение на паузе)
let result = await inbox.messages.search(nil, needle, 20)   // поиск: (peer?|nil = везде, текст, лимит) → result.messages
finder.open(message.id, message.threadId)              // открыть сообщение в Telegram
finder.initials(name, kind)  finder.avatarColor(id)  finder.time(timestamp)   // хелперы для аватарок и времени
on change(name) { if name == "recent" { ... } }        // срабатывает при обновлении source-слота
```
Поля сообщения, которые встречались: `id, peerId, threadId, text, timestamp, time, isIncoming, media, author.{id, title, username, initials, kind}`.
Отменить устаревший поиск: счётчик `revision` + `time.cancelAwaits()`. `SearchField(...).loading(bool)` показывает спиннер.
`meta structuralAnimation = 0` задаёт метаданные экрана в начале файла (значение не описано).

## Игры: 2D-физика (`import p2d`), см. `docs/games/`

```loom
Physics(gravity: [0, 900], bounds: true|false, hz: 120, tickHz: 30, paused: b, timeScale: 1, pauseAnimations: true,
        layers: ["player", "ground"], world: [w, h], camera: .follow("hero", smoothing:, deadZone: [x, y], lookAhead: [0.2, 0], zoom: 1.25, shake: 14)) {
    Rect()....offset(x:, y:).body(.static|.dynamic|.kinematic|.sensor|.platformer, shape: .box|.circle|.rounded, radius:,
        friction:, restitution:, density:, bullet: true, fixedRotation: true, gravityScale: 0, velocity: [vx, vy], spin:,
        angularDamping:, sensor: true, layer: "player", collidesWith: [...], drag: true, collide: false, events: false).id("hero")
    .joint(kind: .spring, hertz: 3, damping: 0.83, length: 0)
    .body(.platformer, speed: 200, jumpHeight: 60, airJumps: 1)    // готовый контроллер платформера (coyote time, буфер прыжка)
}
```
Координаты: `offset(x:, y:)` = левый верхний угол, `p2d.body(id).x/.y` = центр.

`p2d.`: `body(id)` → {x, y, vx, vy} | nil, `velocity(id, vx, vy)`, `place(id, x, y)`, `glide(id, x, y, seconds)` (→ событие `arrive`), `reset()`, `burst(x, y, count, speed)`, `confetti(n)`, `raycast(x1, y1, x2, y2, [layers]?)` → {id} | nil, `tile(x, y)`, `setTile(x, y, n)`, `path(x1, y1, x2, y2, diagonal)` → [[x, y]] | nil (A*), `controller(id)` → {state, grounded, x, y, vx, vy}, `input(id, dir, jump)`, `play(spriteId, clip, once)`, `cameraShake(0.6)`, `time()`

События: `on tick(dt)`, `on fixedTick(dt)`, `on key(code, down)` (коды "left", "right", "up", "down", "space", "return", "escape", буквы), `on tap(x, y)`, `on drag(id, x, y)`, `on drop(id, x, y, vx, vy)`, `on collide(a, b, impact)`, `on sensor(sensorId, otherId)`, `on land(id, speed)`, `on arrive(id)`, `on settle()`, `on spriteEvent(name, id, clip)`, `on spriteEnd(id, clip)`

Ассеты прямо в коде:
```loom
pixels tiles(palette: ["g": "#5bbf4a", ...], size: [64, 8], data: """ ...ASCII-пиксели, тайлы через пробел... """)
spritesheet hero(image: "heroArt", frame: 8, clips: ["run": ["frames": [2, 3], "fps": 10, "events": ["0": "step"]], "wave": [..., "loop": false, "next": "idle"]])
tilemap level(tileset: "tiles", tile: 8, legend: ["#": 0], collision: ["#": .solid, "=": .oneWay, "/": .slopeRight], triggers: ["^": "spikes"], markers: ["@": "spawn"], data: """ ... """)
tilemap castle(tiled: """{...Tiled JSON...}""")
Tilemap("level", scale: 2, layer: "ground")   Sprite("hero", clip:, flip:, speed:, scale: 2)
```

## Игры: 3D (`import g3d`)

```loom
Scene3D(camera: .follow("ball", offset: [0, 9, 5], smoothing:, fov:, deadZone: [x, y, z], lookAhead:, bounds: [[..], [..]], shake:) | .perspective(fov:, position: [..]),
        background: "#hex", fog: [near, far], fogColor:, layers: [...]) {
    Light(.ambient|.directional|.point, color:, intensity:, direction: [..], range:).position([..])
    Mesh(.box|.sphere|.cylinder|.plane).size([w, h, d] | n).position([x, y, z]).rotation([..])
        .color("#hex") | .material(.pbr("#hex", roughness:, metalness:) | .unlit("#hex"))
        .body3d(.static|.dynamic|.sensor|.character, density:, friction:, restitution:, linearDamping:, velocity: [..], sensor: true, layer:, collidesWith:)
        .visible(false).castShadow(false).tag("rock").navmesh().id("ball")
    Group { ... }.position([..]).rotation([..])
}
```
`g3d.`: `position(id)` → [x, y, z], `place(id, x, y, z)`, `push(id, x, y, z)`, `gravity(x, y, z)`, `hit(id, tag, margin)`, `time()`, `reset()`, `cameraShake(1)`, `navPath(...)` → [[x, y, z]] | nil, `navigate(id, x, y, z, speed)`
События: `on tap3d(id, x, y, z)`, `on collide3d(a, b, speed)`, `on sensor3d(s, o)`, `on arrive3d(id)`

Ещё функции из игр: `floor`, `abs`, `sqrt`, `sin`, `min`, `fixed(x, 1)`, `random(seed, max)`, `random()`, `substring(s, from, len)`, `lower`, `split`, `replace`, `contains`, `startsWith`, `first(list, predicate)`; модификаторы `.stroke(color, width:)`, `.opacity()`, `.rotation(deg)`, `.mask(image:, slice:, assetScale:)`, `.padding(leading:, top:, bottom:, trailing:)`, `.frame(maxWidth:)`.

## Тесты и моки

`tests/main.mock.json`: `{"libraries": {"telegram.chats.lastMessages": {"value": [...]}}}` подменяет источник.
`tests/main.test.loom`:
```loom
test "name" { expect(element("bar:Lena").text == "Lena 2") }
```
`element(id).text` = склеенный текст всех детей элемента с этим `.id(...)`.

## Инструменты редактора (вкладки и панели)

Errors, Journal, Access, State (живое редактирование слотов), Events (что ушло через emit), Properties/Inspect, Element tree, Profile, Preview settings (локаль, RTL, Day/Night), Accessibility, Live store, Sources & network, Timers & async, Bytecode (экспорт `.loomb`), Diagnostics (quick fixes), Snapshots (golden-сравнение), Record & replay (экспорт в тест), Agent console (`loom_docs` с `{}` выдаёт список тем документации, это **главный источник, который стоит выгрузить**).

## Неизвестно / проверить

- Полный API `telegram.*` и `inbox.*`: какие ещё методы, кроме `chats.lastMessages`, `messages.recent`, `messages.search`; есть ли потолок на `count`
- Как подписи `on key` и `on tap` работают внутри плагина-панели, а не только в превью демо
- Формат `plugin.json` в виде JSON
- Что ещё лежит в `context` (кроме `peerId`)
- Как Widget / Bubble / Watcher получают данные
