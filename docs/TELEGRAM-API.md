# Telegram API для Loom (сгенерировано)

Файл собран скриптом `tools/gen_telegram_api.py` из всех демо в репозитории. Руками его не правят: после новых демо скрипт запускают заново.

**Режимы** (из подвала ApiFooter в демо): `live` — подписка, слот обновляется сам; `once` — разовый запрос; `progressive` — приходит частями (смотреть `status` / `isFinal`); `sync` — синхронный ответ из локального кэша.

**Общий паттерн**: `state x = "__loading__" from telegram.ns.method(...)`. Значение `"__loading__"` означает, что идёт загрузка, `nil` — ошибка или нет доступа, дальше идут данные. Списки обычно лежат в `{items, hasEarlier, nextCursor}`; для следующей страницы подставить `cursor = x.nextCursor` и сбросить `x = "__loading__"`. Если аргумент-слот меняется, источник перезапрашивается сам. При паузе чтения приходит `x.status == "suspended"` и `x.reason`.

Всего методов: **210** в 20 пространствах имён.

## `inbox.messages`

| Метод | Режим | Аргументы | Где встречается |
|---|---|---|---|
| `recent` | ? | — | `01-message-finder` |
| `search` | ? | — | `01-message-finder` |

<details><summary>Примеры вызовов</summary>

```loom
inbox.messages.recent()
inbox.messages.search(nil, needle, 20)
```
</details>

## `telegram.analytics`

| Метод | Режим | Аргументы | Где встречается |
|---|---|---|---|
| `messageStats` | once | peerId, from, to, maxMessages, topWordsLimit | `25-power-analytics-search-and-threads` |

<details><summary>Примеры вызовов</summary>

```loom
telegram.analytics.messageStats(peerId: selectedPeer, from: nil, to: nil, maxMessages: 2000, topWordsLimit: 12)
```
</details>

## `telegram.bots`

| Метод | Режим | Аргументы | Где встречается |
|---|---|---|---|
| `canSendMessages` | once | botId | `22-contacts-presence-and-bots` |
| `commands` | live | id | `22-contacts-presence-and-bots` |
| `recentApps` | live | — | `22-contacts-presence-and-bots` |
| `recentInline` | live | — | `22-contacts-presence-and-bots` |
| `recommendedAppIds` | live | — | `22-contacts-presence-and-bots` |
| `usernameAvailability` | once | username | `22-contacts-presence-and-bots` |

<details><summary>Примеры вызовов</summary>

```loom
telegram.bots.canSendMessages(botId: selectedBotId)
telegram.bots.commands(id: selectedBotId)
telegram.bots.recentApps()
telegram.bots.recentInline()
telegram.bots.recommendedAppIds()
telegram.bots.usernameAvailability(username: botUsername)
```
</details>

## `telegram.calls`

| Метод | Режим | Аргументы | Где встречается |
|---|---|---|---|
| `cachedDisplayPeers` | once | peerId | `18-calls-history` |
| `current` | live | peerId | `18-calls-history` |
| `history` | live | scope, count, cursor | `18-calls-history` |
| `serverTime` | once | — | `18-calls-history` |

<details><summary>Примеры вызовов</summary>

```loom
telegram.calls.cachedDisplayPeers(peerId: selectedPeer)
telegram.calls.current(peerId: selectedPeer)
telegram.calls.history(scope: scope, count: 25, cursor: callCursor)
telegram.calls.serverTime()
```
</details>

## `telegram.chats`

