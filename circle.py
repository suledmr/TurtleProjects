import turtle

background = turtle.Screen()
background.bgcolor("black")
background.title("Drawing Board")

instance = turtle.Turtle()

colors = ["red", "green", "blue", "yellow", "magenta", "cyan"]

for i in range(20):
    instance.color(colors[i%6])
    instance.circle(10*i)
    instance.circle(-10*i)
    instance.right(i)

turtle.mainloop()
