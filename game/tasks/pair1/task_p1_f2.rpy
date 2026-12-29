## Задача 1.2 — Артемка и Дамбо
## Пара 1, этаж 2.
## Мини-игра «Документы» (minigames/docs_order.rpy): разложить листы по порядку.
## 3 попытки. Получилось — задача выполнена, не получилось — провал.

label task_p1_f2:
    scene bg hay
    with fade

    "На втором этаже слишком громко. Вы идёте на шум."

    show artemka zov at left
    show dambo chort at right
    with dissolve

    ## ругаются, не замечая ГГ
    artemka "Это из-за тебя нас выгнали!"
    dambo "Из-за меня? Это ты сказал преподу, что Земля плоская!"
    artemka "А чё, она круглая, что ли? Я не видел."
    dambo "Ты валенок, Артемка."
    artemka "Сам валенок!"
    dambo "Я не валенок. Я стратег."
    artemka "Стратег-валенок!"

    ## заметили
    artemka "Э."
    artemka "Ты чё встал?"
    dambo "Да. Чё встал?"
    gg "Вообще-то сейчас пара. Идите на пары. Я дежурный."

    show dambo def
    dambo "А-а-а..."
    dambo "Дежурный, значит."
    dambo "Значит, умный."
    dambo "А ну-ка сделай нам вот эти документики. За нас."

    show artemka dum
    artemka "Дамбо, ты чё?"
    artemka "Зачем этому чм***нику наши документы давать?"

    show dambo rad
    dambo "Артемка, ну чмошник, да."
    dambo "Зато бесплатный."

    show artemka xitr
    artemka "Ахахаха! Точно!"

    dambo "Короче, дежурный. Разложи по порядку."
    dambo "Сделаешь плохо — закончишь плохо."

    "Дамбо сунул вам в руки стопку листов. Похоже, их надо разложить по цветам радуги."
    "Перетаскивайте листы мышкой в ячейки сверху и нажмите «Готово»."

    $ docs_attempts = 3
    $ docs_reset()

label task_p1_f2_game:
    $ quick_menu = False
    $ _rollback = False
    call screen docs_order
    $ quick_menu = True
    $ _rollback = True
    $ docs_right = docs_correct_count()

    scene bg hay

    if docs_right == DOCS_COUNT:
        jump task_p1_f2_win

    $ docs_attempts -= 1
    show artemka xitr at left
    show dambo chort at right
    with dissolve

    dambo "Не-не-не. Неправильно."
    dambo "На своём месте всего [docs_right] из [DOCS_COUNT]."

    if docs_attempts > 0:
        if docs_attempts == 1:
            dambo "Последняя попытка. Подумай. Хотя бы раз в жизни."
        else:
            dambo "Давай ещё раз."
        jump task_p1_f2_game

    jump task_p1_f2_lose


## ---------- Справился ----------
label task_p1_f2_win:
    show dambo rad at right
    show artemka dum at left
    with dissolve

    dambo "Опа. Красиво."
    dambo "Умный дежурный. Уважаю."
    artemka "Ты чё такой умный?"
    artemka "В капусте тебя, что ли, нашли?"
    artemka "Небось и таблицу умножения до конца знаешь, да?"
    artemka "У нас в деревне таких умных на тракторе катают. Для смеха."
    artemka "Профессор кислых щей."
    dambo "Артемка, хватит."
    artemka "Ладно-ладно. Иди дежурь, агроном."

    hide artemka
    hide dambo
    with dissolve
    "Они наконец ушли на пару. Кажется."

    $ finish_task("1.2", True, rep=1)
    return


## ---------- Не справился ----------
label task_p1_f2_lose:
    dambo "Я же предупреждал."
    show artemka zov at left
    artemka "Плохо закончишь! Плохо закончишь!"
    dambo "Артемка, пошли. Он даже радугу не знает."
    artemka "Каждый охотник желает знать... а он не желает!"

    hide artemka
    hide dambo
    with dissolve
    "Они забрали листы и ушли, громко хлопнув дверью."
    "Вы остались стоять посреди коридора. Радуга так и осталась для вас загадкой."

    $ finish_task("1.2", False, rep=-1)
    return