| Метод | Режим | Аргументы | Где встречается |
|---|---|---|---|
| `administeredPublicChannels` | once | — | `11-channels-discovery-and-feed` |
| `boostStatus` | once | peerId | `10-forum-topics-and-threads` |
| `boostsAndPremium` | live | peerId | `26-power-insights-reactions-identity-and-ai` |
| `canCreatePublicChannel` | once | location | `11-channels-discovery-and-feed` |
| `communities` | live | — | `07-folders-and-filtered-chats` |
| `communitiesState` | live | — | `07-folders-and-filtered-chats` |
| `discussionGroups` | once | — | `11-channels-discovery-and-feed` |
| `filtered` | live | filter, folderId, count, cursor | `06-pinned-mentions-and-unread-inbox`, `07-folders-and-filtered-chats` |
| `folderChats` | live | folderId, count, cursor | `07-folders-and-filtered-chats` |
| `folderStatus` | live | — | `07-folders-and-filtered-chats` |
| `folderUpdates` | live | folderId | `07-folders-and-filtered-chats` |
| `folders` | live | — | `07-folders-and-filtered-chats` |
| `foldersSynced` | live | — | `07-folders-and-filtered-chats` |
| `inactiveChannels` | once | — | `11-channels-discovery-and-feed` |
| `isInCollapsedCommunity` | live | peerId | `07-folders-and-filtered-chats` |
| `lastMessages` | live | peerId, count | `02-telegram-data`, `main`, `main` |
| `leaveFolderSuggestions` | once | folderId | `07-folders-and-filtered-chats` |
| `list` | live | folder, count | `02-telegram-data`, `03-messages-on-a-day`, `04-date-range-stats-and-charts`, `09-shared-media-gallery`, `18-calls-history`, `20-admin-statistics` |
| `localChannelIds` | live | count | `11-channels-discovery-and-feed` |
| `members` | once | peerId, filter, query, offset, count | `08-peer-profile-and-members` |
| `nextOwner` | once | peerId | `10-forum-topics-and-threads` |
| `onlineCount` | once | peerId | `08-peer-profile-and-members` |
| `peerUnread` | live | peerId | `02-telegram-data` |
| `peers` | live | folder, count | `07-folders-and-filtered-chats` |
| `pinnedIds` | live | folder | `06-pinned-mentions-and-unread-inbox` |
| `pinnedTopics` | live | id | `10-forum-topics-and-threads` |
| `recentPeers` | live | — | `06-pinned-mentions-and-unread-inbox` |
| `recentSearches` | live | — | `05-filtered-search` |
| `recommendedChannelIds` | live | peerId | `11-channels-discovery-and-feed` |
| `requiresPremium` | live | id | `08-peer-profile-and-members` |
| `searchForumTopics` | once | peerId, query, iconEmojiId | `10-forum-topics-and-threads` |
| `searchLocalPeers` | once | query | `05-filtered-search` |
| `searchMembers` | progressive | peerId, query | `08-peer-profile-and-members` |
| `sendAsPeers` | once | peerId | `10-forum-topics-and-threads` |
| `suggestions` | live | peerId | `10-forum-topics-and-threads` |
| `threads` | live | peerId, isMonoforum | `10-forum-topics-and-threads` |
| `unreadPeerIds` | live | folder | `06-pinned-mentions-and-unread-inbox` |
| `unreadSummary` | live | — | `02-telegram-data`, `06-pinned-mentions-and-unread-inbox` |
| `usernameAssignment` | once | peerId | `11-channels-discovery-and-feed` |
| `watchFolders` | live | — | `07-folders-and-filtered-chats` |

<details><summary>Примеры вызовов</summary>

```loom
telegram.chats.administeredPublicChannels()
telegram.chats.boostStatus(peerId: selected)
telegram.chats.boostsAndPremium(peerId: selectedPeer)
telegram.chats.canCreatePublicChannel(location: false)
telegram.chats.communities()
telegram.chats.communitiesState()
telegram.chats.discussionGroups()
telegram.chats.filtered(filter: chatFilter, folderId: nil, count: 20, cursor: listCursor)
telegram.chats.folderChats(folderId: selectedFolderId, count: 20, cursor: folderCursor)
telegram.chats.folderStatus()
telegram.chats.folderUpdates(folderId: selectedFolderId)
telegram.chats.folders()
telegram.chats.foldersSynced()
telegram.chats.inactiveChannels()
telegram.chats.isInCollapsedCommunity(peerId: selected)
telegram.chats.lastMessages(peerId: context.peerId, count: 200)
telegram.chats.leaveFolderSuggestions(folderId: selectedFolderId)
telegram.chats.list(folder: "root", count: 8)
telegram.chats.localChannelIds(count: 30)
telegram.chats.members(peerId: selected, filter: memberFilter, query: memberQuery == "" ? nil : memberQuery, offset: memberOffset, count: 25)
telegram.chats.nextOwner(peerId: selected)
telegram.chats.onlineCount(peerId: selected)
telegram.chats.peerUnread(peerId: selected)
telegram.chats.peers(folder: "root", count: 20)
telegram.chats.pinnedIds(folder: "root")
telegram.chats.pinnedTopics(id: selected)
telegram.chats.recentPeers()
telegram.chats.recentSearches()
telegram.chats.recommendedChannelIds(peerId: selected)
telegram.chats.requiresPremium(id: selected)
telegram.chats.searchForumTopics(peerId: selected, query: topicQuery == "" ? nil : topicQuery, iconEmojiId: nil)
telegram.chats.searchLocalPeers(query: query)
telegram.chats.searchMembers(peerId: selected, query: memberQuery == "" ? "a" : memberQuery)
telegram.chats.sendAsPeers(peerId: selected)
telegram.chats.suggestions(peerId: selected)
telegram.chats.threads(peerId: selected, isMonoforum: false)
telegram.chats.unreadPeerIds(folder: "root")
telegram.chats.unreadSummary()
telegram.chats.usernameAssignment(peerId: selected)
telegram.chats.watchFolders()
```
</details>

