## Задача 2.1 — Колледжная газета (интервью-допрос)
## Пара 2, этаж 1.
## ГГ темнеет в глазах — и он в тёмной комнате с лампой. Кэтрин Рейчел берёт интервью,
## Процид стоит рядом и мычит на каждый странный ответ.
## 10 вопросов, на каждый 8 секунд (minigames/timed_choice.rpy).
## Эмоции Кэтрин: задаёт вопрос — voproc, нормальный ответ — def, странный — zloya.
## В конце — оценка редакции и заголовок статьи (попадает в финал дня).

## ---------- Вопросы ----------
## Каждый вопрос: (текст, [(ответ, "norm" или "weird"), ...])
## "norm" — нормальный ответ, "weird" — курьёзный.
init python:
    INTERVIEW_TIME = 8.0

    INTERVIEW = [
        ("Представьтесь, пожалуйста.", [
            ("Без адвоката отвечать не буду.", "weird"),
            ("Я дежурный по коридорам.", "norm"),
            ("Я — тень коридоров. Меня не существует.", "weird"),
        ]),
        ("Как давно вы учитесь в колледже?", [
            ("Второй год.", "norm"),
            ("С шестого июля тысяча девятьсот девяносто шестого.", "weird"),
            ("Я тут родился.", "weird"),
        ]),
        ("Зачем вообще нужны дежурные?", [
            ("Чтобы было кому поливать цветы раз в тридцать лет.", "weird"),
            ("Это секретная информация.", "weird"),
            ("Следить за порядком в коридорах.", "norm"),
        ]),
        ("Что самое сложное в дежурстве?", [
            ("Голуби.", "weird"),
            ("Уговаривать всех идти на пары.", "norm"),
            ("Не уснуть.", "weird"),
        ]),
        ("Ваше любимое место в колледже?", [
            ("Подвал. Там спокойно... слишком спокойно.", "weird"),
            ("Туалет на втором этаже. Там поют.", "weird"),
            ("Библиотека.", "norm"),
        ]),
        ("Что бы вы изменили в колледже?", [
            ("Сделал бы больше розеток в аудиториях.", "norm"),
            ("Разрешил бы Роблокс на парах.", "weird"),
            ("Отнёс бы диван обратно на чердак.", "weird"),
        ]),
        ("Как вы относитесь к опозданиям?", [
            ("Время — это иллюзия.", "weird"),
            ("Плохо, но всякое бывает.", "norm"),
            ("Я сам опоздал на это интервью.", "weird"),
        ]),
        ("Кого из преподавателей вы уважаете больше всего?", [
            ("Мисс Онитайгер. Особенно её компьютер.", "weird"),
            ("Завхоза. У него радикулит, а он всё равно помогает.", "weird"),
            ("Всех одинаково.", "norm"),
        ]),
        ("Ваш совет первокурсникам?", [
            ("Не прогуливайте и ходите на пары.", "norm"),
            ("Никогда не нажимайте на рекламу айфонов.", "weird"),
            ("Учите азбуку Морзе. Пригодится.", "weird"),
        ]),
        ("И последний вопрос. Почему мы сидим в тёмной комнате с лампой?", [
            ("Потому что это допрос, а не интервью.", "weird"),
            ("Чтобы было атмосферно.", "weird"),
            ("Не знаю. Я просто шёл по коридору.", "norm"),
        ]),
    ]

    ## реакции Кэтрин, идут по кругу
    INTERVIEW_NORM = ["Записываю.", "Хороший ответ.", "Так. Отлично.", "Чётко.", "Принято.",
                      "Это пойдёт в статью.", "Вот это я понимаю."]
    INTERVIEW_WEIRD = ["Вы издеваетесь?", "...Это я печатать не буду.", "Процид, не записывай.",
                       "Серьёзнее, пожалуйста.", "Это интервью, а не стендап.",
                       "Я сейчас лампу выключу.", "Ещё одна такая шутка — и вы на первой полосе."]
    INTERVIEW_TIMEOUT = ["Время! Пишу «затруднился ответить».", "Молчание — тоже ответ. Плохой.",
                         "Вы уснули?"]
    PROLICD_MOO = ["Ммм...", "Мм-мм.", "Ммммм!", "М-м.", "Мммм...", "Мм."]

    def interview_grade(norm):
        """Оценка редакции и заголовок статьи по числу нормальных ответов."""
        if norm >= 10:
            return "S", "ИДЕАЛЬНЫЙ ДЕЖУРНЫЙ: ГЕРОЙ, КОТОРОГО МЫ ЗАСЛУЖИЛИ"
        if norm >= 8:
            return "A", "ОБРАЗЦОВЫЙ ДЕЖУРНЫЙ: КОЛЛЕДЖ В НАДЁЖНЫХ РУКАХ"
        if norm >= 5:
            return "B", "ДЕЖУРНЫЙ КАК ДЕЖУРНЫЙ"
        if norm >= 3:
            return "C", "ДЕЖУРНЫЙ С ОСОБЕННОСТЯМИ"
        return "D", "КТО ВООБЩЕ ПУСТИЛ ЕГО ДЕЖУРИТЬ?"

