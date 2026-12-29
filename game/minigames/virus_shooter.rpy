## Мини-игра «Вирусы» для задачи 1.1 — шутер в духе «Короля прерии».
##
## Управление: WASD — двигаться, стрелки — стрелять (можно по диагонали).
## Цель: продержаться, пока не кончится время, и добить оставшиеся вирусы.
## Жизней 2. Касание вируса отнимает жизнь и очищает поле. 0 жизней — поражение.
##
## Вызов: call screen virus_shooter
## Результат в _return: "win" или "lose".
##
## Картинки лежат в game/images/minigame/. Их можно заменить своими
## с теми же именами и размерами:
##   arena.png  1200x800 — поле (из komp.avif)
##   player.png ~72x72   — игрок (из igrok.png)
##   virus.png  ~50x60   — вирус (из virus.png)
##   bullet.png ~22x22   — пуля (из puli.png)
##   heart.png  ~35x44   — жизнь (из herts.png)

init python:
    import math
    import random
    import pygame

    class VirusShooter(renpy.Displayable):
        """Мини-игра: стрельба по вирусам на одном уровне."""

        ARENA_W = 1200
        ARENA_H = 800
        GAME_TIME = 40.0        # сколько секунд идёт волна вирусов
        LIVES = 2
        PLAYER_SPEED = 380.0    # пикселей в секунду
        BULLET_SPEED = 900.0
        SHOOT_DELAY = 0.18      # пауза между выстрелами
        PLAYER_R = 30           # радиусы для столкновений
        VIRUS_R = 24
        BULLET_R = 10
        END_PAUSE = 1.8         # сколько показывать надпись в конце

        # Клавиши: по скан-коду (работает при любой раскладке) и по коду клавиши.
        SCANCODES = {26: "up", 4: "left", 22: "down", 7: "right",
                     82: "s_up", 80: "s_left", 81: "s_down", 79: "s_right"}
        KEYCODES = {pygame.K_w: "up", pygame.K_a: "left", pygame.K_s: "down", pygame.K_d: "right",
                    pygame.K_UP: "s_up", pygame.K_LEFT: "s_left",
                    pygame.K_DOWN: "s_down", pygame.K_RIGHT: "s_right"}

        def __init__(self, **kwargs):
            super(VirusShooter, self).__init__(**kwargs)
            self.img_arena = renpy.displayable("images/minigame/arena.png")
            self.img_player = renpy.displayable("images/minigame/player.png")
            self.img_virus = renpy.displayable("images/minigame/virus.png")
            self.img_bullet = renpy.displayable("images/minigame/bullet.png")
            self.img_heart = renpy.displayable("images/minigame/heart.png")
            self.frame = Solid("#111111")
            self.reset()

        def reset(self):
            """Начальное состояние игры."""
            self.px = self.ARENA_W / 2.0
            self.py = self.ARENA_H / 2.0
            self.pressed = set()
            self.bullets = []    # [x, y, vx, vy]
            self.viruses = []    # [x, y, скорость]
            self.lives = self.LIVES
            self.kills = 0
            self.time_left = self.GAME_TIME
            self.shoot_cd = 0.0
            self.spawn_cd = 1.0
            self.invuln = 0.0
            self.result = None
            self.result_timer = 0.0
            self.last_st = None

        # ---------- логика ----------

        def action(self, ev):
            """Какое действие означает нажатая клавиша (или None)."""
            act = self.SCANCODES.get(getattr(ev, "scancode", None))
            if act is None:
                act = self.KEYCODES.get(ev.key)
            return act

        def axis(self, minus, plus):
            return (1 if plus in self.pressed else 0) - (1 if minus in self.pressed else 0)

        def spawn_virus(self):
            """Вирус появляется у одного из четырёх «ворот» по краям поля."""
            W, H = self.ARENA_W, self.ARENA_H
            gate = random.randint(0, 3)
            off = random.uniform(-60, 60)
            if gate == 0:
                x, y = W / 2 + off, -30
            elif gate == 1:
                x, y = W / 2 + off, H + 30
            elif gate == 2:
                x, y = -30, H / 2 + off
            else:
                x, y = W + 30, H / 2 + off
            # чем ближе к концу, тем быстрее вирусы
            progress = 1.0 - self.time_left / self.GAME_TIME
            speed = random.uniform(125, 170) + 85 * progress
            self.viruses.append([x, y, speed])

        def update(self, dt):
            if self.result:
                self.result_timer += dt
                return

            # движение игрока
            dx = self.axis("left", "right")
            dy = self.axis("up", "down")
            if dx or dy:
                n = math.hypot(dx, dy)
                self.px += dx / n * self.PLAYER_SPEED * dt
                self.py += dy / n * self.PLAYER_SPEED * dt
            r = self.PLAYER_R
            self.px = min(max(self.px, r), self.ARENA_W - r)
            self.py = min(max(self.py, r), self.ARENA_H - r)

            # стрельба
            self.shoot_cd -= dt
            sx = self.axis("s_left", "s_right")
            sy = self.axis("s_up", "s_down")
            if (sx or sy) and self.shoot_cd <= 0:
                n = math.hypot(sx, sy)
                self.bullets.append([self.px, self.py,
                                     sx / n * self.BULLET_SPEED, sy / n * self.BULLET_SPEED])
                self.shoot_cd = self.SHOOT_DELAY

            # таймер и появление вирусов
            self.time_left = max(0.0, self.time_left - dt)
            if self.time_left > 0:
                self.spawn_cd -= dt
                if self.spawn_cd <= 0:
                    progress = 1.0 - self.time_left / self.GAME_TIME
                    for i in range(random.randint(1, 2 + int(progress * 3))):
                        self.spawn_virus()
                    self.spawn_cd = random.uniform(0.85, 1.35) - 0.5 * progress

            # пули летят, улетевшие за край удаляются
            for b in self.bullets:
                b[0] += b[2] * dt
                b[1] += b[3] * dt
            self.bullets = [b for b in self.bullets
                            if -20 < b[0] < self.ARENA_W + 20 and -20 < b[1] < self.ARENA_H + 20]

            # вирусы ползут к игроку
            for v in self.viruses:
                ddx, ddy = self.px - v[0], self.py - v[1]
                dist = math.hypot(ddx, ddy) or 1.0
                v[0] += ddx / dist * v[2] * dt
                v[1] += ddy / dist * v[2] * dt

            # попадания пуль
            hit_r = self.VIRUS_R + self.BULLET_R
            alive = []
            for v in self.viruses:
                hit = None
                for b in self.bullets:
                    if math.hypot(v[0] - b[0], v[1] - b[1]) < hit_r:
                        hit = b
                        break
                if hit is not None:
                    self.bullets.remove(hit)
                    self.kills += 1
                else:
                    alive.append(v)
            self.viruses = alive

            # вирус коснулся игрока
            self.invuln = max(0.0, self.invuln - dt)
            if self.invuln <= 0:
                for v in self.viruses:
                    if math.hypot(v[0] - self.px, v[1] - self.py) < self.VIRUS_R + self.PLAYER_R:
                        self.lives -= 1
                        self.viruses = []
                        self.bullets = []
                        self.invuln = 1.5
                        if self.lives <= 0:
                            self.result = "lose"
                        break

            # победа: время вышло и вирусов не осталось
            if not self.result and self.time_left <= 0 and not self.viruses:
                self.result = "win"

        # ---------- отрисовка ----------

        def blit_center(self, r, d, x, y, st, at):
            surf = renpy.render(d, 1920, 1080, st, at)
            w, h = surf.get_size()
            r.blit(surf, (int(x - w / 2), int(y - h / 2)))

        def render(self, width, height, st, at):
            dt = 0.0 if self.last_st is None else min(st - self.last_st, 0.05)
            self.last_st = st
            self.update(dt)

            r = renpy.Render(width, height)
            ox = int((width - self.ARENA_W) / 2)
            oy = int((height - self.ARENA_H) / 2) + 40

            # рамка «монитора» и поле
            r.blit(renpy.render(self.frame, self.ARENA_W + 40, self.ARENA_H + 40, st, at), (ox - 20, oy - 20))
            r.blit(renpy.render(self.img_arena, self.ARENA_W, self.ARENA_H, st, at), (ox, oy))

            for v in self.viruses:
                self.blit_center(r, self.img_virus, ox + v[0], oy + v[1], st, at)
            for b in self.bullets:
                self.blit_center(r, self.img_bullet, ox + b[0], oy + b[1], st, at)
            # во время неуязвимости игрок мигает
            if self.invuln <= 0 or int(self.invuln * 10) % 2 == 0:
                self.blit_center(r, self.img_player, ox + self.px, oy + self.py, st, at)

            # верхняя панель: жизни, время, счёт
            for i in range(self.lives):
                r.blit(renpy.render(self.img_heart, 60, 60, st, at), (ox + i * 44, oy - 72))
            info = Text("Время: {}    Вирусов уничтожено: {}".format(
                int(math.ceil(self.time_left)), self.kills), size=34, color="#ffffff")
            surf = renpy.render(info, width, height, st, at)
            r.blit(surf, (ox + self.ARENA_W - surf.get_size()[0], oy - 64))

            if self.time_left <= 0 and not self.result:
                self.blit_center(r, Text("Добей оставшиеся вирусы!", size=44, color="#ffdd55", outlines=[(3, "#000000", 0, 0)]),
                                 width / 2, oy + 40, st, at)

            # надпись в конце
            if self.result:
                msg = "Компьютер спасён!" if self.result == "win" else "Вирусы победили..."
                col = "#7dff9a" if self.result == "win" else "#ff6b6b"
                self.blit_center(r, Text(msg, size=80, color=col, outlines=[(4, "#000000", 0, 0)]),
                                 width / 2, height / 2, st, at)
                if self.result_timer >= self.END_PAUSE:
                    renpy.timeout(0)

            renpy.redraw(self, 0)
            return r

        # ---------- клавиатура ----------

        def event(self, ev, x, y, st):
            if self.result and self.result_timer >= self.END_PAUSE:
                return self.result

            if ev.type in (pygame.KEYDOWN, pygame.KEYUP):
                act = self.action(ev)
                if act is not None:
                    if ev.type == pygame.KEYDOWN:
                        self.pressed.add(act)
                    else:
                        self.pressed.discard(act)
                    # не даём Ren'Py обработать эти клавиши (например, S — скриншот)
                    raise renpy.IgnoreEvent()
            return None


screen virus_shooter():
    modal True
    default game = VirusShooter()
    add Solid("#000000")
    add game
    text "WASD — двигаться    Стрелки — стрелять":
        xalign 0.5
        yalign 0.99
        size 28
        color "#aaaaaa"