## `telegram.contacts`

| Метод | Режим | Аргументы | Где встречается |
|---|---|---|---|
| `closeFriends` | live | — | `22-contacts-presence-and-bots` |
| `list` | live | — | `22-contacts-presence-and-bots` |
| `search` | once | query | `22-contacts-presence-and-bots` |
| `topIds` | live | — | `22-contacts-presence-and-bots` |
| `withPresence` | live | — | `22-contacts-presence-and-bots` |

<details><summary>Примеры вызовов</summary>

```loom
telegram.contacts.closeFriends()
telegram.contacts.list()
telegram.contacts.search(query: contactQuery == "" ? "a" : contactQuery)
telegram.contacts.topIds()
telegram.contacts.withPresence()
```
</details>

## `telegram.events`

| Метод | Режим | Аргументы | Где встречается |
|---|---|---|---|
| `onCall` | live | scope | `24-live-event-streams` |
| `onChatListChange` | live | folder | `24-live-event-streams` |
| `onDelete` | live | peerId | `24-live-event-streams` |
| `onEdit` | live | peerId | `24-live-event-streams` |
| `onNewMessage` | live | filter, peerId | `24-live-event-streams` |
| `onReaction` | live | peerId | `24-live-event-streams` |
| `onReadState` | live | peerId | `24-live-event-streams` |
| `onStoryPosted` | live | peerId | `24-live-event-streams` |
| `onTyping` | live | peerId | `24-live-event-streams` |

<details><summary>Примеры вызовов</summary>

```loom
telegram.events.onCall(scope: callScope)
telegram.events.onChatListChange(folder: folder)
telegram.events.onDelete(peerId: selectedPeer)
telegram.events.onEdit(peerId: selectedPeer)
telegram.events.onNewMessage(filter: msgFilter, peerId: selectedPeer)
telegram.events.onReaction(peerId: selectedPeer)
telegram.events.onReadState(peerId: selectedPeer)
telegram.events.onStoryPosted(peerId: "peer:0:9")
telegram.events.onTyping(peerId: selectedPeer)
```
</details>

## `telegram.feed`

| Метод | Режим | Аргументы | Где встречается |
|---|---|---|---|
| `interests` | once | — | `11-channels-discovery-and-feed` |
| `search` | once | query, limit | `11-channels-discovery-and-feed` |

<details><summary>Примеры вызовов</summary>

```loom
telegram.feed.interests()
telegram.feed.search(query: feedQuery, limit: 15)
```
</details>

## `telegram.gifts`

| Метод | Режим | Аргументы | Где встречается |
|---|---|---|---|
| `cachedCollectible` | once | slug | `17-gifts-and-stars-balance` |
| `catalog` | live | — | `17-gifts-and-stars-balance` |
| `collectible` | once | slug | `17-gifts-and-stars-balance` |
| `peer` | live | peerId, filter, sort, count | `17-gifts-and-stars-balance` |
| `peerCount` | live | peerId | `17-gifts-and-stars-balance` |
| `upgradeAttributes` | once | giftId | `17-gifts-and-stars-balance` |

<details><summary>Примеры вызовов</summary>

```loom
telegram.gifts.cachedCollectible(slug: collectibleSlug)
telegram.gifts.catalog()
telegram.gifts.collectible(slug: collectibleSlug)
telegram.gifts.peer(peerId: selectedPeer, filter: giftFilter, sort: giftSort, count: 36)
telegram.gifts.peerCount(peerId: selectedPeer)
telegram.gifts.upgradeAttributes(giftId: upgradeGiftId)
```
</details>

## `telegram.localization`

| Метод | Режим | Аргументы | Где встречается |
|---|---|---|---|
| `countries` | once | langCode, forceUpdate | `23-themes-time-zones-and-localization` |
| `deepLinkInfo` | once | path | `21-message-by-link-and-username-resolver` |
| `preview` | once | identifier | `23-themes-time-zones-and-localization` |
| `suggestion` | once | languageCode, extractKeys | `23-themes-time-zones-and-localization` |

