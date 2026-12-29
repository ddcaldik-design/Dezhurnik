## Выбор ответа на время (используется в задаче 2.1 — единственное место с таймером).
##
## Вызов: call screen timed_choice(question, answers, seconds)
##   question — текст вопроса (показывается сверху)
##   answers  — список пар (текст ответа, значение)
##   seconds  — сколько секунд даётся на ответ
## Результат в _return: значение выбранного ответа или "timeout", если время вышло.

screen timed_choice(question, answers, seconds=8.0):
    modal True
    default t = seconds

    ## каждые 0.05 с уменьшаем время; когда закончилось — возвращаем "timeout"
    timer 0.05 repeat True action If(t > 0.05, SetScreenVariable("t", t - 0.05), Return("timeout"))

    frame:
        xalign 0.5
        ypos 60
        xmaximum 1500
        padding (40, 25)
        text question:
            size 40
            xalign 0.5
            text_align 0.5

    vbox:
        style_prefix "choice"
        for caption, value in answers:
            textbutton caption action Return(value)

    vbox:
        xalign 0.5
        ypos 900
        spacing 8
        text "Осталось: [t:.1f] с":
            xalign 0.5
            size 30
            color "#ffdd55"
            outlines [(3, "#000000", 0, 0)]
        bar:
            value StaticValue(t, seconds)
            xsize 800
            ysize 24
            xalign 0.5
