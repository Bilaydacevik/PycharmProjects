import turtle
turtle_screen=turtle.Screen()
turtle_screen.bgcolor("light pink")
turtle_screen.title("Python Turtle")
turtle_instance=turtle.Turtle()

def turtle_forward():
    turtle_instance.forward(100)
def rotate_angle_right():
    turtle_instance.right(10)
def rotate_angle_left():
    turtle_instance.left(10)
def clear_screen():
    turtle_screen.clear()
def turtle_return_home():
    turtle_screen.penup()
    turtle_instance.home()
    turtle_screen.pendown()

def turtle_pen_up():
    turtle_instance.penup()

def turtle_pen_down():
    turtle_instance.pendown()

turtle_screen.listen()
turtle_screen.onkey(fun= turtle_forward,key="space" )
turtle_screen.onkey(fun= rotate_angle_right,key="Down" )
turtle_screen.onkey(fun= rotate_angle_left,key="Up" )
turtle_screen.onkey(fun= clear_screen,key="c" )
turtle_screen.onkey(fun= turtle_return_home,key="h" )
turtle_screen.onkey(fun= turtle_pen_up,key="u" )
turtle_screen.onkey(fun= turtle_pen_down,key="w" )
turtle.mainloop()