<details><summary>Примеры вызовов</summary>

```loom
telegram.localization.countries(langCode: langCode, forceUpdate: false)
telegram.localization.deepLinkInfo(path: deepLinkPath)
telegram.localization.preview(identifier: langCode)
telegram.localization.suggestion(languageCode: langCode, extractKeys: ["Common.OK", "Common.Cancel"])
```
</details>

## `telegram.messages`

| Метод | Режим | Аргументы | Где встречается |
|---|---|---|---|
| `activeLiveLocations` | live | — | `04-date-range-stats-and-charts` |
| `around` | live | peerId, messageId, count | `02-telegram-data` |
| `author` | once | id | `03-messages-on-a-day` |
| `byLink` | once | link | `21-message-by-link-and-username-resolver` |
| `context` | live | peerId, messageId, before, after | `25-power-analytics-search-and-threads` |
| `download` | once | messageId | `03-messages-on-a-day` |
| `failedGroup` | once | id | `04-date-range-stats-and-charts` |
| `findAtTime` | once | peerId, threadId, timestamp | `03-messages-on-a-day` |
| `forDay` | live | peerId, date, tzOffset, count, cursor | `03-messages-on-a-day` |
| `get` | once | id | `02-telegram-data` |
| `group` | live | messageId | `03-messages-on-a-day`, `09-shared-media-gallery` |
| `hasSavedPeers` | live | — | `19-saved-messages-tags` |
| `inRange` | live | peerId, from, to, count, cursor | `04-date-range-stats-and-charts` |
| `link` | once | peerId, messageId, isThread | `21-message-by-link-and-username-resolver` |
| `linkPreviews` | live | peerId, messageId, count, cursor | `25-power-analytics-search-and-threads` |
| `load` | progressive | messageIds | `02-telegram-data` |
| `locallyDeleted` | sync | ids | `04-date-range-stats-and-charts` |
| `lookupCorrelationId` | sync | correlationId | `04-date-range-stats-and-charts` |
| `media` | live | peerId, filter, count, cursor | `09-shared-media-gallery` |
| `mediaCounts` | live | peerId | `04-date-range-stats-and-charts`, `09-shared-media-gallery` |
| `peerLiveLocations` | live | peerId | `04-date-range-stats-and-charts` |
| `pinned` | live | peerId, count, cursor | `06-pinned-mentions-and-unread-inbox` |
| `reactors` | once | messageId, reaction, count, cursor | `26-power-insights-reactions-identity-and-ai` |
| `readReceipts` | once | messageId | `26-power-insights-reactions-identity-and-ai` |
| `readStats` | once | id | `03-messages-on-a-day` |
| `recentHashtags` | live | — | `05-filtered-search` |
| `remotelyDeleted` | sync | ids | `04-date-range-stats-and-charts` |
| `resolveLink` | once | slug | `21-message-by-link-and-username-resolver` |
| `savedPeerHead` | live | — | `19-saved-messages-tags` |
| `savedPeersCount` | live | — | `19-saved-messages-tags` |
| `search` | once | peerId, query, limit | `05-filtered-search` |
| `searchCount` | once | peerId, query | `05-filtered-search` |
| `searchHashtag` | once | hashtag, limit | `05-filtered-search` |
| `styleExample` | once | slug, num | `03-messages-on-a-day` |
| `summarize` | once | messageId, toLang | `26-power-insights-reactions-identity-and-ai` |
| `summary` | live | messageId | `03-messages-on-a-day` |
| `thread` | live | peerId, threadId, count, cursor | `10-forum-topics-and-threads` |
| `threadInfo` | live | peerId, threadId | `10-forum-topics-and-threads` |
| `threadTree` | live | peerId, rootMessageId, maxDepth, maxNodes | `25-power-analytics-search-and-threads` |
| `top` | live | peerId | `02-telegram-data` |
| `transcriptionLanguages` | once | peerId | `03-messages-on-a-day` |
| `translate` | once | messageId, toLang, tone | `26-power-insights-reactions-identity-and-ai` |
| `translationAvailability` | live | peerId | `03-messages-on-a-day` |
| `unseenCounters` | live | peerId | `06-pinned-mentions-and-unread-inbox` |
| `unseenMentions` | live | peerId, count, cursor | `06-pinned-mentions-and-unread-inbox` |
| `unseenReactions` | live | peerId, count, cursor | `06-pinned-mentions-and-unread-inbox` |
| `unseenReplies` | live | peerId, count, cursor | `06-pinned-mentions-and-unread-inbox` |
| `watch` | live | id | `02-telegram-data` |
| `window` | live | peerId, anchorId, count, cursor, direction | `25-power-analytics-search-and-threads` |

