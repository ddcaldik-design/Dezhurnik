#Экран выбора этажа перед каждой парой.
#Фон — тёмная стена с лампой (bg temno, ставится в pair_intro).
#Возвращает номер этажа (1–4) через _return.

style floor_text:
    color "#ffffff"
    outlines [(4, "#000000", 0, 0)]
style floor_button_text:
    idle_color "#ffffff"
    hover_color "#ffdd55"
    insensitive_color "#888888"
    outlines [(4, "#000000", 0, 0)]
    size 52
screen floor_select():
    modal True
    vbox:
        xalign 0.5
        yalign 0.5
        spacing 30
        text "Пара [pair]. Куда пойти?" style "floor_text" size 60 xalign 0.5
        null height 20
        for f in range(1, 5):
            textbutton "[f] этаж":
                xalign 0.5
                text_style "floor_button_text"
                sensitive floor_available(f)
                action Return(f)
