import turtle
turtle_screen=turtle.Screen()
turtle_screen.bgcolor("lightgreen")
turtle_screen.title("Python Turtle")
turtle_instance=turtle.Turtle()
turtle_instance.color("blue")

def shrinking_square(size):
    for i in range(4):
        turtle_instance.forward(size)
        turtle_instance.right(90)
        size= size-5

shrinking_square(150)
shrinking_square(130)
shrinking_square(110)
shrinking_square(90)
shrinking_square(80)
shrinking_square(60)
shrinking_square(40)
shrinking_square(20)
shrinking_square(10)
turtle.done()