<details><summary>Примеры вызовов</summary>

```loom
telegram.messages.activeLiveLocations()
telegram.messages.around(peerId: selected, messageId: aroundAnchorId, count: 15)
telegram.messages.author(id: targetMessageId)
telegram.messages.byLink(link: linkInput)
telegram.messages.context(peerId: selectedPeer, messageId: anchorId, before: 5, after: 5)
telegram.messages.download(messageId: targetMessageId)
telegram.messages.failedGroup(id: checkMessageId)
telegram.messages.findAtTime(peerId: selected, threadId: nil, timestamp: 1793491200 + (selectedDay - 1) * 86400 + 43200 - tzOffset)
telegram.messages.forDay(peerId: selected, date: "2026-11-" + padStart(str(selectedDay), 2, "0"), tzOffset: tzOffset, count: 20, cursor: cursor)
telegram.messages.get(id: focusedMessageId)
telegram.messages.group(messageId: albumMessageId)
telegram.messages.hasSavedPeers()
telegram.messages.inRange(peerId: selected, from: rangeFrom, to: rangeTo, count: 100, cursor: rangeCursor)
telegram.messages.link(peerId: exportPeerId, messageId: exportMessageId, isThread: false)
telegram.messages.linkPreviews(peerId: selectedPeer, messageId: nil, count: 10, cursor: nil)
telegram.messages.load(messageIds: loadIds)
telegram.messages.locallyDeleted(ids: [checkMessageId])
telegram.messages.lookupCorrelationId(correlationId: correlationId)
telegram.messages.media(peerId: selected, filter: mediaFilter, count: 30, cursor: mediaCursor)
telegram.messages.mediaCounts(peerId: selected)
telegram.messages.peerLiveLocations(peerId: selected)
telegram.messages.pinned(peerId: selected, count: 20, cursor: pinnedCursor)
telegram.messages.reactors(messageId: targetMessage, reaction: nil, count: 20, cursor: nil)
telegram.messages.readReceipts(messageId: targetMessage)
telegram.messages.readStats(id: targetMessageId)
telegram.messages.recentHashtags()
telegram.messages.remotelyDeleted(ids: [checkMessageId])
telegram.messages.resolveLink(slug: slugInput)
telegram.messages.savedPeerHead()
telegram.messages.savedPeersCount()
telegram.messages.search(peerId: inSelectedChat ? selectedPeer : nil, query: query == "" ? nil : query, limit: 15)
telegram.messages.searchCount(peerId: inSelectedChat ? selectedPeer : nil, query: query == "" ? nil : query)
telegram.messages.searchHashtag(hashtag: hashtag, limit: 15)
telegram.messages.styleExample(slug: styleSlug, num: 0)
telegram.messages.summarize(messageId: targetMessage, toLang: targetLang)
telegram.messages.summary(messageId: targetMessageId)
telegram.messages.thread(peerId: selected, threadId: threadId, count: 20, cursor: threadCursor)
telegram.messages.threadInfo(peerId: selected, threadId: threadId)
telegram.messages.threadTree(peerId: selectedPeer, rootMessageId: rootId, maxDepth: 4, maxNodes: 60)
telegram.messages.top(peerId: selected)
telegram.messages.transcriptionLanguages(peerId: selected)
telegram.messages.translate(messageId: targetMessage, toLang: targetLang, tone: "neutral")
telegram.messages.translationAvailability(peerId: selected)
telegram.messages.unseenCounters(peerId: selected)
telegram.messages.unseenMentions(peerId: selected, count: 20, cursor: mentionsCursor)
telegram.messages.unseenReactions(peerId: selected, count: 20, cursor: reactionsCursor)
telegram.messages.unseenReplies(peerId: selected, count: 20, cursor: nil)
telegram.messages.watch(id: focusedMessageId)
telegram.messages.window(peerId: selectedPeer, anchorId: rootId, count: 25, cursor: nil, direction: "around")
```
</details>

## `telegram.profile`

