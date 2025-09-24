import random
import turtle

x_min = -220
y_min = -220
x_max = 220
y_max = 220

FONT = ('Arial', 15, 'normal')

score_value = 0  # Başlangıç skoru 0 olarak tanımlandı
is_game_running = False
target = None

score = turtle.Turtle()
score.hideturtle()
score.penup()
score.goto(0, 270)
score.write(f"Score: {score_value}", align='center', font=FONT)

timer = turtle.Turtle()
timer.hideturtle()
timer.penup()
timer.goto(0, 250)
timer.write("Click Screen to Start", align='center', font=FONT)

screen = turtle.Screen()
screen.bgcolor("#A1BAD6")
screen.title("Catch the Turtle")


class Icon(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.color("cyan")
        self.shape("turtle")
        self.turtlesize(1.5)
        self.speed(0)
        self.penup()
        self.hideturtle()
        self.is_moving = False  # Hareket bayrağı

    def start_moving(self):
        self.is_moving = True
        self.move_and_toggle_visibility()

    def move_and_toggle_visibility(self):
        if self.is_moving:
            move_x = random.randint(x_min, x_max) // 20 * 20
            move_y = random.randint(y_min, y_max) // 20 * 20
            self.goto(move_x, move_y)

            if self.isvisible():
                self.hideturtle()
            else:
                self.showturtle()

            screen.ontimer(self.move_and_toggle_visibility, 800)

    def stop_moving(self):
        self.is_moving = False
        self.hideturtle()


def update_score():
    """Skor yazısını güncelle"""
    score.clear()
    score.write(f"Score: {score_value}", align="center", font=FONT)


def hit(x, y):
    """Kaplumbağaya tıklanınca çalışır"""
    global score_value
    if is_game_running and target.isvisible():
        score_value += 1
        update_score()


def countdown(time_left):
    global is_game_running
    timer.clear()

    if time_left > 0:
        timer.write(f"Time: {time_left}", align='center', font=FONT)
        screen.ontimer(lambda: countdown(time_left - 1), 1000)
    else:
        is_game_running = False
        timer.write("Game Over!", align='center', font=FONT)
        target.stop_moving()
        screen.onclick(start_game)


def start_game(x, y):
    global score_value, is_game_running, target

    # Oyun zaten çalışmıyorsa başlat
    if not is_game_running:
        is_game_running = True
        score_value = 0
        update_score()
        timer.clear()

        # Icon nesnesini oluştur
        if target is None:
            target = Icon()
            target.onclick(hit)

        target.start_moving()
        countdown(10)
        screen.onclick(None)


screen.onclick(start_game)

screen.mainloop()