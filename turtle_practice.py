import turtle

drawing_board = turtle.Screen()
drawing_board.bgcolor("purple")
drawing_board.title("Drawing Board")
#square
turtle_instance = turtle.Turtle()
turtle_instance.color("white")
turtle_instance.forward(100)
turtle_instance.left(90)
turtle_instance.forward(100)
turtle_instance.left(90)
turtle_instance.forward(100)
turtle_instance.left(90)
turtle_instance.forward(100)

#star
turtle_instance_2 = turtle.Turtle()
turtle_instance_2.color("red")

for i in range(5):
    turtle_instance_2.forward(100)
    turtle_instance_2.right(36)
    turtle_instance_2.forward(100)
    turtle_instance_2.left(108)

#polygon
turtle_instance_3 = turtle.Turtle()
turtle_instance_3.color("blue")
num_sides = 6
angle = 360 / num_sides

for i in range(num_sides):
    turtle_instance_3.forward(100)
    turtle_instance_3.right(angle)

turtle.done()