| Метод | Режим | Аргументы | Где встречается |
|---|---|---|---|
| `collectibleUsername` | once | username | `26-power-insights-reactions-identity-and-ai` |
| `commonChats` | live | peerId, count | `08-peer-profile-and-members` |
| `dismissedSuggestions` | live | — | `23-themes-time-zones-and-localization` |
| `findChannel` | once | channelId | `11-channels-discovery-and-feed` |
| `info` | live | peerId | `08-peer-profile-and-members` |
| `notificationSounds` | live | — | `23-themes-time-zones-and-localization` |
| `peer` | live | id | `08-peer-profile-and-members` |
| `photos` | once | peerId | `08-peer-profile-and-members` |
| `presence` | live | peerId | `08-peer-profile-and-members` |
| `resolveUsername` | progressive | name | `21-message-by-link-and-username-resolver` |
| `savedMusicIds` | live | — | `09-shared-media-gallery` |
| `searchRemotePeers` | once | query | `21-message-by-link-and-username-resolver` |
| `self` | live | — | `08-peer-profile-and-members` |
| `similarity` | once | peerId, count | `26-power-insights-reactions-identity-and-ai` |
| `supportId` | once | — | `23-themes-time-zones-and-localization` |
| `timeZones` | live | — | `23-themes-time-zones-and-localization` |
| `usernameAvailability` | once | name | `21-message-by-link-and-username-resolver` |
| `usernames` | live | peerId | `26-power-insights-reactions-identity-and-ai` |
| `validateUsername` | progressive | name | `21-message-by-link-and-username-resolver` |

<details><summary>Примеры вызовов</summary>

```loom
telegram.profile.collectibleUsername(username: "loomui")
telegram.profile.commonChats(peerId: selected, count: 30)
telegram.profile.dismissedSuggestions()
telegram.profile.findChannel(channelId: lookupChannelId)
telegram.profile.info(peerId: selected)
telegram.profile.notificationSounds()
telegram.profile.peer(id: selected)
telegram.profile.photos(peerId: selected)
telegram.profile.presence(peerId: selected)
telegram.profile.resolveUsername(name: username)
telegram.profile.savedMusicIds()
telegram.profile.searchRemotePeers(query: username)
telegram.profile.self()
telegram.profile.similarity(peerId: selectedPeer, count: 10)
telegram.profile.supportId()
telegram.profile.timeZones()
telegram.profile.usernameAvailability(name: username)
telegram.profile.usernames(peerId: selectedPeer)
telegram.profile.validateUsername(name: username)
```
</details>

## `telegram.reactions`

| Метод | Режим | Аргументы | Где встречается |
|---|---|---|---|
| `available` | live | — | `14-peer-packs-inline-stickers-and-reactions` |
| `messageEffects` | live | — | `14-peer-packs-inline-stickers-and-reactions` |
| `sendAsChannels` | once | useLocalCache | `14-peer-packs-inline-stickers-and-reactions` |

<details><summary>Примеры вызовов</summary>

```loom
telegram.reactions.available()
telegram.reactions.messageEffects()
telegram.reactions.sendAsChannels(useLocalCache: true)
```
</details>

## `telegram.savedMessages`

| Метод | Режим | Аргументы | Где встречается |
|---|---|---|---|
| `messages` | live | tag, count, cursor | `19-saved-messages-tags` |
| `tagCounts` | live | — | `19-saved-messages-tags` |
| `tags` | live | — | `19-saved-messages-tags` |

<details><summary>Примеры вызовов</summary>

```loom
telegram.savedMessages.messages(tag: activeTag, count: 25, cursor: cursor)
telegram.savedMessages.tagCounts()
telegram.savedMessages.tags()
```
</details>

## `telegram.search`

| Метод | Режим | Аргументы | Где встречается |
|---|---|---|---|
| `chats` | once | query, scope | `05-filtered-search` |
| `count` | once | query, filter, peerId | `05-filtered-search` |
| `gifs` | once | query, cursor | `12-sticker-emoji-and-gif-search` |
| `hashtag` | once | hashtag, peerId, count, cursor | `05-filtered-search` |
| `messages` | once | query, filter, peerId, count, cursor, fromPeerId, minDate, maxDate, scope, folderId | `05-filtered-search` |
| `ranked` | once | query, peerIds, filter, minDate, maxDate, count, cursor | `25-power-analytics-search-and-threads` |

<details><summary>Примеры вызовов</summary>

