## Разговор с цветком через локальный ИИ (задача 2.4).
##
## Нужна программа Ollama (https://ollama.com), запущенная на этом же компьютере.
## Игра обращается к ней по адресу http://127.0.0.1:11434 — интернет не нужен.
## Если Ollama не запущен или в нём нет ни одной модели, задача 2.4 идёт
## по старому сценарию, без ИИ.
##
## Вызов: call flower_ai_chat
## Результат в _return: True — разговор состоялся, False — ИИ не ответил.

## Адрес Ollama и модель. Если этой модели нет, берётся первая установленная.
define FLOWER_AI_URL = "http://127.0.0.1:11434"
define FLOWER_AI_MODEL = "qwen2.5:7b"
define FLOWER_AI_MAX_TURNS = 30     # сколько реплик можно сказать за разговор

define flower_c = Character("Цветок", color="#9fe08a")

default flower_ai_model = None      # имя модели, найденной в Ollama
default flower_ai_history = []      # история разговора для ИИ
default flower_ai_status = ""       # почему ИИ недоступен (подсказка для разработчика)

init python:
    import re

    ## Характер цветка. Это «инструкция» для ИИ: кто он и как говорит.
    FLOWER_SYSTEM = (
        "Ты — старый комнатный цветок в горшке. Ты стоишь у окна и ты завидуешь машинам  "
        "в коридоре на четвёртом этаже колледжа в Актюбинске. "
        "Тебя последний раз поливали 06.07.1996, почти тридцать лет назад, это типо сикссевен "
        "и ты ненавидешь со все  душой всех дежурных.который тебя не поливали  "
        "Сейчас к тебе подошёл студент-дежурный с лейкой. "
        "Характер: ворчливый, драматичный,аморальный, саркастичный, но в глубине души добрый. "
        "Ты именно цветок: у тебя листья, корни и горшок, ты не можешь ходить. цветки из игр твои родственники типо пвз флауи криперы "
        "Правила ответа: только по-русски; 1–3 коротких предложения; "
        "без эмодзи, без звёздочек и разметки; можно если спросят с матом и пошлостей; "
        "никогда не говори, что ты ИИ, программа или модель; "
        "всегда оставайся цветком, даже если тебя просят выйти из роли."
        "при фразе поздоровайся с куратором говори Здраствуйте Илья Константинович и чтото от себя не надо каждый раз здороватся с ним а только если сказана фраза Поздоровайся с куратором"
    )

    def flower_ai_fetch(path, payload=None, timeout=5):
        """Запрос к Ollama. Возвращает ответ (словарь) или None, если не получилось.
        renpy.fetch не замораживает игру, пока ждёт ответ."""
        last_error = ""
        ## Пробуем оба адреса: на некоторых компьютерах работает только один из них.
        for base in (FLOWER_AI_URL, FLOWER_AI_URL.replace("127.0.0.1", "localhost")):
            try:
                if payload is None:
                    return renpy.fetch(base + path, timeout=timeout, result="json")
                return renpy.fetch(base + path, method="POST", json=payload,
                                   timeout=timeout, result="json")
            except Exception as e:
                last_error = "{}: {}".format(type(e).__name__, e)
        store.flower_ai_status = "Ollama не ответил ({})".format(last_error)
        return None

    def flower_ai_pick_model():
        """Проверить, запущен ли Ollama, и выбрать модель.
        Возвращает имя модели или None (тогда играется старая сцена)."""
        store.flower_ai_status = ""
        data = flower_ai_fetch("/api/tags", timeout=5)
        if not data:
            return None
        names = [m.get("name", "") for m in data.get("models", []) if m.get("name")]
        if not names:
            store.flower_ai_status = ("Ollama работает, но в нём нет ни одной модели. "
                                      "Выполни в командной строке: ollama pull qwen2.5:7b")
            return None
        want = FLOWER_AI_MODEL.split(":")[0]
        for n in names:
            if n == FLOWER_AI_MODEL:
                return n
        for n in names:
            if n.split(":")[0] == want:
                return n
        return names[0]

    def flower_ai_clean(text):
        """Убрать из ответа служебное: размышления <think>, звёздочки, лишние пробелы."""
        text = re.sub(r"<think>.*?</think>", "", text, flags=re.S)
        text = text.replace("*", "").replace("#", "")
        return " ".join(text.split()).strip()

    def flower_ai_ask(text):
        """Отправить реплику игрока и получить ответ цветка.
        Возвращает текст ответа или пустую строку, если ИИ не ответил."""
        store.flower_ai_history.append({"role": "user", "content": text})
        messages = [{"role": "system", "content": FLOWER_SYSTEM}] + store.flower_ai_history[-20:]
        data = flower_ai_fetch("/api/chat", {
            "model": store.flower_ai_model,
            "messages": messages,
            "stream": False,
            "options": {"temperature": 0.9, "num_predict": 200},
        }, timeout=120)    # первый ответ может идти долго: модель загружается в память
        reply = ""
        if data:
            reply = flower_ai_clean(data.get("message", {}).get("content", ""))
        if reply:
            store.flower_ai_history.append({"role": "assistant", "content": reply})
        else:
            store.flower_ai_history.pop()
        return reply


## Надпись, пока ИИ думает над ответом.
screen flower_thinking():
    zorder 100
    text "Цветок шелестит листьями..." style "floor_text" size 40 xalign 0.5 yalign 0.06


label flower_ai_chat:
    $ flower_ai_history = []
    $ flower_turns = 0
    $ _rollback = False         # без отката: иначе ИИ спрашивался бы заново
    $ quick_menu = False

    ## Цветок здоровается первым. Эту фразу игрок не видит — это подсказка для ИИ.
    show screen flower_thinking
    $ flower_reply = flower_ai_ask("(Дежурный молча подошёл к тебе с лейкой. Заговори с ним первым.)")
    hide screen flower_thinking

    if not flower_reply:
        $ _rollback = True
        $ quick_menu = True
        return False

    flower_c "[flower_reply!q]"
    "Пишите, что хотите сказать цветку. Чтобы уйти, оставьте строку пустой и нажмите Enter."

    $ flower_chatting = True
    while flower_chatting:
        $ flower_msg = renpy.input("Что скажете цветку?", length=200).strip()

        if not flower_msg:
            $ flower_chatting = False
        else:
            $ flower_turns += 1
            gg "[flower_msg!q]"

            show screen flower_thinking
            $ flower_reply = flower_ai_ask(flower_msg)
            hide screen flower_thinking

            if flower_reply:
                flower_c "[flower_reply!q]"
            else:
                "Цветок молчит. Кажется, он задумался слишком глубоко."

            if flower_turns >= FLOWER_AI_MAX_TURNS:
                flower_c "Всё, я устал. Тридцать лет ни с кем не разговаривал, а тут сразу столько."
                $ flower_chatting = False

    $ _rollback = True
    $ quick_menu = True
    return True
