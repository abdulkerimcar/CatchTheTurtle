import turtle as t
import random

FONT_MAIN = ("Arial", 18, "bold")
FONT_BIG  = ("Arial", 26, "bold")
FONT_HUD  = ("Arial", 16, "bold")

BG_COLOR = "Light Blue"
TURTLE_COLOR = "green"
TURTLE_SHAPE = "turtle"
GRID_SIZE = 10
GRID_X = [-20, -10, 0, 10, 20]
GRID_Y = [ 20,  10, 0, -10, -20]

DIFFICULTIES = {
    "EASY":   900,
    "NORMAL": 650,
    "HARD":   450,
    "INSANE": 300
}

GAME_DURATION = 30           # saniye
INITIAL_DIFFICULTY = "NORMAL"


class WhackGame:
    def __init__(self):
        self.sc = t.Screen()
        self.sc.title("Turtle Whack!")
        self.sc.bgcolor(BG_COLOR)
        self.sc.setup(width=800, height=700)

        # state
        self.running = False
        self.paused = False
        self.time_left = GAME_DURATION
        self.score = 0
        self.high_score = 0
        self.spawn_interval = DIFFICULTIES[INITIAL_DIFFICULTY]
        self.active_mole = None
        self.timer_job = None
        self.spawn_job = None

        # actors
        self.moles = []
        self._build_grid()

        # UI turtles
        self.hud_t = self._mk_pen(0, 300, "dark blue")
        self.time_t = self._mk_pen(0, 260, "red")
        self.menu_t = self._mk_pen(0, 40, "black")
        self.tip_t  = self._mk_pen(0, -280, "black")
        self.title_t= self._mk_pen(0, 170, "dark blue")

        # draw initial
        t.tracer(False)
        self._show_menu()
        t.tracer(True)

        # bindings
        self._bind_keys()

    def _mk_pen(self, x, y, color="black"):
        p = t.Turtle(visible=False)
        p.speed(0)
        p.penup()
        p.color(color)
        p.goto(x, y)
        return p

    def _build_grid(self):
        for x in GRID_X:
            for y in GRID_Y:
                m = t.Turtle()
                m.hideturtle()
                m.penup()
                m.shape(TURTLE_SHAPE)
                m.color(TURTLE_COLOR)
                m.shapesize(stretch_len=2, stretch_wid=2)
                m.goto(x * GRID_SIZE, y * GRID_SIZE)

                def on_hit(_x, _y, ref=m):
                    if self.running and not self.paused and ref.isvisible():
                        self.score += 1
                        self._update_hud()
                        ref.hideturtle()

                m.onclick(on_hit)
                self.moles.append(m)

    def _update_hud(self):
        self.hud_t.clear()
        self.hud_t.write(f"Score: {self.score}   High: {self.high_score}   Speed: {self.spawn_interval}ms",
                         align="center", font=FONT_HUD)

    def _update_time(self):
        self.time_t.clear()
        self.time_t.write(f"Time: {self.time_left}s", align="center", font=FONT_HUD)

    def _hide_all_moles(self):
        for m in self.moles:
            m.hideturtle()

    def _show_menu(self):
        self._cancel_jobs()
        self.running = False
        self.paused = False
        self._hide_all_moles()
        self.title_t.clear()
        self.menu_t.clear()
        self.tip_t.clear()
        self.time_t.clear()
        self.hud_t.clear()

        self.title_t.write("Turtle Whack!", align="center", font=FONT_BIG)
        self.menu_t.write(
            "Press 1: EASY   2: NORMAL   3: HARD   4: INSANE\n"
            "Press SPACE to Start\n"
            "Controls: P Pause/Resume   R Restart   + Faster   - Slower   Q Quit",
            align="center", font=FONT_MAIN
        )
        self.tip_t.write(f"Current Difficulty: {self._current_difficulty_name()} ({self.spawn_interval} ms)",
                         align="center", font=FONT_HUD)

    def _current_difficulty_name(self):
        for name, val in DIFFICULTIES.items():
            if val == self.spawn_interval:
                return name
        return "CUSTOM"

    def start(self):
        if self.running:
            return
        self.score = 0
        self.time_left = GAME_DURATION
        self.running = True
        self.paused = False
        self.title_t.clear()
        self.menu_t.clear()
        self.tip_t.clear()
        self._update_hud()
        self._update_time()
        self._hide_all_moles()
        self._schedule_tick()
        self._schedule_spawn()

    def restart(self):
        self._cancel_jobs()
        self.start()

    def pause_toggle(self):
        if not self.running:
            return
        self.paused = not self.paused
        if self.paused:
            self._cancel_jobs()
            self.tip_t.clear()
            self.tip_t.write("PAUSED (press P to resume)", align="center", font=FONT_MAIN)
        else:
            self.tip_t.clear()
            self._schedule_tick()
            self._schedule_spawn()

    def game_over(self):
        self.running = False
        self.paused = False
        self._cancel_jobs()
        self._hide_all_moles()

        if self.score > self.high_score:
            self.high_score = self.score

        self.time_t.clear()
        self.tip_t.clear()
        self.menu_t.clear()
        self.title_t.clear()

        self.title_t.write("⏰ Time's Up!", align="center", font=FONT_BIG)
        self.menu_t.write(
            f"Final Score: {self.score}\n"
            "Press R to Restart   or   SPACE for New Game\n"
            "Press M for Menu",
            align="center", font=FONT_MAIN
        )
        self._update_hud()

    def _schedule_tick(self):
        self.timer_job = self.sc.ontimer(self._tick, 1000)

    def _tick(self):
        if not self.running or self.paused:
            return
        self.time_left -= 1
        self._update_time()
        if self.time_left <= 0:
            self.game_over()
        else:
            self._schedule_tick()

    def _schedule_spawn(self):
        self.spawn_job = self.sc.ontimer(self._spawn_once, self.spawn_interval)

    def _spawn_once(self):
        if not self.running or self.paused:
            return
        self._hide_all_moles()
        self.active_mole = random.choice(self.moles)
        self.active_mole.showturtle()
        self._schedule_spawn()

    def _cancel_jobs(self):
        self.timer_job = None
        self.spawn_job = None

    # ---------- Controls ----------
    def _bind_keys(self):
        self.sc.listen()
        self.sc.onkey(self.start, "space")
        self.sc.onkey(self.restart, "r")
        self.sc.onkey(self.pause_toggle, "p")
        self.sc.onkey(self._show_menu, "m")
        self.sc.onkey(self._quit, "q")

        self.sc.onkey(lambda: self._set_difficulty("EASY"), "1")
        self.sc.onkey(lambda: self._set_difficulty("NORMAL"), "2")
        self.sc.onkey(lambda: self._set_difficulty("HARD"), "3")
        self.sc.onkey(lambda: self._set_difficulty("INSANE"), "4")

        self.sc.onkey(self._faster, "plus")
        self.sc.onkey(self._faster, "+")
        self.sc.onkey(self._slower, "minus")
        self.sc.onkey(self._slower, "-")

    def _set_difficulty(self, name):
        self.spawn_interval = DIFFICULTIES[name]
        self.tip_t.clear()
        self.tip_t.write(f"Difficulty: {name} ({self.spawn_interval} ms)", align="center", font=FONT_HUD)
        if self.running and not self.paused:
            self._cancel_jobs()
            self._schedule_tick()
            self._schedule_spawn()

    def _faster(self):
        self.spawn_interval = max(120, self.spawn_interval - 50)
        self._update_hud()
        if self.running and not self.paused:
            self._cancel_jobs()
            self._schedule_tick()
            self._schedule_spawn()

    def _slower(self):
        self.spawn_interval = min(1500, self.spawn_interval + 50)
        self._update_hud()
        if self.running and not self.paused:
            self._cancel_jobs()
            self._schedule_tick()
            self._schedule_spawn()

    def _quit(self):
        try:
            t.bye()
        except t.Terminator:
            pass



if __name__ == "__main__":
    game = WhackGame()

    def refresh():
        t.update()
        game.sc.ontimer(refresh, 16)  # ~60 FPS
    t.tracer(0, 0)
    refresh()

    t.mainloop()