```loom
telegram.search.chats(query: query, scope: scope)
telegram.search.count(query: query == "" ? nil : query, filter: filterKind, peerId: inSelectedChat ? selectedPeer : nil)
telegram.search.gifs(query: query, cursor: gifCursor)
telegram.search.hashtag(hashtag: hashtag, peerId: inSelectedChat ? selectedPeer : nil, count: 20, cursor: hashtagCursor)
telegram.search.messages(query: query == "" ? nil : query, filter: filterKind, peerId: inSelectedChat ? selectedPeer : nil, count: 20, cursor: searchCursor, fromPeerId: nil, minDate: nil, maxDate: nil, scope: scope, folderId: nil)
telegram.search.ranked(query: searchQuery, peerIds: nil, filter: "all", minDate: nil, maxDate: nil, count: 15, cursor: nil)
```
</details>

## `telegram.stars`

| Метод | Режим | Аргументы | Где встречается |
|---|---|---|---|
| `balance` | live | — | `17-gifts-and-stars-balance` |
| `transactions` | once | direction, cursor, count | `17-gifts-and-stars-balance` |

<details><summary>Примеры вызовов</summary>

```loom
telegram.stars.balance()
telegram.stars.transactions(direction: "all", cursor: nil, count: 20)
```
</details>

## `telegram.stats`

| Метод | Режим | Аргументы | Где встречается |
|---|---|---|---|
| `canView` | live | peerId | `20-admin-statistics` |
| `channel` | live | peerId | `20-admin-statistics` |
| `group` | live | peerId | `20-admin-statistics` |
| `message` | live | messageId | `20-admin-statistics` |

<details><summary>Примеры вызовов</summary>

```loom
telegram.stats.canView(peerId: selectedPeer)
telegram.stats.channel(peerId: selectedPeer)
telegram.stats.group(peerId: selectedPeer)
telegram.stats.message(messageId: messageId)
```
</details>

## `telegram.stickers`

| Метод | Режим | Аргументы | Где встречается |
|---|---|---|---|
| `archivedPacks` | once | namespace | `13-sticker-and-emoji-pack-explorer` |
| `cachedPack` | progressive | reference, forceRemote | `13-sticker-and-emoji-pack-explorer` |
| `emojiCategories` | live | kind | `12-sticker-emoji-and-gif-search` |
| `featuredPacks` | live | — | `13-sticker-and-emoji-pack-explorer` |
| `greeting` | once | — | `12-sticker-emoji-and-gif-search` |
| `inlineFiles` | once | fileIds | `14-peer-packs-inline-stickers-and-reactions` |
| `installedItems` | live | namespace | `13-sticker-and-emoji-pack-explorer` |
| `isGifSaved` | live | id | `12-sticker-emoji-and-gif-search` |
| `isSaved` | live | id | `12-sticker-emoji-and-gif-search` |
| `loadPack` | progressive | reference, forceActualized, ignoreCache | `13-sticker-and-emoji-pack-explorer` |
| `localInlineFiles` | once | fileIds | `14-peer-packs-inline-stickers-and-reactions` |
| `myPacks` | once | — | `13-sticker-and-emoji-pack-explorer` |
| `packs` | live | namespace | `12-sticker-emoji-and-gif-search` |
| `peerEmojiPack` | live | peerId | `14-peer-packs-inline-stickers-and-reactions` |
| `peerPack` | live | peerId | `14-peer-packs-inline-stickers-and-reactions` |
| `recent` | live | — | `12-sticker-emoji-and-gif-search` |
| `saved` | live | — | `12-sticker-emoji-and-gif-search` |
| `savedGifs` | live | — | `12-sticker-emoji-and-gif-search` |
| `search` | progressive | query, emoticon, inputLanguageCode, scope | `12-sticker-emoji-and-gif-search` |
| `searchEmoji` | progressive | query, emoticon, inputLanguageCode | `12-sticker-emoji-and-gif-search` |
| `searchEmojiKeywords` | once | inputLanguageCode, query, completeMatch | `12-sticker-emoji-and-gif-search` |
| `searchEmojiPacks` | live | query | `13-sticker-and-emoji-pack-explorer` |
| `searchPacks` | live | query | `13-sticker-and-emoji-pack-explorer` |
| `searchRemoteEmojiPacks` | once | query | `13-sticker-and-emoji-pack-explorer` |
| `searchRemotePacks` | once | query | `13-sticker-and-emoji-pack-explorer` |
| `suggestPackName` | once | title | `14-peer-packs-inline-stickers-and-reactions` |
| `validatePackName` | progressive | shortName | `14-peer-packs-inline-stickers-and-reactions` |

<details><summary>Примеры вызовов</summary>

