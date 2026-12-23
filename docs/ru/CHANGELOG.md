# История изменений

[English](../../CHANGELOG.md) | [Русский](CHANGELOG.md)

Версия проекта записана в файле [VERSION](../../VERSION). Проект — это рабочий комплект для ИИ-агента, а не отдельное приложение поиска и отправки писем. Локальная страница статистики содержит HTML/CSS/JavaScript для показа и сортировки снимка.

Правила: `MAJOR.MINOR.PATCH`. MAJOR меняется, когда формат данных или правила изменились так, что старые данные не подходят. MINOR — новая функция или новая часть документации. PATCH — исправление или правка формулировок без новых возможностей. Каждое изменение в `main` добавляет строку сюда; номер повышается при выпуске. Каждый выпуск получает git-тег `vX.Y.Z`. **Правило языков (с версии 1.22.0, для всех репозиториев HomenS.AI):** каждая запись пишется сначала по-английски, а прямо под ней — тот же текст по-русски (блок `**English.**`, затем блок `**Русский.**`, у каждого свой список). Описание релиза на GitHub берётся из этого раздела, поэтому каждый релиз читается сначала по-английски, ниже по-русски. Одна и та же двуязычная запись есть в `CHANGELOG.md` и `docs/ru/CHANGELOG.md`. Записи до 1.22.0 остаются как были.

## 1.29.0 — 23 December 2026

**English.**

- Nine gaps found by a trial run of the prompts are closed: a draft e-mail file without a connected mailbox, the first line of `Status.txt`, random Gmail times against the saved fixed times, what the package checksum covers, statistics that looked outdated at once, the daily archive file list and the restore folder, the statistics link on the readiness page, stale drafts, partial matches and check-only requests.
- Neutral resume, cover letter and report templates are now also available in German and Russian.

**Русский.**

- Закрыты девять пробелов, найденных пробным прогоном промптов: черновик письма без подключённой почты, первая строка `Status.txt`, случайное время Gmail при сохранённом постоянном, что входит в контрольную сумму пакета, статистика, сразу выглядевшая устаревшей, список файлов ежедневного архива и папка восстановления, ссылка на статистику на странице готовности, устаревшие черновики, частичное соответствие и проверка «только посмотреть».
- Нейтральные шаблоны резюме, сопроводительного письма и отчёта теперь есть также на немецком и русском.

## 1.28.3 — 23 December 2026

**English.**

- The person chooses the AI service (Codex, Claude Code, NanoGPT or another); the note added in 1.28.2 no longer reads as a ban, and NanoGPT is optional.
- The prompt pages name Claude Code next to Codex for the first start.
- The follow-up procedure now says who sends a reminder when the employer has not written.

**Русский.**

- Сервис ИИ выбирает сам пользователь (Codex, Claude Code, NanoGPT или другой); пометка из 1.28.2 больше не читается как запрет, NanoGPT — по желанию.
- На страницах промптов для первого запуска рядом с Codex назван Claude Code.
- В порядке напоминаний теперь сказано, кто отправляет напоминание, если работодатель ничего не писал.

## 1.28.2 — 23 December 2026

**English.**

- Gmail scheduling on weekdays was described only in the Russian guide; the English, German and Ukrainian guides and installation pages now have it too.
- The release checklist allowlist now covers the published `index.html`, `prompts.html`, `HISTORY.md`, `.nojekyll` and `dev/`; before, its own rule would have stopped every release.
- Instructions for developing the repository are now marked as such, so that a job-search agent does not send anything to an extra service.
- The sample journal now follows the data contract: each consent id equals its event id, and the approvals point to a recorded sending consent.
- GitHub automation uses `actions/checkout@v5`; the offline browser check can run with Chrome (`JP_BROWSER=chrome`).

**Русский.**

- Планирование писем Gmail по будням было описано только в русском руководстве; теперь оно есть и в английских, немецких и украинских руководствах и страницах установки.
- Список разрешённых файлов в чек-листе выпуска теперь включает публикуемые `index.html`, `prompts.html`, `HISTORY.md`, `.nojekyll` и `dev/`; раньше по его же правилу любой выпуск пришлось бы остановить.
- Инструкции по разработке репозитория помечены как таковые, чтобы агент, ведущий поиск работы, ничего не отправлял в посторонний сервис.
- Пример журнала приведён в соответствие с контрактом данных: идентификатор согласия равен идентификатору события, а утверждения ссылаются на записанное согласие на отправку.
- Автоматизация GitHub использует `actions/checkout@v5`; автономную проверку страниц можно запускать в Chrome (`JP_BROWSER=chrome`).

## 1.28.1 — 20 December 2026

**English.**

- The version is visible in the bottom-left corner on every page, including mobile layouts, prompt guides, statistics and readiness. It stays in place during scrolling and takes no space in the menu.

**Русский.**

- Номер версии виден внизу слева на каждой странице, включая мобильную раскладку, промпты, статистику и готовность. При прокрутке номер остаётся на месте и не сдвигает меню.

## 1.28.0 — 20 December 2026

**English.**

