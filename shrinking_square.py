import turtle

background = turtle.Screen()
background.bgcolor("#009999")

instance = turtle.Turtle()
instance.color("white")

def draw_square(size):
    for i in range(4):
        instance.forward(size)
        instance.left(90)
        size = size -5

draw_square(200)
draw_square(180)
draw_square(160)
draw_square(140)
draw_square(120)
draw_square(100)
draw_square(80)
draw_square(60)
draw_square(40)
draw_square(20)

turtle.done()