import turtle

drawing_screen = turtle.Screen()
drawing_screen.bgcolor("blue")
drawing_screen.title("Drawing Game")

turtle_instance = turtle.Turtle()

def forward():
    turtle_instance.forward(100)

def rotateAngleRight():
    turtle_instance.right(90)

def rotateAngleLeft():
    turtle_instance.left(90)

def clear():
    turtle_instance.clear()

def returnhome():
    turtle_instance.penup()
    turtle_instance.home()
    turtle_instance.pendown()

def penup():
    turtle_instance.penup()
def pendown():
    turtle_instance.pendown()




drawing_screen.listen()
drawing_screen.onkey(forward, "space")
drawing_screen.onkey(rotateAngleRight, "Down")
drawing_screen.onkey(rotateAngleLeft, "Up")
drawing_screen.onkey(clear, "c")
drawing_screen.onkey(returnhome, "h")
drawing_screen.onkey(penup, "q")
drawing_screen.onkey(pendown, "w")
drawing_screen.mainloop()
