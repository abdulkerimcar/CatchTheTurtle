import turtle
import random

screen = turtle.Screen()
screen.bgcolor("Light Blue")
screen.title("Turtle Game")
FONT = ("Arial", 16, "bold")
score = 0
game_over = False

#turtle list
turtle_list = []

#score turtle
score_turtle = turtle.Turtle()
grid_size = 10

#countdown turtle
count_turtle = turtle.Turtle()

def setup_score_turtle():
    score_turtle.hideturtle()
    score_turtle.color("dark blue")
    score_turtle.penup()

    top_height = screen.window_height()
    y = top_height / 2* 0.9

    score_turtle.goto(0, y)
    score_turtle.write(arg="Score: 0",move=False,align="center",font=FONT)

def make_turtle(x,y):
    t = turtle.Turtle()

    def handle_click(x,y):
        global score
        #print(x,y)
        score += 1
        score_turtle.clear()
        score_turtle.write(arg=f"Score: {score}", move=False, align="center", font=FONT)

    t.onclick(handle_click)
    t.penup()
    t.shape("turtle")
    t.color("green")
    t.shapesize(stretch_wid=2, stretch_len=2)
    t.goto(x * grid_size, y * grid_size)
    turtle_list.append(t)



x_coordinate = [-20,-10,0,10,20]
y_coordinate = [20,10,0,-10]
def setup_grid_turtle():
    for x in x_coordinate:
        for y in y_coordinate:
            make_turtle(x,y)

def hide_turtle():
    for t in turtle_list:
        t.hideturtle()

#Recursive Function
def show_turtle_random():
    if not game_over:
        hide_turtle()
        random.choice(turtle_list).showturtle()
        screen.ontimer(show_turtle_random, 1000)

def countdown(time):
    global game_over
    count_turtle.hideturtle()
    count_turtle.color("red")
    count_turtle.penup()

    top_height = screen.window_height()
    y = top_height / 2 * 0.8
    count_turtle.goto(0, y)

    count_turtle.clear()
    if time > 0:
        count_turtle.clear()
        count_turtle.write(arg=f"Time: {time}", move=False, align="center", font=FONT)
        screen.ontimer(lambda : countdown(time -1), 1000)
    else:
        game_over = True
        count_turtle.clear()
        hide_turtle()
        count_turtle.write(arg=f"Game Over!!!", move=False, align="center", font=FONT)


""""
make_turtle(-20,20)
make_turtle(-10,20)
make_turtle(0,20)
make_turtle(10,20)
make_turtle(20,20)

make_turtle(-20,10)
make_turtle(-10,10)
make_turtle(0,10)
make_turtle(10,10)
make_turtle(20,10)

make_turtle(-20,0)
make_turtle(-10,0)
make_turtle(0,0)
make_turtle(10,0)
make_turtle(20,0)

make_turtle(-20,-10)
make_turtle(-10,-10)
make_turtle(0,-10)
make_turtle(10,-10)
make_turtle(20,-10)

make_turtle(-20,-20)
make_turtle(-10,-20)
make_turtle(0,-20)
make_turtle(10,-20)
make_turtle(20,-20)
"""

turtle.tracer(False)

setup_score_turtle()
countdown(5)
setup_grid_turtle()
hide_turtle()
show_turtle_random()

turtle.tracer(True)

turtle.mainloop()