default newspaper_headline = None   ## заголовок статьи — покажем в финале дня

## Текст по центру экрана: белый с чёрной обводкой (для итогов интервью)
define score_say = Character(None, kind=centered, what_color="#ffffff", what_outlines=[(3, "#000000", 0, 0)])

transform k_center:
    xalign 0.5
    yalign 1.0

transform p_left:
    xalign 0.0
    yalign 1.0

transform p_right:
    xalign 1.0
    yalign 1.0


label task_p2_f1:
    scene bg missnigi
    with fade

    "Вы шли по коридору первого этажа."
    "Вдруг в глазах потемнело."

    scene black
    with fade
    pause 0.8

    scene bg dopros
    with fade

    "Вы очнулись на стуле. Перед вами стол и яркая лампа."

    show ketrin def at k_center
    show prolicd def at p_right
    with dissolve

    gg "Где я?.."
    ketrin "В редакции колледжной газеты."
    ketrin "Кэтрин Рейчел. А это Процид, он записывает."
    prolicd "Мм."
    ketrin "У нас к вам несколько вопросов. На каждый — пара секунд."
    ketrin "Отвечайте быстро и честно."
    gg "А можно было просто подойти в коридоре?"
    ketrin "Нельзя."

    $ iq = 0
    $ int_norm = 0
    $ int_weird = 0
    $ int_moo = 0
    $ prolicd_side = "right"

    while iq < len(INTERVIEW):
        $ q_text, q_answers = INTERVIEW[iq]
        $ q_choices = [(a, k) for k, (a, kind) in enumerate(q_answers)]

        show ketrin voproc
        ketrin "[q_text]"

        $ quick_menu = False
        call screen timed_choice(q_text, q_choices, INTERVIEW_TIME)
        $ quick_menu = True

        if _return == "timeout":
            gg "..."
            show ketrin zloya
            $ line = INTERVIEW_TIMEOUT[iq % len(INTERVIEW_TIMEOUT)]
            ketrin "[line]"
            $ int_weird += 1
            $ moo = True
        else:
            $ ans_text, ans_kind = q_answers[_return]
            gg "[ans_text]"
            if ans_kind == "norm":
                show ketrin def
                $ line = INTERVIEW_NORM[int_norm % len(INTERVIEW_NORM)]
                ketrin "[line]"
                $ int_norm += 1
                $ moo = False
            else:
                show ketrin zloya
                $ line = INTERVIEW_WEIRD[int_weird % len(INTERVIEW_WEIRD)]
                ketrin "[line]"
                $ int_weird += 1
                $ moo = True

        ## Процид мычит на каждый странный ответ и переходит на другую сторону
        if moo:
            if prolicd_side == "right":
                show prolicd def at p_left
                $ prolicd_side = "left"
            else:
                show prolicd def at p_right
                $ prolicd_side = "right"
            with move
            $ line = PROLICD_MOO[int_moo % len(PROLICD_MOO)]
            prolicd "[line]"
            $ int_moo += 1

        $ iq += 1

    ## ---------- Итоги ----------
    show ketrin def
    ketrin "Спасибо за интервью."
    ketrin "Сейчас посчитаем."

    $ int_grade, newspaper_headline = interview_grade(int_norm)

    if int_moo >= 7:
        prolicd "Ммммммммм!!!"
        ketrin "Процид говорит, что это худшее интервью в его жизни."
    elif int_moo >= 4:
        prolicd "Мм. Мм-мм."
        ketrin "Процид говорит, что бывало и хуже. Но редко."
    elif int_moo >= 1:
        prolicd "Мм."
        ketrin "Процид в целом доволен."
    else:
        prolicd "..."
        ketrin "Процид даже ни разу не замычал. Такого не было никогда."

    score_say "{size=+10}Оценка редакции: [int_grade]{/size}\n\nНормальных ответов: [int_norm] из 10\nКурьёзных: [int_weird]\nПроцид промычал: [int_moo] раз"

    ## за 10 из 10 игрок сам придумывает заголовок
    if int_norm == 10:
        ketrin "Десять из десяти. Такого у нас ещё не было."
        ketrin "Заголовок можете придумать сами."
        $ my_title = renpy.input("Придумайте заголовок статьи:", length=60).strip()
        if my_title:
            $ newspaper_headline = my_title

    score_say "{size=+20}Заголовок статьи:{/size}\n\n{size=+30}«[newspaper_headline]»{/size}"

    if int_grade in ("S", "A"):
        $ finish_task("2.1", True, rep=1)
    elif int_grade == "D":
        $ finish_task("2.1", False, rep=-1)
    else:
        $ finish_task("2.1", True)

    ketrin "Можете идти."

    scene black
    with fade
    pause 0.6
    scene bg missnigi
    with fade

    "В глазах снова потемнело — и вы стоите в том же коридоре."
    "Как будто ничего и не было."
    "Только в кармане откуда-то взялась визитка: «Колледжная газета. Мы всё видим»."
    return
