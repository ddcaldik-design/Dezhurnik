## Мини-игра «Документы» для задачи 1.2.
##
## Сверху 7 пустых ячеек, снизу 7 перемешанных листов.
## Листы перетаскиваются мышкой в ячейки. Если положить лист в занятую
## ячейку, листы меняются местами. Кнопка «Готово» активна, когда все
## ячейки заполнены.
##
## Вызов: call screen docs_order  (перед первым вызовом — $ docs_reset())
## Результат проверки: docs_correct_count() — сколько листов на своём месте.
##
## Картинки: game/images/minigame/docs/doc0.png ... doc6.png (180x240)
## и slot.png (200x260). Правильный порядок — по номерам: doc0, doc1, ... doc6.
## Чтобы поменять листы, замени картинки (и при желании DOCS_COUNT).

init python:
    import random

    DOCS_COUNT = 7
    DOC_W, DOC_H = 180, 240          # размер листа
    SLOT_W, SLOT_H = 200, 260        # размер ячейки
    DOCS_GAP = 30                    # расстояние между ячейками
    DOCS_SLOT_Y = 230                # верхний ряд — ячейки
    DOCS_PILE_Y = 650                # нижний ряд — откуда берём листы

    def docs_slot_x(k):
        """X левого края ячейки номер k (ряд выровнен по центру экрана 1920)."""
        total = DOCS_COUNT * SLOT_W + (DOCS_COUNT - 1) * DOCS_GAP
        return (1920 - total) // 2 + k * (SLOT_W + DOCS_GAP)

    def docs_slot_pos(k):
        """Куда ставить лист, чтобы он оказался по центру ячейки k."""
        return (docs_slot_x(k) + (SLOT_W - DOC_W) // 2, DOCS_SLOT_Y + (SLOT_H - DOC_H) // 2)

    def docs_reset():
        """Перемешать листы и разложить их в нижний ряд."""
        order = list(range(DOCS_COUNT))
        while order == sorted(order):
            random.shuffle(order)
        store.docs_slots = [None] * DOCS_COUNT    # ячейка -> номер листа
        store.docs_home = {}                       # лист -> место в нижнем ряду
        for k, sid in enumerate(order):
            store.docs_home[sid] = (docs_slot_x(k) + (SLOT_W - DOC_W) // 2, DOCS_PILE_Y)
        store.docs_pos = dict(store.docs_home)     # лист -> где он сейчас

    def docs_place(drag_group, sid, pos):
        """Передвинуть лист sid в точку pos (с короткой анимацией)."""
        store.docs_pos[sid] = pos
        d = drag_group.get_child_by_name("doc%d" % sid)
        if d is not None:
            d.snap(pos[0], pos[1], 0.12)

    def docs_dragged(drags, drop):
        """Вызывается, когда игрок отпустил лист."""
        d = drags[0]
        group = d.drag_group
        sid = int(d.drag_name[3:])
        old = store.docs_slots.index(sid) if sid in store.docs_slots else None

        if drop is not None and drop.drag_name.startswith("slot"):
            k = int(drop.drag_name[4:])
            other = store.docs_slots[k]
            if old is not None:
                store.docs_slots[old] = None
            store.docs_slots[k] = sid
            docs_place(group, sid, docs_slot_pos(k))
            # в ячейке уже лежал другой лист — меняем их местами
            if other is not None and other != sid:
                if old is not None:
                    store.docs_slots[old] = other
                    docs_place(group, other, docs_slot_pos(old))
                else:
                    docs_place(group, other, store.docs_home[other])
        else:
            # отпустили мимо ячеек — лист возвращается в нижний ряд
            if old is not None:
                store.docs_slots[old] = None
            docs_place(group, sid, store.docs_home[sid])

        renpy.restart_interaction()
        return None

    def docs_all_filled():
        return None not in store.docs_slots

    def docs_correct_count():
        """Сколько листов лежит на своём месте."""
        return sum(1 for k, sid in enumerate(store.docs_slots) if sid == k)


default docs_slots = []
default docs_home = {}
default docs_pos = {}


screen docs_order():
    modal True
    add "bg pulcc"

    text "Разложи документы по порядку":
        xalign 0.5
        ypos 90
        size 56
        color "#ffffff"
        outlines [(4, "#000000", 0, 0)]

    draggroup:
        ## ячейки (принимают листы)
        for k in range(DOCS_COUNT):
            drag:
                drag_name "slot%d" % k
                draggable False
                droppable True
                xpos docs_slot_x(k)
                ypos DOCS_SLOT_Y
                child "images/minigame/docs/slot.png"

        ## листы (их можно тащить)
        for sid in range(DOCS_COUNT):
            drag:
                drag_name "doc%d" % sid
                droppable False
                drag_raise True
                dragged docs_dragged
                xpos docs_pos[sid][0]
                ypos docs_pos[sid][1]
                child "images/minigame/docs/doc%d.png" % sid

    textbutton "Готово":
        xalign 0.5
        ypos 960
        text_size 48
        sensitive docs_all_filled()
        action Return("check")
