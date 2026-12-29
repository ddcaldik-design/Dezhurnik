## Главный файл: начало игры, цикл учебного дня и концовки.

label start:
    scene bg college
    with fade

    "Утро. Начало дня в колледже."
    "Сегодня меня назначили дежурным по коридорам."
    "И вот наши три дежурных."

    show ersabai def at left
    show gg def at center
    show gg2 def at right
    with dissolve

    "Ерсабай. Он тоже дежурный. Правда, его обычно не найти."
    "Я. С повязкой и чувством долга."
    "И она. Третья дежурная. Про неё пока почти ничего не известно."
    "Четыре пары, четыре этажа. Что может пойти не так?"

    ## Цикл дня: 4 пары. Перед каждой парой выбираем этаж
    ## и вызываем задачу task_p<пара>_f<этаж>.
    $ pair = 1
    while pair <= 4 and not escaped:
        call pair_intro
        call screen floor_select
        $ current_floor = _return
        $ visited_floors.append(current_floor)
        call expression task_label(pair, current_floor)
        $ pair += 1

    if escaped:
        jump ending_escape
    jump ending_day


## Заставка «N-я пара».
label pair_intro:
    scene bg temno
    with fade
    score_say "{size=+40}[pair]-я пара{/size}{w=1.2}{nw}"
    return


## ---------- Концовки ----------

## Обычный конец дня. Пороги репутации подберём, когда задачи будут готовы.
label ending_day:
    scene bg hall
    with fade
    "Звенит последний звонок. Дежурство окончено."

    ## итоговая оценка — на фоне ковра
    scene bg kover
    with fade
    $ done = tasks_done()
    "Задач выполнено: [done] из 4."

    if newspaper_headline:
        "А в колледжной газете вышла статья про вас: «[newspaper_headline]»."

    if reputation >= 3:
        score_say "{size=+30}Концовка: Легенда коридоров{/size}"
    elif reputation >= 0:
        score_say "{size=+30}Концовка: Обычный день{/size}"
    else:
        score_say "{size=+30}Концовка: Худший дежурный{/size}"
    return


## Побег с 4-й пары (задача 4.3).
label ending_escape:
    scene bg street
    with fade
    show ersabai def
    with dissolve
    "Мы с Ерсабаем выскочили из колледжа, пока никто не видел."
    "Два дежурных сбежали с дежурства. Кто теперь будет следить за коридорами?"
    "Дежурство, коридоры, этажи — всё осталось позади."
    centered "{size=+30}Концовка: Побег{/size}"
    return
