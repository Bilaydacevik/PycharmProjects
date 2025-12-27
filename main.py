import turtle

drawing_board=turtle.Screen()  ##çizme tahtası oluştur
drawing_board.bgcolor("orange")
drawing_board.title("Python Turtle")
'''
#square
turtle_instance=turtle.Turtle()  #turtle değişkeni deme asla. kütüphane adı ile karışır.
for i in range(4):
    turtle_instance.forward(50)
    turtle_instance.left(90)
turtle.done()
'''


#star
'''turtle_instance2=turtle.Turtle()
for i in range(5):
    turtle_instance2.forward(50)
    turtle_instance2.right(144)
turtle.done()
'''

#polygon
'''
turtle_instance3=turtle.Turtle()
num_sides=6
angle = 360.0/ num_sides
side_length=100
for i in range(6):
    turtle_instance3.forward(side_length)
    turtle_instance3.right(angle)
turtle.done()
'''


