## Переменные состояния и вспомогательные функции.

default pair = 0               # номер текущей пары (1–4)
default current_floor = 0      # этаж, выбранный на этой паре
default visited_floors = []    # этажи, где ГГ уже побывал, по порядку
default task_results = {}      # результаты задач: {"1.1": True, ...}
default reputation = 0         # репутация дежурного, влияет на концовку
default escaped = False        # сбежал ли ГГ с пары в задаче 4.3

## True — на один этаж можно ходить несколько раз за день.
## False — каждый этаж только один раз.
define ALLOW_SAME_FLOOR = True

init python:

    def task_label(pair, floor):
        """Имя label задачи по паре и этажу. Например: task_label(2, 3) -> "task_p2_f3"."""
        return "task_p{}_f{}".format(pair, floor)

    def finish_task(code, success=True, rep=0):
        """Отметить результат задачи и изменить репутацию.
        code    — номер задачи строкой, например "1.1"
        success — выполнена ли задача
        rep     — сколько добавить к репутации (может быть отрицательным)
        """
        store.task_results[code] = success
        store.reputation += rep

    def floor_available(floor):
        """Можно ли сейчас пойти на этот этаж."""
        return ALLOW_SAME_FLOOR or floor not in store.visited_floors

    def tasks_done():
        """Сколько задач выполнено успешно."""
        return sum(1 for ok in store.task_results.values() if ok)
