# LEVIATHAN Clip

**Программа для Windows 10 и 11, которая сама режет стримы на вертикальные клипы** для TikTok, Shorts и Reels. Находит перестрелки, ценные находки и смешные моменты, ставит вебку сверху, игру снизу и субтитры.

[Скачать](../../releases/latest) · [Как пользоваться](#как-пользоваться) · [Проверить файл](#скачать-и-проверить) · [English](#english)

![Готовые клипы](docs/clips.png)

## Что умеет

| Раздел | Функции |
|---|---|
| **Поиск моментов** | Перестрелки находит по звуку выстрелов, ценные предметы по твоим словам, приколы по громкости и речи. С ключом ИИ отличает живых игроков от ботов |
| **Русская речь** | Модель GigaAM-v4 работает на твоём компьютере и не занимает видеокарту. Для других языков есть Whisper |
| **Вебка** | Находит окно вебки сама, без ключей и интернета |
| **Субтитры** | Четыре стиля, свой шрифт и цвета, правка слов прямо в карточке клипа |
| **Монтаж** | Зум на килле, затравка с белой вспышкой в начале, вырезка пауз, запикивание мата, своя музыка и своя заставка в конце |
| **Обрезка** | Сдвиг начала и конца с кадрами в этих точках |
| **Поиск по стриму** | Напиши слово, например «краснуха», и сделай клип с этого места |
| **Топ** | Склеивает выбранные клипы в подборку, самый сильный последним |
| **Прямой эфир** | Режет клипы во время стрима, следит за громкостью и чатом Twitch |
| **Форматы** | 9:16, 16:9, 1:1, 4:5. Монтаж на видеокарте NVIDIA или на процессоре |
| **Источники** | Файлы с компьютера, ссылки Twitch, YouTube, Kick |

Водяных знаков и ограничений нет.

## Как пользоваться

### Установка

1. Скачай `LEVIATHAN-Clip-Setup.exe` со страницы [Releases](../../releases/latest).
2. Запусти. Если Windows пишет «Неизвестный издатель», сначала [проверь файл](#скачать-и-проверить), потом нажми «Подробнее» → «Выполнить в любом случае». У программы нет платной цифровой подписи.
3. Выбери диск, где много места: клипы лежат в папке программы.
4. Модель русской речи (250 МБ) скачается сама.

### Первые клипы

1. Вкладка «Нарезка» → «Выбрать записи на ПК». Можно вставить ссылку на запись.
2. Подожди. Этап, проценты и оставшееся время видны в задаче.
3. Готовые клипы появятся на вкладке «Клипы».

![Вкладка «Нарезка»](docs/home.png)

### Правка клипа

- **Субтитры:** исправь слова, время каждого слова сохранится. Там же выключаются субтитры и зум для этого клипа.
- **Обрезка:** двигай начало и конец ползунками.
- **Музыка:** «+ трек», выбери файл, громкость и место старта.
- После правки нажми «Применить».

### Вебка и кадр

Вебку программа ищет сама. Если ошиблась, выключи «Искать вебку самой» в настройках и обведи её мышкой на кадре. Справа сразу видно, что получится.

![Настройка кадра](docs/frame.png)

### ИИ (по желанию)

Без ключа программа находит бои по выстрелам, но не всегда понимает, игрок это или бот. С ключом Claude, Gemini или OpenAI она смотрит кадры боя, отбрасывает ботов и придумывает заголовки. Настройки → «ИИ» → сервис и ключ. Запросы оплачиваются по тарифам сервиса.

### Прямой эфир

Вставь ссылку на канал и нажми «Старт». Клипы сохраняются сами, а кнопка «Клип!» забирает последние секунды.

## Скачать и проверить

Скачивай программу **только** со страницы [Releases](../../releases/latest).

> [!IMPORTANT]
> **Перед запуском сверь SHA-256.** Если файл изменён хоть на один байт, отпечаток будет другим.

**SHA-256 файла `LEVIATHAN-Clip-Setup.exe`, версия <!--ver-->1.0.2<!--/ver-->:**

<code><!--sha-->95ae3fe7aca080e275e43f38f9b8c63f741b9321c3a0dc0bb209a457387da570<!--/sha--></code>

1. Открой папку, куда скачал файл.
2. Зажми **Shift**, нажми правой кнопкой по пустому месту и выбери **«Открыть в терминале»** или «Открыть окно PowerShell здесь».
3. Вставь команду и нажми Enter:

   ```powershell
   Get-FileHash .\LEVIATHAN-Clip-Setup.exe
   ```

4. Сравни строку **Hash** с отпечатком выше. Большие и маленькие буквы значения не имеют.

✅ Совпадает: файл оригинальный.

❌ Не совпадает: файл изменён, повреждён или это другая версия. Не запускай его и скачай заново.

## Что уходит в интернет

| Что | Куда |
|---|---|
| Ссылка на запись | Twitch, YouTube или Kick, откуда она скачивается |
| Кадры и часть расшифровки, если включён ИИ | Выбранный тобой сервис ИИ, по твоему ключу |
| Модель речи, один раз | Скачивается с Hugging Face |
| Проверка новой версии | GitHub |

Записи, голос и клипы остаются на твоём компьютере. Ключ ИИ зашифрован средствами Windows.

## Если что-то не так

- Подробности лежат в настройках, в разделе «Журнал», и в файлах `data\app.log` и `data\error.log` в папке программы.
- Клипы и настройки лежат в папке `data`. Обновление их не трогает, при удалении программа спросит отдельно.

## Обратная связь

Об ошибках и идеях пиши в [Issues](../../issues).

Автор: **KASSIDY** · [Twitch](https://twitch.tv/kassidyTV) · [YouTube](https://youtube.com/@kassidyTTV) · [TikTok](https://tiktok.com/@kassidyTV) · [Telegram](https://t.me/kassidytv)

## Лицензия

Программа бесплатна для личного использования, в том числе на каналах с монетизацией. Изменять её, распространять изменённые копии, перевыкладывать и продавать без разрешения автора нельзя. Подробно: [LICENSE.txt](LICENSE.txt), сторонние компоненты: [THIRD-PARTY.txt](THIRD-PARTY.txt).

---

# English

**A Windows 10 and 11 program that cuts streams into vertical clips** for TikTok, Shorts and Reels. It finds firefights, rare loot and funny moments, puts the webcam on top, the game below, and adds subtitles. The interface is in Russian.

## Features

| Section | What it does |
|---|---|
| **Moment search** | Firefights by the sound of shots, rare loot by your words, funny moments by loudness and speech. With an AI key it tells live players from bots |
| **Russian speech** | GigaAM-v4 runs on your computer and leaves the graphics card free. Whisper covers other languages |
| **Webcam** | Finds the webcam window by itself, with no keys or internet |
| **Subtitles** | Four styles, your own font and colours, word editing right on the clip card |
| **Editing** | Kill zoom, a teaser with a white flash, pause removal, swear bleeping, your music and your outro |
| **Trimming** | Move the start and end with frame previews |
| **Stream search** | Type a word and make a clip from that spot |
| **Top** | Joins the selected clips into a compilation, the strongest one last |
| **Live** | Cuts clips during a stream, following loudness and Twitch chat |
| **Formats** | 9:16, 16:9, 1:1, 4:5. Renders on an NVIDIA card or on the processor |
| **Sources** | Files on your computer, Twitch, YouTube and Kick links |

No watermarks, no limits.

## How to use

1. Download `LEVIATHAN-Clip-Setup.exe` from [Releases](../../releases/latest) and run it. If Windows says "Unknown publisher", [verify the file](#download-and-verify) first, then click "More info" → "Run anyway". The program has no paid digital signature.
2. Choose a drive with plenty of space: clips are stored in the program folder. The Russian speech model (250 MB) downloads by itself.
3. Open «Нарезка» (Cutting) → «Выбрать записи на ПК» (Choose recordings), or paste a link.
4. Finished clips appear in «Клипы» (Clips). There you can edit words («Субтитры»), trim («Обрезка») and add music («+ трек»). Click «Применить» (Apply) afterwards.
5. Optional: add a Claude, Gemini or OpenAI key in «Настройки» (Settings) → «ИИ». The program will then check fights by frames and write headlines. The service bills you at its own rates.
6. For live clipping, open «Прямой эфир», paste your channel link and click «Старт».

## Download and verify

Download the program **only** from [Releases](../../releases/latest).

> [!IMPORTANT]
> **Check the SHA-256 before running the file.** If even one byte has changed, the fingerprint will be different.

**SHA-256 of `LEVIATHAN-Clip-Setup.exe`, version <!--ver-->1.0.2<!--/ver-->:**

<code><!--sha-->95ae3fe7aca080e275e43f38f9b8c63f741b9321c3a0dc0bb209a457387da570<!--/sha--></code>

1. Open the folder with the downloaded file.
2. Hold **Shift**, right-click an empty space and choose **"Open in Terminal"** or "Open PowerShell window here".
3. Paste the command and press Enter:

   ```powershell
   Get-FileHash .\LEVIATHAN-Clip-Setup.exe
   ```

4. Compare the **Hash** line with the fingerprint above. Letter case does not matter.

✅ It matches: the file is original.

❌ It does not match: the file is damaged, altered or a different version. Do not run it, download it again.

## What goes online

| What | Where |
|---|---|
| The recording link | Twitch, YouTube or Kick, to download it |
| Frames and part of the transcript, if AI is on | The AI service you chose, with your key |
| The speech model, once | Downloaded from Hugging Face |
| Update checks | GitHub |

Recordings, voice and clips stay on your computer. The AI key is encrypted by Windows.

## Feedback

Report bugs and share ideas in [Issues](../../issues). Logs are in the program folder: `data\app.log` and `data\error.log`.

## License

The program is free for personal use, including on monetised channels. Modifying it, distributing modified copies, re-uploading or selling it without the author's permission is not allowed. Full text: [LICENSE.txt](LICENSE.txt), third-party components: [THIRD-PARTY.txt](THIRD-PARTY.txt).