```loom
telegram.stickers.archivedPacks(namespace: namespace)
telegram.stickers.cachedPack(reference: selectedShortName, forceRemote: false)
telegram.stickers.emojiCategories(kind: emojiKind)
telegram.stickers.featuredPacks()
telegram.stickers.greeting()
telegram.stickers.inlineFiles(fileIds: fileIds)
telegram.stickers.installedItems(namespace: namespace)
telegram.stickers.isGifSaved(id: inspectMediaId)
telegram.stickers.isSaved(id: inspectMediaId)
telegram.stickers.loadPack(reference: selectedShortName, forceActualized: false, ignoreCache: false)
telegram.stickers.localInlineFiles(fileIds: fileIds)
telegram.stickers.myPacks()
telegram.stickers.packs(namespace: "stickers")
telegram.stickers.peerEmojiPack(peerId: selected)
telegram.stickers.peerPack(peerId: selected)
telegram.stickers.recent()
telegram.stickers.saved()
telegram.stickers.savedGifs()
telegram.stickers.search(query: query, emoticon: ["😺"], inputLanguageCode: "en", scope: "all")
telegram.stickers.searchEmoji(query: query, emoticon: ["😺"], inputLanguageCode: "en")
telegram.stickers.searchEmojiKeywords(inputLanguageCode: "en", query: query, completeMatch: false)
telegram.stickers.searchEmojiPacks(query: packQuery)
telegram.stickers.searchPacks(query: packQuery)
telegram.stickers.searchRemoteEmojiPacks(query: packQuery)
telegram.stickers.searchRemotePacks(query: packQuery)
telegram.stickers.suggestPackName(title: packTitle)
telegram.stickers.validatePackName(shortName: shortName)
```
</details>

## `telegram.stories`

| Метод | Режим | Аргументы | Где встречается |
|---|---|---|---|
| `allUploadProgress` | live | — | `16-story-upload-monitor` |
| `get` | once | peerId, id | `15-stories-viewer-list` |
| `link` | once | peerId, id | `15-stories-viewer-list` |
| `peerActive` | live | peerId | `15-stories-viewer-list` |
| `peerArchive` | live | peerId | `15-stories-viewer-list` |
| `peerPinned` | live | peerId | `15-stories-viewer-list` |
| `peerReady` | live | id, minId | `15-stories-viewer-list` |
| `peerStats` | live | peerId | `15-stories-viewer-list` |
| `pendingId` | sync | peerId, stableId | `16-story-upload-monitor` |
| `pendingUploads` | live | — | `16-story-upload-monitor` |
| `sendAsChannels` | once | — | `15-stories-viewer-list` |
| `sendAsPeers` | once | peerId | `15-stories-viewer-list` |
| `subscriptions` | live | isHidden, tempKeepNewlyArchived | `15-stories-viewer-list` |
| `uploadEvents` | live | — | `16-story-upload-monitor` |
| `uploadProgress` | live | stableId | `16-story-upload-monitor` |

<details><summary>Примеры вызовов</summary>

```loom
telegram.stories.allUploadProgress()
telegram.stories.get(peerId: selectedPeer, id: storyId)
telegram.stories.link(peerId: selectedPeer, id: storyId)
telegram.stories.peerActive(peerId: selectedPeer)
telegram.stories.peerArchive(peerId: selectedPeer)
telegram.stories.peerPinned(peerId: selectedPeer)
telegram.stories.peerReady(id: selectedPeer, minId: 1)
telegram.stories.peerStats(peerId: selectedPeer)
telegram.stories.pendingId(peerId: selectedPeer, stableId: stableId)
telegram.stories.pendingUploads()
telegram.stories.sendAsChannels()
telegram.stories.sendAsPeers(peerId: selectedPeer)
telegram.stories.subscriptions(isHidden: showHidden, tempKeepNewlyArchived: false)
telegram.stories.uploadEvents()
telegram.stories.uploadProgress(stableId: stableId)
```
</details>

## `telegram.themes`

| Метод | Режим | Аргументы | Где встречается |
|---|---|---|---|
| `chatThemes` | progressive | forceUpdate, onlyCached | `23-themes-time-zones-and-localization` |
| `list` | progressive | forceUpdate | `23-themes-time-zones-and-localization` |
| `wallpapers` | progressive | forceUpdate | `23-themes-time-zones-and-localization` |

<details><summary>Примеры вызовов</summary>

```loom
telegram.themes.chatThemes(forceUpdate: false, onlyCached: true)
telegram.themes.list(forceUpdate: false)
telegram.themes.wallpapers(forceUpdate: false)
```
</details>