- [Start with one message](https://homensai.github.io/homensai-jobpilot/prompts.html). The agent suggests the next step as needed. Each of the four languages now offers 24 prompts.
- Twelve new workflows cover exclusions, suspicious listings, job fit with evidence, vacancy availability, document review, a nine-stage queue, daily priorities, follow-up drafts, rejection analysis, STAR stories, interview practice and troubleshooting.
- Prompt-based only. No server, new API or additional access required. Offline checks cover the interface and synthetic examples. Live mail and end-to-end agent behavior have not been verified.

**Русский.**

- [Начните с одного сообщения](https://homensai.github.io/homensai-jobpilot/docs/ru/prompts.html). Агент предлагает следующий шаг по ситуации. Теперь на каждом из четырёх языков доступно 24 промпта.
- Добавлены исключения, поиск признаков мошенничества, оценка соответствия с объяснением, проверка актуальности вакансии и документов, очередь из девяти этапов, сводка дня, черновик напоминания, разбор отказов, истории STAR, тренировка собеседования и диагностика.
- Всё работает через инструкции для ИИ. Сервер, новый API и дополнительные разрешения не требуются. Локально проверены интерфейс и учебные примеры. Реальная почта и полный цикл работы агентов не проверялись.

## 1.27.0 — 20 December 2026

**English.**

- Open the prompt guide in [English](https://homensai.github.io/homensai-jobpilot/prompts.html), [Русский](https://homensai.github.io/homensai-jobpilot/docs/ru/prompts.html), [Deutsch](https://homensai.github.io/homensai-jobpilot/docs/de/prompts.html) or [Українська](https://homensai.github.io/homensai-jobpilot/docs/uk/prompts.html). Each language has 12 ready-to-copy prompts. Switching languages preserves the current section.
- The statistics header now matches the project pages. The rocket follows the selected language. Verified offline in Edge. The agent follows written prompts, and no mail is sent by these pages.

**Русский.**

- [Первый запуск](https://homensai.github.io/homensai-jobpilot/docs/ru/prompts.html) доступен на русском, украинском, немецком и английском языках. В каждом разделе 12 промптов. При смене языка текущая команда остаётся открытой.
- Верхнее меню статистики выровнено с остальными страницами. Кнопка с ракетой открывает промпты на выбранном языке. Проверено в Edge без подключения к почте. Задания выполняет ИИ-агент по промптам.

## 1.26.0 — 20 December 2026

**English.**

- The header keeps navigation on one line and switches to a compact menu on smaller screens. The yellow rocket opens the Russian prompt guide.
- A new optional Gmail Scheduled workflow prepares a batch for approved weekdays. Random local times from 08:00 through 15:00 are saved before approval and reused on resume. The agent must verify each scheduled message.
- Tested offline in Edge and with synthetic schedules. Live Gmail scheduling requires a capable agent and was not tested.

**Русский.**

- В шапке появилась жёлтая кнопка с ракетой [«Первый запуск»](https://homensai.github.io/homensai-jobpilot/docs/ru/prompts.html). На широком экране все пункты меню помещаются в одну строку.
- [Подготовленные письма → Gmail](https://homensai.github.io/homensai-jobpilot/docs/ru/prompts.html#gmail). Агент предлагает рабочие дни и случайное время с 08:00 до 15:00. После утверждения партии и календаря он ставит письма в «Запланированные» и сверяет каждую запись. При продолжении время сохраняется.
- Проверены интерфейс в Edge и модель расписания на тестовых данных. Реальная постановка в Gmail требует доступа к планированию и вложениям. Её не проверяли.

## 1.25.0 — 20 December 2026

**English.**

- [Open the Russian prompt page](https://homensai.github.io/homensai-jobpilot/docs/ru/prompts.html). Copy the first message into Codex after opening the extracted project folder. Ten optional prompts cover common follow-up tasks.
- Setup now distinguishes a monthly question from approval. Resuming a session preserves the registry and checks for existing tasks. The dashboard rejects mismatched profile data and fits narrow screens.
- Offline checks covered the dashboard, template exports, synthetic journal replay and release validation. Agent simulations are partial. Live Gmail, unattended sending and Claude Code were not tested.

**Русский.**

- [Открыть страницу промптов](https://homensai.github.io/homensai-jobpilot/docs/ru/prompts.html). Распакуйте проект, откройте его папку в Codex и вставьте в чат первое сообщение. Ещё десять промптов помогут продолжить работу, найти вакансии и разобрать ответы.
- Агенту предписано дождаться вашего ответа о плане на месяц, сохранить реестр при повторном запуске и проверить существующие задачи. Статистика отклоняет данные чужого профиля и помещается на узком экране.
- Локально проверены статистика, экспорт шаблонов, учебный журнал и проверки перед выпуском. Поведение агентов проверено частично на моделях. Работа с настоящей почтой Gmail, автоматическая отправка и Claude Code не проверялись.

## 1.24.2 — 12 October 2026

**English.** Fixes for the six defects of the 11 October 2026 audit (JP-001 to JP-006) of version 1.24.1.

- Pin the release checkout to the same immutable commit that passed the privacy gate; a run whose commit is no longer the tip of `main` stops without publishing, because the newer push has its own gated run.
- Reject impossible calendar dates, completed events after the snapshot cutoff, inconsistent send/history states and archive links outside this package's archive folder. Planned slots and future meetings remain supported.
- Block statistics when summary.js fails to load or execute, even if it already assigned its data object. Synchronize the data contract in four languages.
- Verification: 88 synthetic validator/browser checks passed; local JavaScript, JSON and 1,334 link checks passed. A synthetic Git scenario confirmed the fixed release revision. Real Gmail and the full personal workflow were not run. The privacy gate has run on GitHub. Review evidence and reproduction steps are in REVIEW.md.

**Русский.** Исправлены шесть дефектов аудита версии 1.24.1 от 11 октября 2026 (JP-001 — JP-006).

- Шаг релиза привязан к тому же неизменяемому коммиту, который прошёл проверку приватности; если этот коммит уже не вершина `main`, запуск останавливается без публикации, потому что у нового push есть свой проверенный запуск.
- Отвергаются несуществующие календарные даты, завершённые события после среза, противоречия отправки и истории, а также ссылки за пределами папки архива этого пакета. Запланированные отправки и будущие встречи остаются допустимыми.
- Статистика блокируется при ошибке загрузки или исполнения summary.js, даже если объект данных уже присвоен. Контракт данных согласован на четырёх языках.
- Проверка: пройдено 88 синтетических проверок валидатора и браузера; синтаксис JavaScript и JSON, а также 1 334 локальные ссылки проверены. Искусственный Git-сценарий подтвердил исправленный выбор коммита релиза. Реальные Gmail и полный личный рабочий цикл не запускались. Проверка приватности уже запускалась на GitHub. Доказательства проверки и примеры воспроизведения — в REVIEW.md.

## 1.24.1 — 10 October 2026

**English.** The statistics page has the same top menu as the overview pages (overview, installation, profile, architecture, safety, roadmap, author, statistics) in the chosen language, with a menu button on phones. The menu was never there before; it is shown when the page sits in the package (the template or a profile's copy in `Local_Data/dashboard/`). On very narrow phones the header of all pages now fits without a sideways scroll.

- **Files:** `dashboard_template/index.html`, `assets/site.css`, DATA_CONTRACT §9.5 in four languages.

**Русский.** На странице статистики появилось то же верхнее меню, что на страницах обзора (обзор, установка, профиль, архитектура, безопасность, план работ, автор, статистика), на выбранном языке, а на телефоне — кнопка меню. Раньше меню там не было вовсе; оно показывается, когда страница лежит внутри пакета (шаблон или копия профиля в `Local_Data/dashboard/`). На очень узких телефонах шапка всех страниц теперь помещается без прокрутки вбок.

- **Файлы:** `dashboard_template/index.html`, `assets/site.css`, DATA_CONTRACT §9.5 на четырёх языках.

## 1.24.0 — 10 October 2026

**English.** A daily full archive for safety. During the first setup (A9) the agent creates a daily task that copies the whole `Local_Data` folder into `Local_Data/Archive/<YYYY-MM-DD>_daily/`, checks every file against a manifest, and makes the first archive at once; the person chooses how many daily archives to keep. With such a copy the whole system can be restored after a broken or lost computer. The statistics page now reminds the person to copy the archive to a USB stick: it shows the last archive and its date (with a warning when it is two or more days old), a link that opens the archive folder, a “Copy path” button and three short steps (Win+E, Ctrl+L, Ctrl+V, Enter). The agent writes the folder link and path into the page data. A browser page cannot open File Explorer by itself, so the copied path is the way there. The guide explains the USB copy and gives a prompt for agents without scheduled tasks. Four languages. A new feature, so the minor number is raised.

- **Files:** DATA_CONTRACT §1, §9.1, §9.5, §9.6, new §11.9; TODO_FOR_AI A9, Part B step 7, Part C; AGENTS, ARCHITECTURE, OPERATING_REQUIREMENTS, ACCEPTANCE_TESTS STAT-06, USER_GUIDE step 13, README folder tables; `dashboard_template/index.html` and `summary.js`; `Local_Data/Archive/README.md`; `examples/workspace.example.json`; `.gitignore`; privacy gate.

**Русский.** Ежедневный полный архив для надёжности. При первой настройке (A9) агент создаёт ежедневную задачу, которая копирует всю папку `Local_Data` в `Local_Data/Archive/<YYYY-MM-DD>_daily/`, сверяет каждый файл с описью и сразу делает первый архив; сколько ежедневных архивов хранить, решает человек. По такой копии всю систему можно восстановить, если компьютер сломается или пропадёт. Страница статистики теперь напоминает перенести архив на флешку: показывает последний архив и его дату (с предупреждением, если ему два дня и больше), ссылку, которая открывает папку архива, кнопку «Скопировать путь» и три коротких шага (Win+E, Ctrl+L, Ctrl+V, Enter). Ссылку и путь к папке агент сам записывает в данные страницы. Страница в браузере не может сама открыть Проводник, поэтому туда ведёт скопированный путь. Руководство объясняет, как перенести архив на флешку, и даёт промт для агентов без задач по расписанию. Четыре языка. Это новая возможность, поэтому повышен минорный номер.

- **Файлы:** DATA_CONTRACT §1, §9.1, §9.5, §9.6, новый §11.9; TODO_FOR_AI A9, часть B шаг 7, часть C; AGENTS, ARCHITECTURE, OPERATING_REQUIREMENTS, ACCEPTANCE_TESTS STAT-06, USER_GUIDE шаг 13, таблицы папок в README; `dashboard_template/index.html` и `summary.js`; `Local_Data/Archive/README.md`; `examples/workspace.example.json`; `.gitignore`; проверка личных данных.

## 1.23.1 — 10 October 2026

**English.** The statistics page shows the invented example right after download, and a red, pulsing “Reset sample” button with a short explanation stands at the top: press it once before you use the statistics. The example and the button then disappear for good. The cleared state now belongs to one copy of the page, so a newly downloaded copy shows the example again (before, clearing it once cleared every local copy in the same browser, and a new download looked empty). The guide says to press the button first. Four languages.

- **Files:** `dashboard_template/index.html`, USER_GUIDE, DATA_CONTRACT §9.5 and ACCEPTANCE_TESTS STAT-02 in four languages.

**Русский.** Страница статистики сразу после скачивания показывает придуманный пример, а вверху стоит красная мигающая кнопка «Сбросить пример» с коротким пояснением: нажмите её один раз перед тем, как пользоваться статистикой. После этого пример и кнопка исчезают насовсем. Отметка о сбросе теперь относится к одной копии страницы, поэтому новая скачанная копия снова показывает пример (раньше один сброс очищал все локальные копии в том же браузере, и новая загрузка выглядела пустой). В руководстве написано сначала нажать кнопку. Четыре языка.

- **Файлы:** `dashboard_template/index.html`, USER_GUIDE, DATA_CONTRACT §9.5 и ACCEPTANCE_TESTS STAT-02 на четырёх языках.

## 1.23.0 — 10 October 2026

**English.** All folders now have English names, so that they are the same on every computer and for every agent: `Local_Data` (was `Локальные_данные`), `Put_Here` (`Положите_сюда`), `1_My_Documents`, `2_My_Story`, `3_Report_Template`, `4_CV_Templates`, `5_Cover_Letter_Templates`, `Knowledge_Base/Life_Story.md`, `Story_Questions.md` and the interview file `Interview_<YYYY-MM-DD>.md`. A table with the meaning of every folder in Russian, German and Ukrainian is in the README of each edition, on the installation page and in `Local_Data/Put_Here/README.md`; the agent also gives the meaning in the person's language when it names a folder. All documents, pages, examples, `.gitignore` and the privacy gate follow the new names. This changes the folder layout, so the minor number is raised; a folder made with an earlier version is renamed by hand to the new names.

- **Files:** the folder tree under `Local_Data/`; every instruction file, guide and page in four languages; `.gitignore`; `.github/workflows/privacy-gate.yml`; `examples/`.

**Русский.** Все папки теперь называются по-английски, чтобы на любом компьютере и для любого агента они были одинаковыми: `Local_Data` (было `Локальные_данные`), `Put_Here` (`Положите_сюда`), `1_My_Documents`, `2_My_Story`, `3_Report_Template`, `4_CV_Templates`, `5_Cover_Letter_Templates`, `Knowledge_Base/Life_Story.md`, `Story_Questions.md` и файл интервью `Interview_<YYYY-MM-DD>.md`. Таблица со значением каждой папки на русском, немецком и украинском есть в README каждой редакции, на странице установки и в `Local_Data/Put_Here/README.md`; называя папку, агент тоже говорит её значение на языке человека. Все документы, страницы, примеры, `.gitignore` и проверка личных данных переведены на новые названия. Это изменение структуры папок, поэтому повышен минорный номер; папку, созданную прежней версией, нужно переименовать вручную.

- **Файлы:** дерево папок в `Local_Data/`; все файлы инструкций, руководства и страницы на четырёх языках; `.gitignore`; `.github/workflows/privacy-gate.yml`; `examples/`.

## 1.22.3 — 10 October 2026

**English.** Preparation for opening the repository to the public. The developer's working notes moved into the new folder `dev/` with a note that they are not for users and not for the agent that runs a job search. `NOTICE` and the README now give an additional permission: any person may use JobPilot for their own job search, also for paid work; offering it to others as a paid service still needs the author's permission. The guide says plainly that the developer uses this way of working for his own job search and it works well for him, while the standardized package is new and not yet tested with other people's accounts. Two releases can no longer run at the same time on GitHub.

- **Files:** `dev/README.md`, `dev/NEXT_SESSION.md`, `dev/REMAINING_WORK.md`, `NOTICE`, README and USER_GUIDE in four languages, `AI_BUILD_SPEC.md` links, `index.html`, `.github/workflows/release.yml`.

**Русский.** Подготовка к открытию репозитория для всех. Рабочие заметки разработчика перенесены в новую папку `dev/` с пометкой, что они не для пользователей и не для агента, который ведёт поиск работы. В `NOTICE` и README добавлено дополнительное разрешение: любой человек может использовать JobPilot для собственного поиска работы, в том числе оплачиваемой; предлагать его другим как платную услугу по-прежнему можно только с разрешения автора. Руководство прямо говорит, что разработчик сам ищет работу таким способом и у него это работает хорошо, а стандартный пакет новый и с чужими аккаунтами ещё не проверялся. Два выпуска на GitHub больше не могут идти одновременно.

- **Файлы:** `dev/README.md`, `dev/NEXT_SESSION.md`, `dev/REMAINING_WORK.md`, `NOTICE`, README и USER_GUIDE на четырёх языках, ссылки в `AI_BUILD_SPEC.md`, `index.html`, `.github/workflows/release.yml`.

## 1.22.2 — 10 October 2026

**English.** The author page shows the author's robot from the HomenS.AI style core to the right of the heading: the gear of the logo turns into a robot head and winks, and the word “HomenS.AI” appears under it; a button replays the animation. On a phone the robot stands above the heading; with “reduce motion” it is shown at once. The robot code is the author's own and is copied unchanged from the style core. Four languages. A page change, so the patch number is raised.

- **Files:** `assets/robot.js`, `assets/logo-word.js`, `assets/author-robot.js`, `assets/site.css`, `overview_author.html` in four languages.

**Русский.** На странице автора справа от заголовка появился робот автора из единого ядра стиля HomenS.AI: шестерёнка логотипа превращается в голову робота и подмигивает, под ним появляется надпись «HomenS.AI»; кнопка повторяет анимацию. На телефоне робот стоит над заголовком; при настройке «меньше движения» он показан сразу. Код робота — собственный код автора, скопирован из ядра стиля без изменений. Четыре языка. Это изменение страницы, поэтому повышен номер исправления.

- **Файлы:** `assets/robot.js`, `assets/logo-word.js`, `assets/author-robot.js`, `assets/site.css`, `overview_author.html` на четырёх языках.

## 1.22.1 — 10 October 2026

**English.** The Russian, German and Ukrainian editions of the six instruction files are translated anew from the shorter 1.22.0 English text (same headings, tables and technical names in all four languages). Several overview pages are rewritten in plain words for people who are not programmers: the CV and cover-letter templates (steps, two cards and a short explanation of every link), the rules for the facts of the knowledge base, the monthly report and the journal. No rule changed, so the patch number is raised.

- **Translations:** `docs/ru|de|uk`: AGENTS, TODO_FOR_AI, OPERATING_REQUIREMENTS, DATA_CONTRACT, ARCHITECTURE, AI_BUILD_SPEC; links to the templates section point to the translated headings.
- **Pages:** `overview_install.html`, `overview_profile.html`, `overview_architecture.html`; four languages.

**Русский.** Русская, немецкая и украинская редакции шести файлов инструкций переведены заново с короткого английского текста 1.22.0 (те же заголовки, таблицы и технические названия на всех четырёх языках). Несколько страниц обзора переписаны простыми словами для людей, которые не программисты: шаблоны резюме и сопроводительного письма (шаги, две карточки и короткое пояснение к каждой ссылке), правила для фактов базы знаний, ежемесячный отчёт и журнал. Правила не менялись, поэтому повышен номер исправления.

- **Переводы:** `docs/ru|de|uk`: AGENTS, TODO_FOR_AI, OPERATING_REQUIREMENTS, DATA_CONTRACT, ARCHITECTURE, AI_BUILD_SPEC; ссылки на раздел о шаблонах ведут на переведённые заголовки.
- **Страницы:** `overview_install.html`, `overview_profile.html`, `overview_architecture.html`; четыре языка.

## 1.22.0 — 10 October 2026

**English.** The instructions for the agent are half as long and say each rule once. The six instruction files shrank from 423 KB to 242 KB: every rule now lives in one place, and other files point to it instead of repeating it in other words. The agent reads `AGENTS.md`, `TODO_FOR_AI.md` and `OPERATING_REQUIREMENTS.md` at the start (about 75 KB instead of the whole set); `DATA_CONTRACT.md` and `ARCHITECTURE.md` are its reference by section; `AI_BUILD_SPEC.md` is the description for people. No feature was removed. Errors found in the review are fixed at the same time:

- **Journal on every system:** the append is checked by the byte size and checksum of the file before the new line, with working commands for Windows PowerShell, macOS and Linux (`head -n -1` did not work on macOS and had no Windows form); files are UTF-8 without BOM with LF line ends; the lock file is created with its content in one command, and an empty lock is treated as someone else's.
- **Monthly limit:** reserved places were counted twice (slots of a plan and missed slots carried the same field); the plan slot field is now `slot_month`, and every count is one simple text search.
- **Daily limit:** one wording everywhere: a CV is refused when that local day has already reached `max_per_day`; for a Gmail scheduled message the day of sending counts, not the day of scheduling.
- **First setup:** an interrupted step A2 no longer creates the person twice; the story is saved after every message; one `profile_created` line after the confirmed read-back; the mail questions moved to A8; the monthly reminder task is created once (A9); the views are built after the last line of A9; the settings example has no pre-filled answers.
- **Other:** an unknown Gmail scheduling result is `send_uncertain`; a document added later is copied by the person into `1_Мои_документы`; text from vacancies is escaped on the statistics and readiness pages; a note for temporary cloud sessions; a new language rule for the changelog (English first, Russian below).
- **Not yet done:** the Russian, German and Ukrainian editions still describe 1.21.0 and will be rebuilt from the shorter English text after the owner approves it.

**Русский.** Инструкции для агента стали вдвое короче, и каждое правило записано один раз. Шесть файлов инструкций сократились с 423 КБ до 242 КБ: каждое правило теперь живёт в одном месте, а другие файлы ссылаются на него, а не пересказывают другими словами. В начале чата агент читает `AGENTS.md`, `TODO_FOR_AI.md` и `OPERATING_REQUIREMENTS.md` (около 75 КБ вместо всего набора); `DATA_CONTRACT.md` и `ARCHITECTURE.md` — справочник по разделам; `AI_BUILD_SPEC.md` — описание для людей. Ни одна функция не удалена. Заодно исправлены ошибки, найденные при проверке:

- **Журнал на любой системе:** дописывание проверяется по размеру в байтах и контрольной сумме файла до новой строки, с рабочими командами для Windows PowerShell, macOS и Linux (`head -n -1` не работал на macOS и не имел формы для Windows); файлы — UTF-8 без BOM с переводом строки LF; файл блокировки создаётся сразу с содержимым одной командой, а пустая блокировка считается чужой.
- **Месячный лимит:** резервы считались дважды (слоты плана и пропущенные слоты несли то же поле); поле слота теперь `slot_month`, и каждый подсчёт — один простой поиск по тексту.
- **Дневной лимит:** одна формулировка везде: резюме не отправляется, если в этот местный день уже достигнут `max_per_day`; для письма, запланированного в Gmail, считается день отправки, а не день планирования.
- **Первичная настройка:** прерванный шаг A2 больше не создаёт человека второй раз; рассказ сохраняется после каждого сообщения; одна строка `profile_created` после подтверждённого пересказа; вопросы о почте перенесены в A8; задача ежемесячного напоминания создаётся один раз (A9); представления строятся после последней строки A9; в примере настроек нет заранее заполненных ответов.
- **Другое:** неизвестный результат планирования в Gmail записывается как `send_uncertain`; документ, добавленный позже, человек сам копирует в `1_Мои_документы`; текст вакансий экранируется на страницах статистики и готовности; заметка о временных облачных сессиях; новое правило языков для changelog (сначала английский, ниже русский).
- **Ещё не сделано:** русская, немецкая и украинская редакции пока описывают 1.21.0; они будут пересобраны из короткого английского текста после одобрения владельцем.

## 1.21.0 — 10.10.2026

**Русский.** Как распределить 44 места месяца, теперь решает сам человек: все в один день, по нескольку в день, в выбранные дни недели или в любом другом ритме. Человек называет это правило агенту своими словами; оно сохраняется дословно как `schedule.sending_rule_statement`, агент его никогда не выбирает, и без него план не составляется. Поэтому дневной максимум `max_per_day` теперь от 1 до 44 (44 — весь месяц в один день; 0 и 45 и больше отклоняются) и значения по умолчанию больше нет; за один запуск можно отправить больше двух писем (`max_per_run` от 1 до `max_per_day`, каждое в своё время или через интервал). Страницы обзора стали живее: стрелки между шагами, линия, соединяющая пронумерованные шаги, полоса прогресса чтения вверху, стрелка «к содержанию» под заголовком, блоки, появляющиеся при прокрутке, и карточки, приподнимающиеся под курсором; всё это отключается, если система просит меньше анимации. Месячный лимит 44 не изменился. Это изменение правила, поэтому номер минорной версии повышен.

- **Правила:** AGENTS, TODO_FOR_AI (A7, R02, план, проверка отправки), DATA_CONTRACT (§5, §13.1, §13.2), AI_BUILD_SPEC, ARCHITECTURE, ACCEPTANCE_TESTS (R02, CAD-02), USER_GUIDE (шаг 12), `examples/settings.example.json`; четыре редакции.
- **Страницы:** `assets/site.css`, `assets/site.js` (все страницы обзора); шаг «План» на обзоре и схема лимитов на странице архитектуры; четыре редакции.

## 1.20.0 — 10.10.2026

**Русский.** Подготовка к публикации в открытом доступе после сверки всех текстов и «холодного» прочтения промптов глазами нового агента ChatGPT/Codex. Теперь один стартовый промпт (он называет `AGENTS.md`, `TODO_FOR_AI.md` и `OPERATING_REQUIREMENTS.md`); промпты «настройка застряла» и «добавить документ» следуют правилам (сначала согласие, этап настройки, агент никогда не пишет в `Положите_сюда`); добавлены три коротких промпта (Gmail только для чтения, проверка перед отправкой, следующий месяц). Статус проверок описан один раз и честно (прогон модели правил, пробные прогоны на выдуманных людях, страница статистики в браузере без окна, проверка выпуска на личные данные — локально; ничего с настоящим Gmail, Codex, Claude Code пользователя, Word и настоящими людьми). Claude Code везде описан как «совместимость не подтверждена»; отказ в 45-й заявке — как правило агента, а не техническая блокировка. Везде «четыре редакции» и «пять папок»; лицензионные уведомления пишут «HomenS.AI» и ссылаются на существующие файлы лицензии шрифтов; названия этапов первой настройки записаны в контракт данных. Русская, немецкая и украинская редакции приведены в соответствие с английским текстом, включая промпты. Меняется то, что пользователю говорят делать, поэтому номер минорной версии повышен.

- **Документы:** README, USER_GUIDE, REVIEW, RELEASE_CHECKLIST, AGENTS, AI_BUILD_SPEC, ARCHITECTURE, DATA_CONTRACT, TODO_FOR_AI; четыре редакции.
- **Страницы:** обзор, установка, профиль, безопасность, архитектура; четыре редакции.
- **Уведомления:** NOTICE, LICENSE (Required Notice), README папки материалов.

## 1.19.2 — 10.10.2026

**Русский.** Добавлен `NEXT_SESSION.md`: упорядоченный список, с чего продолжить, рабочие правила и открытые решения — для следующей сессии ИИ. Русская, немецкая и украинская редакции правились при сверке с английским текстом; сверку прервал лимит сессии, поэтому она не закончена. Это файл для разработчика, поэтому номер патч-версии повышен.

- **Файлы:** `NEXT_SESSION.md`, `REMAINING_WORK.md`, частичные правки в `docs/ru|de|uk`.

## 1.19.1 — 10.10.2026

**Русский.** Стоимость сэкономленного времени на странице статистики теперь считается по одной ставке — законному минимальному размеру оплаты труда в Германии на 2026 год (13,90 евро брутто в час) — для каждого месяца, и это написано на странице; ставки 2025 и 2027 годов убраны. Ссылки на источники остались, автоматически ставка не обновляется. Это упрощение без новых возможностей, поэтому номер патч-версии повышен.

- **Страницы:** страница статистики (`dashboard_template/index.html`), четыре языка.

## 1.19.0 — 10.10.2026

**Русский.** На странице статистики новый блок «Сколько стоит сэкономленное время (Германия)»: сэкономленные часы, умноженные на законный минимальный размер оплаты труда в Германии (13,90 евро брутто в час с 1 января 2026, 14,60 евро с 1 января 2027, 12,82 евро в 2025), показаны общей суммой, за последний месяц и за каждый год, столбиками и таблицей по месяцам с применённой ставкой. Отмечено звёздочкой как ориентировочная оценка, а не доход. Ставки проверены 10 октября 2026 по пресс-релизу BMAS от 27 июня 2025 и Fünfte Mindestlohnanpassungsverordnung (обе ссылки есть на странице); автоматически они не обновляются. Это новая часть страницы, поэтому номер минорной версии повышен.

- **Страницы:** страница статистики (`dashboard_template/index.html`), четыре языка.

## 1.18.4 — 10.10.2026

**Русский.** На странице статистики полоса месячного лимита теперь несёт подпись прямо на себе: «использовано · зарезервировано · осталось / лимит» написано на самой полосе, а не рядом. Полоса стала выше, чтобы вместить текст. Это изменение оформления без новых возможностей, поэтому номер патч-версии повышен.

- **Страницы:** страница статистики (`dashboard_template/index.html`).

## 1.18.3 — 10.10.2026

**Русский.** Оценка сэкономленного времени пересчитана: на одну заявку теперь уходит 30 минут в сумме, а не 70 (значения в примере) или 100 (образец на странице статистики). Шесть шагов — 10, 8, 3, 4, 3 и 2 минуты. Образец страницы статистики теперь показывает около 15,5 часа экономии на 31 заявку. Собственные числа человека по-прежнему заменяют эти оценки. Меняются только примерные значения, поэтому номер патч-версии повышен.

- **Файлы:** `examples/settings.example.json`, `dashboard_template/summary.js`, вопрос сценария в `TODO_FOR_AI.md` (четыре редакции), `REMAINING_WORK.md`.

## 1.18.2 — 10.10.2026

**Русский.** На странице статистики полосы месячного лимита стали короче и тоньше, а текст рядом с каждой полосой («использовано … · зарезервировано …») занимает нужную ширину и больше не вылезает за карточку. Это исправление оформления без новых возможностей, поэтому номер патч-версии повышен.

- **Страницы:** страница статистики (`dashboard_template/index.html`).

## 1.18.1 — 10.10.2026

**Русский.** На странице «Безопасность» в предложении о заметной ссылке на автора на каждой странице имя автора теперь ведёт на его сайт homensai.com. Это изменение формулировок без новых возможностей, поэтому номер патч-версии повышен.

- **Страницы:** безопасность (EN, RU, DE, UK).

## 1.18.0 — 10.10.2026

**Русский.** Инструкции для агента проверены на трёх выдуманных людях (ничего не подготовлено, папки заполнены, длинный голосовой рассказ) агентом в песочнице, и по найденному исправлены правила во всех четырёх редакциях. Факт, который человек не подтвердил, остаётся `proposed`, и этап не переходит дальше; пока часовой пояс неизвестен, берётся месяц по UTC; в самом начале создаётся записка запуска на уровне человека, чтобы блокировка опознавалась; страница готовности начинается с конца настройки поиска, а шаблон показывает разметку строк; праздники без веб-поиска называет сам человек; тому, кто отказался от почты, ежедневная проверка почты не нужна; правила про шаблоны (источники DOCX, Markdown и PDF, неутверждённая рабочая копия, место под фото) теперь едины; противоречие между вложением и подтверждёнными фактами показывается человеку; возраст считается чувствительным; рекурсивный просмотр рабочей папки до согласия запрещён. В примерах настроек появились `holiday_source` и `dst_rule`. Workflow выпуска теперь обновляет бейдж версии на каждой странице (прежний шаблон не подходил к бейджам с атрибутом `style`, и страницы показывали старую версию). Результаты симуляции и пробных прогонов — в `examples/simulation/SIMULATION_REPORT.md`. Страница «План работ» простыми словами говорит, что сделано, а что нет. Это изменение правил, поэтому номер минорной версии повышен.

- **Правила:** TODO_FOR_AI.md (A1–A9, части B и C), AGENTS.md, DATA_CONTRACT.md (§3a, §3c, §5, §10, §13.1), ARCHITECTURE.md (§4 правило 8, §4a), OPERATING_REQUIREMENTS.md (шаблоны заявок); четыре редакции.
- **Файлы:** `dashboard_template/readiness.html` (разметка строк), `examples/settings.example.json`, `examples/workspace.example.json`, README папки материалов, `examples/simulation/SIMULATION_REPORT.md`, `REMAINING_WORK.md`.
- **Выпуск:** в `release.yml` исправлен шаблон обновления бейджа версии.

## 1.17.1 — 10.10.2026

**Русский.** Исправлены две несогласованности в правилах: отказ в отправке всегда записывается как `send_blocked` (в сценарии было «только если человек просил», в контракте данных — «всегда»), а строка `send_started` для благодарности и обычного ответа теперь содержит `reply_to_gmail_message_id`, чтобы открытая попытка сопоставлялась со своим ключом повтора. Новый workflow `privacy-gate.yml` останавливает публикацию, если в репозитории оказались личные папки, секреты, чужие адреса почты или пути настоящего компьютера; выпуск теперь ждёт его. В `examples/simulation/` добавлен синтетический результат прогона правил как модели (журнал, ответы, статусы, квота), а в документе приёмки сказано, что прогон модели — не приёмка. Это исправление и новая проверка без новых возможностей для пользователя, поэтому номер патч-версии повышен.

- **Правила:** TODO_FOR_AI.md (часть C, проверка отправки), DATA_CONTRACT.md (§3c `send_started`); все четыре редакции.
- **Выпуск:** `.github/workflows/privacy-gate.yml`; `release.yml` ждёт его.
- **Образцы:** `examples/simulation/` (синтетика, EXAMPLE ONLY).

## 1.17.0 — 10.10.2026

**Русский.** Страница «План работ» переработана. История версий теперь — короткое описание каждого выпуска простыми словами; оно хранится в `HISTORY.md` (по одному файлу на язык), а страницу из него собирает workflow выпуска; украинская страница теперь тоже обновляется workflow. Списки «Готово» и «Ещё не сделано» переписаны без технических терминов, а раздел «Что ещё предстоит сделать» убран со страницы: список для разработчика теперь лежит в корневом файле `REMAINING_WORK.md`, а за подробным описанием страница отсылает на GitHub. На странице автора убраны разделы «Опыт» и «Проекты», написано новое вступление; контакты и лицензия остались. Это новая часть документации, поэтому номер минорной версии повышен.

- **Файлы:** `HISTORY.md`, `docs/ru/HISTORY.md`, `docs/de/HISTORY.md`, `docs/uk/HISTORY.md`, `REMAINING_WORK.md`; ссылки в `index.html` и `README.md`.
- **Выпуск:** workflow берёт текст для страницы из `HISTORY.md` вместо `CHANGELOG.md`, обновляет и украинскую страницу и предупреждает, если в `HISTORY.md` нет строки для новейшей версии.
- **Страницы:** план работ и автор (EN, RU, DE, UK).

## 1.16.3 — 10.10.2026

**Русский.** Заметка в конце раздела «Авторство и лицензия» на странице «Безопасность» удалена на всех четырёх языках. В ней говорилось, что LICENSE-DOCS и NOTICE ещё предстоит добавить, но оба файла уже есть в репозитории. Это изменение формулировок без новых возможностей, поэтому номер патч-версии повышен.

- **Страницы:** безопасность (EN, RU, DE, UK).

## 1.16.2 — 10.10.2026

**Русский.** На странице «Безопасность» прямо сказано, кто отвечает за данные: JobPilot работает только через облачного ИИ-агента, которого выбирает сам человек; куда попадут данные после того, как агент их прочитал, и что с ними делает провайдер агента, — ответственность этого агента и его провайдера. Тому, кто переживает, что данные уйдут дальше бесконтрольно, лучше не пользоваться продуктом. Это изменение формулировок без новых возможностей, поэтому номер патч-версии повышен.

- **Страницы:** безопасность (EN, RU, DE, UK), раздел «Приватность и подтверждённые факты».

## 1.16.1 — 10.10.2026

**Русский.** Четвёртая схема на странице архитектуры, «Сегменты журнала», удалена на всех четырёх языках. Она показывала, как внутренний журнал делится на файлы, а человеку, который пользуется JobPilot, это ничего не даёт. Теперь на странице три схемы: путь одной заявки, шесть проверок перед отправкой, дневной и месячный лимиты. Это изменение текста и оформления без новых возможностей, поэтому номер патч-версии повышен.

- **Страницы:** архитектура (EN, RU, DE, UK).

## 1.16.0 — 10.10.2026

**Русский.** Каждый ответ работодателя теперь сохраняется полностью в папку заявки, в новый файл `Replies.txt` («Ответы»). Для каждого входящего письма агент записывает имя и адрес отправителя, Reply-To, Message-ID, дату и время с часовым поясом (с минутами и секундами), IP-адрес отправки и цепочку Received, результаты проверки подлинности, тему, получателей, полный текст дословно и вложения (имя, тип, размер) или «вложений нет». Чего почтовый инструмент не даёт, то записывается как «не предоставлено почтовым инструментом», ничего не додумывается. Прежние блоки не переписываются, письмо добавляется один раз. Строка журнала `mail_received` хранит путь к файлу и контрольные суммы заголовков и текста. Это новая возможность, поэтому номер минорной версии повышен. На странице архитектуры схема 2 переименована в «Шесть проверок перед отправкой» и переписана простыми словами (что делает каждая проверка и что происходит при сбое), а схема 3 теперь говорит, что дневной максимум — лишь потолок, а не минимальное число дней отправки; на всех четырёх языках.

- **Правила:** AGENTS.md, TODO_FOR_AI.md («Чтение и разбор почты»), DATA_CONTRACT.md (§1, §3c), ARCHITECTURE.md, AI_BUILD_SPEC.md; проверка RPL-01 в ACCEPTANCE_TESTS.md; все четыре языковые редакции.
- **Страницы:** архитектура (EN, RU, DE, UK), заголовок схемы 2.

## 1.15.1 — 10.10.2026

**Русский.** Блок про шаблоны резюме и сопроводительного письма в разделе «Подготовьте материалы» переделан в стиле сайта: четыре пронумерованных шага, две карточки («Шаблона нет?» и «Фото в резюме») и заметка о неизменяемых оригиналах. Блок вынесен из вложенной карточки, где он стоял неаккуратно. Это изменение оформления без новых возможностей, поэтому номер патч-версии повышен.

- **Страницы:** установка (EN, RU, DE, UK), раздел «Подготовьте материалы»; стили в assets/site.css.

## 1.15.0 — 10.10.2026

**Русский.** Добавлена индексная страница `index.html` в корне: все страницы и документы в одном месте, отдельным блоком для каждой языковой редакции (EN, RU, DE, UK). Страница открывается первой, чтобы было понятно, с чего начать. Это новая часть документации, поэтому номер минорной версии повышен.

- **Страница:** index.html (корень), все ссылки проверены, бейдж версии сверху слева.

## 1.14.5 — 10.10.2026

**Русский.** На всех HTML-страницах в левом верхнем углу появился бейдж с номером версии, например `v1.14.5`. По скриншоту сразу видно, какую версию вы открыли. Номер берётся из файла VERSION и обновляется при каждом выпуске (шаг workflow выпуска). Это видимая пометка без новых возможностей, поэтому номер патч-версии повышен.

- **Страницы:** обзор, безопасность, установка, план работ, страница автора, PROJECT_OVERVIEW на четырёх языках и страница статистики (шаблон).
- **Выпуск:** шаг workflow синхронизирует бейдж с VERSION.

## 1.14.4 — 10.10.2026

**Русский.** В разделе «Подготовьте материалы» на странице установки добавлен блок про шаблоны резюме и сопроводительного письма: что положить в папки 4 и 5, как агент готовит черновики, как выбрать шаблон для рассылок, что делать без шаблона, как проверяется PDF и когда попадает фото. Блок есть на всех четырёх языках. Это изменение текста без новых возможностей, поэтому номер патч-версии повышен.

- **Страницы:** установка (EN, RU, DE, UK), раздел «Подготовьте материалы».

## 1.14.3 — 10.10.2026

**Русский.** Переключатель языков на страницах обзора показывает все четыре языка (EN, RU, DE, UK) без сжатия. Кнопки больше не сжимаются в узкой строке и не обрезаются на экранах с масштабом. Это исправление внешнего вида без новых возможностей, поэтому номер патч-версии повышен.

- **Стили:** assets/site.css, группа языков.

## 1.14.2 — 10.10.2026

**Русский.** Четыре редакции приведены к единой структуре: русская редакция получила `AGENTS.md` и `TODO_FOR_AI.md`, в ней восстановлены пропущенные строки таблиц и идентификаторы; немецкий контракт данных переведён заново по версии 1.9.0; в украинской редакции добавлены папки 4 и 5 в дерево, установку, профиль и правила. README и спецификация говорят о четырёх редакциях. Файл `CLAUDE.md` остаётся только в корне: это вход для Claude Code, а не документ. Это выравнивание без новых возможностей, поэтому номер патч-версии повышен.

- **Редакции:** docs/ru (AGENTS, TODO_FOR_AI, таблицы приёмки), docs/de (контракт данных 1.9.0), docs/uk (дерево, установка, профиль).
- **Корень:** README и спецификация — четыре редакции.

## 1.14.1 — 10.10.2026

**Русский.** Исправлены формулировки про папки «4_Шаблон_резюме» и «5_Шаблон_сопроводительного_письма»: в них лежат все материалы о резюме и письмах, а рабочая Word-копия выбранного шаблона создаётся в «Resume» и «CoverLetter» после проверки страниц. Старые фразы «DOCX рядом с PDF» и «конвертируется в той же папке» убраны из правил, руководства, установки и README примеров. Это исправление формулировок без новых возможностей, поэтому номер патч-версии повышен.

- **Правила:** TODO_FOR_AI.md (шаблоны заявок), AI_BUILD_SPEC.md (дерево папок).
- **Документы:** USER_GUIDE.md, установка, examples/templates/README.md.

## 1.14.0 — 10.10.2026

**Русский.** Добавлен украинский язык с полным пакетом: документы в `docs/uk` (правила, руководство, спецификация, контракт, приёмка, страницы обзора), страница статистики и страница готовности, нейтральные шаблоны резюме, письма и отчёта в DOCX и PDF, украинский в списках языков настроек. Перевод ещё не проверен носителем языка: аудит перевода — следующий этап. Папки «4_Шаблон_резюме» и «5_Шаблон_сопроводительного_письма» принимают все материалы о резюме и письмах в любом формате, включая старые версии: агент читает их, готовит черновики и просит вас проверить. Для рассылок используется шаблон, который вы назовёте; без шаблона агент предлагает три варианта оформления или принимает присланный шаблон. Страница плана работ: история версий обновляется сама из журнала изменений при выпуске; предложение про «три ответа» убрано. Это новая часть правил и документации, поэтому номер минорной версии повышен.

- **Языки:** `en`, `ru`, `de`, `uk` в настройках и страницах; ссылка на украинскую версию в README.
- **Папки:** `4_Шаблон_резюме/`, `5_Шаблон_сопроводительного_письма/` (README на трёх языках); рабочие `Resume/` и `CoverLetter/`.
- **Выпуск:** шаг workflow обновляет историю версий на странице плана работ.
- **Приёмка:** RES-01, RES-03, RES-04 (статус NOT RUN, пока прогон не записан).

## 1.13.0 — 10.10.2026

**Русский.** Для резюме добавлено правило фото. Фото попадает в резюме только по выбору человека: нужны фото в папке «1_Мои_документы» и отметка `templates.cv.photo_use`. Тогда фото ставится в правый верхний угол первой страницы размером 30 × 40 мм по умолчанию; человек может выбрать другой размер, пропорции картинки сохраняются. Фото не попадает в сопроводительное письмо. Резюме с фото считается чувствительным вложением и проходит проверку вложений. Это новое правило для резюме, поэтому номер минорной версии повышен.

- **Правила:** AGENTS.md (исключение для фото), TODO_FOR_AI.md (вопрос в анкете и правило «Фото в резюме»), DATA_CONTRACT.md (строка «Фото в резюме»).
- **Настройки:** `templates.cv.photo_use`, `photo_relative_path`, `photo_width_mm`, `photo_height_mm` в examples/settings.example.json.
- **Приёмка:** CV-PH-01 (статус NOT RUN, пока прогон не записан).
- **Удалено:** страница рынка (overview_market.html, EN, RU, DE) со ссылками в навигации, карточкой «Похожие проекты» и переходами внизу страницы; она сравнивала чужие проекты и не относилась к этому комплекту.

## 1.12.0 — 10.10.2026

**Русский.** Добавлена страница об авторе (EN, RU, DE) с опытом, проектами и контактами; ссылка «Автор» есть в навигации всех обзорных страниц. Ссылки на документацию инструментов перенесены с установки в раздел «Безопасность» и снабжены пояснением и номером шага. Из обзорных страниц убраны лишние утверждения: фото не запрашивается и попадает в документы только по явному выбору человека; исправлены дата в немецком подвале и список языков в обзоре плана. Это новая часть документации, поэтому номер минорной версии повышен.

- **Страницы:** overview_author.html (EN, RU, DE); раздел «Официальная документация» на странице безопасности.
- **Правки:** фото в профиле; дата и список языков; DOI книги на странице автора.
- **Не тронуто:** страница рынка и история версий в плане работ — решение владельца.

## 1.11.0 — 10.10.2026

**Русский.** Страницы обзора получили иконку сайта — логотип HomenS.AI, который показывается во вкладке браузера. На странице архитектуры добавлены четыре интерактивные схемы: путь одной заявки, ворота отправки, дневной и месячный лимит, деление журнала на части. Схемы только показывают правила; ничего не отправляют и не меняют файлы. Это новая часть документации, поэтому номер минорной версии повышен.

- **Страницы:** иконка (`assets/logo.svg`) на всех страницах обзора в трёх языках; общие стили для интерактивных схем в `assets/site.css`.
- **Схемы:** интерактивный раздел 04 на странице архитектуры (EN, RU, DE).

**English.** The overview pages now show the site icon, the HomenS.AI logo, in the browser tab. The architecture page has four interactive diagrams: the path of one application, the send gate, the daily and monthly limits, and the split of the journal into parts. The diagrams only explain the rules; they send nothing and change no file. This is a new part of the documentation, so the minor number is raised.

- **Pages:** the icon (`assets/logo.svg`) on all overview pages in three languages; shared styles for the diagrams in `assets/site.css`.
- **Diagrams:** interactive section 04 on the architecture page (EN, RU, DE).

## 1.10.0 — 10.10.2026

**Русский.** Завершён выбор шаблонов и уточнена область квоты по указанию владельца. Самостоятельные отправки пользователя не занимают 44 CV-слота JobPilot; ручной запасной способ для пакета JobPilot учитывается. Две подряд управляемые CV-подачи на один нормализованный адрес запрещены; допустимые ответы без CV сохраняют собственные правила.

- Схема профиля 1.4 хранит выбранные источники CV/письма и пути редактируемых DOCX, хеши и время проверки. PDF сохраняется неизменным, конверсия требует сравнения страниц и утверждения; недоступная конвертация явно сообщается. Существующие нейтральные образцы DOCX/PDF и папки Resume/CoverLetter сохранены.
- Существующий Release проверяет каждый push main, записывает VERSION по новому допустимому заголовку changelog, отклоняет дубли/понижение и использует фиксированную SHA выпуска. Текущие подписи документов ссылаются на VERSION; второй workflow версий не добавляется.
- Немецкая инструкция журнала приведена к актуальным частям по 500 строк и процедуре дописывания/перечитывания. Три редакции используют общие правила шаблонов, квоты и адресатов.
- Добавлены сценарии конвертации/утверждения, независимой почты и ручного пакета JobPilot, повторного адресата и восстановления выпуска. Исполнение агентом/GitHub остаётся NOT RUN до фиксации доказательств. Реальная почта и работодатели в этой доработке не используются.

**English.** Completes application-template selection and clarifies the owner's quota scope. Independent user submissions do not consume JobPilot's 44 managed CV slots; a manual fallback for a JobPilot package does. Consecutive managed CV submissions to the same normalized recipient are refused; legitimate CV-free thread replies keep their own rules.

- Profile settings schema 1.4 stores selected CV/cover-letter sources and editable DOCX paths, hashes and verification times. PDF conversion preserves the original and requires page comparison and approval; unavailable conversion is reported. Existing neutral DOCX/PDF samples and the Resume/CoverLetter folder layout are retained.
- The existing Release workflow checks every main push, derives VERSION from the newest valid changelog heading, rejects duplicates/downgrades and uses an immutable release target. Current document version labels link to VERSION; no second version workflow is added.
- German journal append instructions now match the current 500-line monthly-part rule and anchored append/read-back procedure. Three language editions share template, quota and recipient rules.
- Adds acceptance scenarios for template failure/approval, independent mail versus managed fallback, consecutive recipients and release recovery. Their agent/GitHub execution status remains NOT RUN until evidence is recorded. No real Gmail or employer interaction is part of this change.

## 1.9.0 — 10.10.2026

**Русский.** Журнал ведётся помесячными сегментами, а месяц, который дошёл до 500 строк, продолжается в пронумерованных частях (`transactions-ГГГГ-ММ-p2.jsonl`, `-p3` и так далее). Закрытая часть никогда не редактируется. Пересборка, подсчёты и архивы читают части по порядку месяца и номера части, а не по имени файла. Это новое правило журнала, поэтому номер минорной версии повышен. Перенос существующих журналов не нужен: месяц меньше 500 строк остаётся одним файлом.

- **Журнал:** правило деления и порядок чтения (DATA_CONTRACT.md §3c, §3d; ARCHITECTURE.md §4, правило 8).
- **Приёмка:** добавлен JRN-01 (статус NOT RUN, пока прогон не записан).

**English.** The journal keeps monthly segments, and a month that reaches 500 lines continues in numbered parts (`transactions-YYYY-MM-p2.jsonl`, `-p3` and so on). A closed part is never edited. Replay, counts and archives read the parts in order of month and part number, not by file name. This is a new rule for the journal, so the minor number is raised. Existing journals need no migration: a month under 500 lines keeps its single file.

- **Journal:** the split rule and the reading order (DATA_CONTRACT.md §3c, §3d; ARCHITECTURE.md §4, rule 8).
- **Acceptance:** JRN-01 is added (status NOT RUN until a run is recorded).

## 1.8.0 — 10.10.2026

**Русский.** Дневной максимум заявок с CV теперь настраивается человеком: целое число от 1 до 43 вместо фиксированного значения 2. Значение 2 остаётся предлагаемым по умолчанию. Месячный лимит 44 не изменился и в чате не меняется. Изменение дневного значения действует с следующего местного дня и записывается с причиной. Это новая возможность в правилах, поэтому номер минорной версии повышен; перенос данных не нужен, так как для существующих профилей значение по умолчанию остаётся 2.

- **Настройки:** `schedule.max_per_day` — целое число от 1 до 43, выбирает человек; 0 и 44 и больше отклоняются при проверке.
- **Правила:** проверка отправки отклоняет заявку с CV, которая достигнет дневного значения (`DAILY_LIMIT`), во всех режимах; план никогда не ставит на один местный день больше заявок с CV, чем допускает значение; просьба в чате о большем числе предлагает изменить настройку, а не отправлять.
- **Приёмка:** CAD-02 переписан под настраиваемое значение (статус NOT RUN, пока прогон не записан).

**English.** The daily maximum of CV submissions is now a setting the person chooses, from 1 to 43, instead of a fixed value of 2. The value 2 remains the default proposal shown to the person. The monthly limit of 44 is unchanged and cannot be changed in chat. A change of the daily value takes effect from the next local day and is recorded with its reason. This is a new capability in the rules, so the minor number is raised; no data needs migration, because the default for an existing profile stays 2.

- **Settings:** `schedule.max_per_day` is an integer from 1 to 43 chosen by the person; 0 and 44 or more are refused at validation.
- **Rules:** the send check refuses a CV submission that would reach the daily value (`DAILY_LIMIT`) in every mode; the plan never places more CV submissions on one local day than the value allows; a chat request for more than the value leads to an offer to change the setting, not to a send.
- **Acceptance:** CAD-02 is rewritten for the configurable value (status NOT RUN until a run is recorded).

## 1.7.0 — 10.10.2026

Сводный разбор предыдущего аудита (пункты F01–F14 и R01–R20) применён к правилам, странице статистики и пользовательским документам. Добавлена немецкая версия. Реальных данных ещё не было, поэтому переноса реальных записей нет; единый файл журнала переносится по процедуре из DATA_CONTRACT.md §3d.

- **Безопасность внешних действий:** жёсткий шлюз перед каждым внешним вызовом (строка намерения должна быть записана и прочитана обратно как последняя строка журнала, иначе вызова нет); порядок внешних действий; блокировка писателя созданием «с исключением»; определённый способ дописывания строк журнала (замена уникальной последней строки, проверка чтением и контрольной суммой).
- **Журнал:** помесячные сегменты `journal/transactions-ГГГГ-ММ.jsonl` с одной сквозной нумерацией; процедура переноса одиночного файла (`journal_migrated`).
- **Отправка:** четыре вида отправки со своими ключами повтора (`cv_submission`, `thank_you`, `ordinary_reply`, согласие на последующие ответы); по умолчанию не более двух заявок с CV в местный день (открытое решение владельца); цикл `on_request` для режима подтверждения; `slot_missed` вместо догоняющей пакетной отправки; проверка вложений на персональные данные перед регистрацией.
- **Статистика:** схема снимка 1.4 с историей статусов по заявкам, ответами и заявленными, но не подтверждёнными отправками (они считаются как непроверенные); полная проверка перед показом; месяцы без событий показываются; отказы и ошибки адресов считаются отдельно; снимок не пишется, пока не заданы минуты на заявку.
- **Gmail:** отправка по расписанию через браузер агента только там, где проверена загрузка вложений; ручной путь с файлом `EMAIL_TO_SEND.txt`.
- **Документы:** шаблоны резюме и письма в `Resume/` и `CoverLetter/`; нейтральные шаблоны (Word и PDF) в `examples/templates/`, отрисованы в LibreOffice и проверены постранично. Отрисовка в Word не проверялась.
- **Немецкая версия** в `docs/de/`: документы, правила, сценарии приёмки и обзорные страницы, переключатель EN | RU | DE.

Проверено: страница статистики в браузере без интерфейса (47 проверок: три языка, сортировки, фильтры, сброс примеров, испорченные данные, ширина телефона). Симулированные месяцы: первый и второй выполнены и проверены; третий остановился в январе 2027 года с открытым решением владельца.

Не проверено: реальная отправка и планирование через Gmail, отрисовка в Word, снятие требований к вакансиям с живых страниц, полный трёхмесячный прогон.

Открытые решения владельца: дневной максимум заявок с CV (по умолчанию 2), минуты на заявку для статистики (примеры 30/20/5/5/5/5), значения цикла подтверждения, правило размера сегмента журнала.

## 1.6.0 — 09.10.2026

Работа с заявками получила одну структуру папок, а страница статистики показывает результаты долями и сэкономленное время. Реальных данных ещё не было, поэтому перенос не нужен.

- **Папки заявок:** `Applications/<год>/<NN_Месяц>/<NNN_Фирма_Город_Должность>/` с `Company.md` (данные о фирме с источниками и датами проверки), резюме и письмом в Word и PDF, текстом письма и `Status.txt` (история каждой заявки). Месяц — двузначный номер с английским названием (`10_October`).
- **Шаблоны:** `Resume/` и `CoverLetter/` — ваши образцы в Word или PDF. PDF агент переводит в Word, сам PDF не меняется. Без шаблона нейтральный создаётся при первой настройке.
- **Статусы:** подготовлено, запланировано, не отправлено, отправлено и ждём ответа (с числом дней), адрес не существует, запрошены документы, приглашение на встречу (личная, онлайн или созвон), отказ в четырёх видах (вакансия недоступна, резюме не соответствует, квалификация не подходит, причина не указана). Благодарность работодателю, который ответил, записывается отдельно. Новые события журнала: `status_recorded` и `company_updated`.
- **Страница статистики:** доли успешных, ожидающих, отказных заявок и ошибок адреса; причины отказов; месячный лимит; сэкономленное время (оценка, допущения показаны); дни без ответа; сортировка и фильтры; три языка интерфейса (английский, русский, немецкий); кнопка очистки примеров. Схема `summary.js` — 1.4.
- **Страница готовности** и **отчёты** доступны на английском, русском и немецком.
- **Версии автоматически:** `VERSION` больше не правится вручную. Релизный workflow берёт номер из первого раздела `CHANGELOG.md`, записывает `VERSION` и создаёт релиз на GitHub.

## 1.5.1 — 9 октября 2026

Уточнение документации после выпуска 1.5.0: подсказки по Gmail теперь охватывают и одобренный коннектор, и встроенный браузер, а при недоступности обоих способов предлагают ручной вариант. Рабочий процесс и программный код не изменялись.

## 1.5.0 — 9 октября 2026

Сведены двуязычные процедуры работы на месяц и ясно описаны их границы.

- Добавлены правила ежемесячной подготовки, приоритета компаний с подтверждённым адресом подачи, индивидуальных CV/сопроводительных писем/текстов e-mail, общего лимита 44 заявки в месяц, ритма отправки, ежедневной проверки в 16:00, проверки Gmail «Запланированные», локальных архивов и восстановления, ежедневных отчётов и готовности профиля.
- Gmail можно подключить через существующий одобренный коннектор или встроенный браузер; способ выбирается после проверки реальных возможностей. Ручное копирование — запасной путь. Случайные серверы и хранение паролей/токенов не добавляются.
- Добавлен статический шаблон страницы готовности и уточнено, что лимит, согласия, расписание, отправка и архивирование заданы процедурами, а не техническими блокировками.
- В руководство пользователя добавлен раздел «Что не реализовано»: нет отдельного приложения для поиска/отправки, SMTP, фоновой службы, сервера базы данных или универсального планировщика. Единственное исключение с HTML/CSS/JavaScript — статистическая страница для показа, сортировки и фильтрации снимка, подготовленного агентом.
- Обновлены контракт данных, инструкции агенту, русское и английское руководства и обзорные страницы, примеры настроек, атрибуция и раздельные лицензии на код и документацию.
- Проверки страницы статистики охватывают повреждённые/дублированные данные, исторические границы месяца, пустые месяцы, отсутствие общего счётчика квоты и порядок технических ошибок. Локальный набор VM сообщает о 18 целевых проверках PASS; полная проверка браузера, агента, Gmail и рендеринга документов не подтверждена.

## 1.4.2 — 08.10.2026

Проверка логики всего комплекта; противоречия убраны.

- Прерванная первая настройка продолжается: `AGENTS.md` и `TODO_FOR_AI.md` говорят, что делать, если `workspace.json` есть, а `stage` не `ready`, с таблицей «сохранённый этап → следующий шаг» (раньше агент перешёл бы сразу к ежедневной работе).
- Ничего не спрашивается дважды: настройка поиска сначала читает рассказ и базу знаний, показывает уже известное в повторе ответов и сохраняет ответы также как подтверждённые факты в `goals` и `conditions`.
- Журнал начинается с папки человека (шаг A2); каждая запись в журнал при первой настройке идёт по процедуре с блокировкой.
- Ритм отправки: только варианты, которые есть в настройках (каждый допустимый рабочий день, каждый второй допустимый рабочий день); вопрос про «календарный день» убран.
- Проверка перед отправкой: формулировка лимита точная (это письмо даёт не более 44). Правило подсчёта: месяц — местный месяц человека; строки около границы месяца по UTC проверяются вручную.
- Сценарии приёмки FIRST-09 и FIRST-10. Дата выпуска в README исправлена.

## 1.4.1 — 08.10.2026

Первая настройка идёт в порядке, который описал автор: сначала рассказ человека о себе (голосом, если ничего не написано), затем документы, затем вопросы о поиске.

- `TODO_FOR_AI.md`, часть A, переписана в этом порядке: согласие, рассказ (агент говорит, куда его класть, и предлагает записать сейчас), документы, анализ и база знаний, интервью по пробелам, подтверждение, настройка поиска, почта, завершение. Новые этапы `story_ready` и `documents_ready`.
- Настройка поиска — одна таблица (что спрашивается, варианты, куда сохраняется): вид поиска, профессии, где живёт человек, радиус, **способ добираться (машина, поезд, автобус/трамвай, велосипед, пешком — любая комбинация)**, ограничения дороги, предпочтительные города, четыре языка, ритм отправки. Больше ничего не спрашивается; остальное остаётся с безопасными значениями.
- Определён `profile.json`: DATA_CONTRACT.md §3b и `examples/settings.example.json` (новые поля `goal_types`, `industries`, `excluded`, `employment_type`, `earliest_start_date`, `_allowed_values`; читаемые id). HTML-страницы «Установка» и «Профиль», руководство и спецификация используют те же формулировки. Сценарии приёмки FIRST-06…08.

## 1.4.0 — 07.10.2026

Агент теперь может начать сам, а человеку понятно, что и куда класть.

- **Файлы инструкций для агента существуют** как черновики: `AGENTS.md` (правила, их загружает Codex), `CLAUDE.md` (его загружает Claude Code, подключает `AGENTS.md`) и `TODO_FOR_AI.md` (первый запуск, продолжение, списки проверок для стандартных действий). Человеку достаточно сказать «Начинай»; агент представляется и задаёт по одному вопросу.
- **Готовые папки для материалов человека:** `Локальные_данные/Положите_сюда/` с `1_Мои_документы`, `2_Рассказ_о_себе` и `3_Шаблон_отчёта` (в каждой короткая инструкция, а также список вопросов для рассказа). Они входят в ZIP; личные файлы внутри Git игнорирует (`.gitignore` обновлён).
- **База знаний:** один Markdown-файл на человека, `persons/<person_id>/База_знаний/Жизнеописание.md` — всё жизнеописание в виде фактов с источником, статусом (`proposed` / `confirmed` / `rejected`), `use` и `sens`. Формат — в DATA_CONTRACT.md §3a. Факты подтверждает человек; в резюме идут только подтверждённые.
- **Интервью вместо формы:** агент проводит интервью по темам, голосом или текстом, и после каждой темы дословно сохраняет ответы. Описано и то, как заранее рассказать о себе голосом в любом чате Claude или ChatGPT.
- **Первый запуск** отслеживается в `workspace.json` (`stage`), поэтому прерванный первый запуск продолжается с того места, где остановился. `person_id` и `profile_id` — короткие читаемые id.
- HTML-страницы, USER_GUIDE.md, AI_BUILD_SPEC.md, ARCHITECTURE.md, DATA_CONTRACT.md и README согласованы: одна и та же картина в файле для ИИ и в HTML. Новые сценарии приёмки FIRST-01…05 и KB-01…04.
- Анкета в виде HTML-формы убрана из замысла; `source_documents/` и `templates/` у профиля заменены готовыми папками.

## 1.3.1 — 07.10.2026

- Страница статистики: данные теперь лежат в отдельном файле `summary.js` рядом со страницей. Для реального профиля агент копирует `index.html` без изменений и пишет только `summary.js`, поэтому файл страницы никогда не правят, а ошибка в данных не может его сломать. Если `summary.js` нет или он некорректен, страница сообщает об этом. `summary.json` и блок данных внутри HTML убраны.
- Решение: скриптов-помощников нет. Скрипту нужна среда выполнения, которой нет на чистой Windows, подтверждение при каждом запуске, и он не может принудить то, что агент способен пропустить; подсчёт делается штатными командами системы (см. ARCHITECTURE.md), остальное — обычные файлы.
- Автоматический выпуск: `.github/workflows/release.yml` создаёт тег и релиз на GitHub при изменении `VERSION`. Работает только на серверах GitHub и не входит в продукт.

## 1.3.0 — 07.10.2026

Проект теперь определён как только правила и файлы: **программного кода нет**. ИИ-агент следует записанным правилам и ведёт обычные файлы.

- ARCHITECTURE.md переписан: нет локальных команд, скриптов и модулей; стандартные действия — списки проверок, которые выполняет агент; в журнале одна строка на выполненное действие; правило единственного писателя — файл-метка.
- Защиты (лимит 44, «никогда не отправлять дважды», один пишущий в каждый момент) описаны прямо как порядок действий, а не технические замки. Полностью автоматическая отправка по умолчанию выключена и требует явного принятия пользователем этого ограничения.
- DATA_CONTRACT.md: убраны цепочка хешей, `command_id`, `request_hash`, `expected_revision`, `fsync` и checkpoint; оставлены `action_id` и `sequence`. ACCEPTANCE_TESTS.md: сценарии выполняются вручную в чате на синтетических данных и записываются в журнал.
- AI_BUILD_SPEC.md: этапы работы переписаны (файлы инструкций в Markdown вместо реализации); утверждения о коде убраны. Файл `examples/command.example.json` удалён.
- Страницы обзора и README приведены в соответствие.

## 1.2.0 — 07.10.2026

Первый выпуск с тегом: документация и страница статистики.

- Иллюстрированный обзор разбит на короткие страницы с меню (обзор, установка, профиль, архитектура, безопасность, рынок, план работ) на английском и русском, в стиле homensai.com и HomenS.AI Core: светлая и тёмная тема, переключатель языка, кнопка «Наверх», ссылки на автора на каждой странице. Шрифты IBM Plex включены в проект (SIL OFL 1.1).
- Новая страница статистики `dashboard_template/index.html`: год → месяц → день, сортировка по дате и по результату (успешно / неуспешно), фильтры, поиск, EN/RU. Показывает только синтетические примеры данных.
- Уточнён порядок установки: сначала агент, потом архив проекта, потом соединение. Пошаговое руководство есть в виде веб-страницы (`overview_install.html`) и в `USER_GUIDE.md`; правила для ИИ-агента — в разделе 10.1 `AI_BUILD_SPEC.md`.
- Формулировки: «автор идеи и разработчик» вместо «предполагаемого разработчика»; простой язык от третьего лица в README и REVIEW; видеообзор убран.
- Корневые `AI_BUILD_SPEC.md` и `DATA_CONTRACT.md` теперь английские (раньше это были русские копии); русская редакция — в `docs/ru`.
- `ARCHITECTURE.md`, `DATA_CONTRACT.md`, `ACCEPTANCE_TESTS.md`: контракт страницы статистики и сценарий DASH-05.
- Содержание документации 1.2 (ранее): ARCHITECTURE.md, один транзакционный журнал на человека, двуязычная структура.

## 1.0 – 1.1 — до 07.10.2026

Ранние черновики спецификации, обзора и руководства — до появления репозитория. Тегов нет.

---

© 2026 Serhii Khomenko / HomenS.AI · [homensai.com](https://homensai.com/) · [GitHub](https://github.com/HomenSAI) · [LinkedIn](https://www.linkedin.com/in/serhii-khomenko-homensai/) · [ORCID](https://orcid.org/0009-0009-5371-9717) · [DOI](https://doi.org/10.5281/zenodo.23160031) · info@homensai.com
