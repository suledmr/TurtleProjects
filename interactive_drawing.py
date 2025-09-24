import turtle

screen = turtle.Screen()
screen.bgcolor("#FFCCCC")
screen.title("Drawing Board")
instance = turtle.Turtle()

writer = turtle.Turtle()
writer.hideturtle()
writer.penup()
writer.goto(0, 250)
writer.write("Drawing Board", align="center", font=("Arial", 24, "bold"))
writer.goto(0, 220)
writer.write("Home: h   Clear: c   Pen Up: u   Pen Down: d",
             align="center", font=("Arial", 16, "bold"))


def draw_forward():
    instance.forward(10)
def draw_backward():
    instance.backward(10)
def draw_left():
    instance.left(10)
def draw_right():
    instance.right(10)
def clear_screen():
    instance.clear()
def return_home():
    instance.penup()
    instance.home()
    instance.pendown()
def pen_up():
    instance.penup()
def pen_down():
    instance.pendown()

screen.listen()
screen.onkey(draw_forward, "Up")
screen.onkey(draw_backward, "Down")
screen.onkey(draw_left, "Left")
screen.onkey(draw_right, "Right")
screen.onkey(clear_screen, "c")
screen.onkey(return_home, "h")
screen.onkey(pen_up, "u")
screen.onkey(pen_down, "d")
turtle.mainloop()

