## Мини-игра «Диван» для задачи 1.3 — кликер на время.
##
## Нужно кликнуть по дивану SOFA_CLICKS раз за SOFA_TIME секунд.
## Время пошло с первого клика.
##
## Вызов: $ sofa_reset()  и  call screen sofa_clicker
## Результат в _return: True — успел, False — не успел.
##
## Картинка дивана: game/images/minigame/sofa.png (примерно 640x340).

init python:
    import time

    SOFA_CLICKS = 100     # сколько кликов нужно
    SOFA_TIME = 10.0      # за сколько секунд

    def sofa_reset():
        """Сбросить счётчик перед новой попыткой."""
        store.sofa_clicks = 0
        store.sofa_start = None

    def sofa_time_left():
        """Сколько секунд осталось."""
        if store.sofa_start is None:
            return SOFA_TIME
        return max(0.0, SOFA_TIME - (time.time() - store.sofa_start))

    def sofa_click():
        """Клик по дивану. Первый клик запускает время."""
        if store.sofa_start is None:
            store.sofa_start = time.time()
        if sofa_time_left() <= 0:
            return None
        store.sofa_clicks += 1
        if store.sofa_clicks >= SOFA_CLICKS:
            return True     # успел — мини-игра закончена
        return None

    def sofa_tick():
        """Проверка каждые 0.05 с: если время вышло — проигрыш."""
        if store.sofa_start is not None and sofa_time_left() <= 0:
            return store.sofa_clicks >= SOFA_CLICKS
        return None


default sofa_clicks = 0
default sofa_start = None


## диван немного подпрыгивает при наведении, чтобы было видно, куда жать
transform sofa_hover_tf:
    zoom 1.03

screen sofa_clicker():
    modal True

    add "bg koridor3"
    add Solid("#000000a0")

    timer 0.05 repeat True action Function(sofa_tick)

    $ sofa_left = sofa_time_left()

    text "Тащи диван!":
        xalign 0.5
        ypos 70
        size 72
        color "#ffffff"
        outlines [(4, "#000000", 0, 0)]

    if sofa_start is None:
        text "Кликни по дивану — и время пойдёт. Нужно [SOFA_CLICKS] кликов за [SOFA_TIME:.0f] секунд.":
            xalign 0.5
            ypos 170
            size 34
            color "#ffdd55"
    else:
        text "Осталось: [sofa_left:.1f] с":
            xalign 0.5
            ypos 170
            size 44
            color "#ffdd55"

    imagebutton:
        idle "images/minigame/sofa.png"
        hover At("images/minigame/sofa.png", sofa_hover_tf)
        xalign 0.5
        yalign 0.55
        action Function(sofa_click)

    vbox:
        xalign 0.5
        ypos 860
        spacing 12

        text "Кликов: [sofa_clicks] / [SOFA_CLICKS]":
            xalign 0.5
            size 40
            color "#ffffff"
            outlines [(3, "#000000", 0, 0)]

        bar:
            value StaticValue(sofa_clicks, SOFA_CLICKS)
            xsize 900
            ysize 40
            xalign 0.5

        bar:
            value StaticValue(sofa_left, SOFA_TIME)
            xsize 900
            ysize 20
            xalign 0.5
