import turtle as trtl
import random as rand

# Setup Turtles
painter = trtl.Turtle()
painter.left(90)
painter.pensize(5)

# Defaults
num_walls = 25
wall_length = 15
increment = 15

# Functions
def draw_door():
    painter.penup()
    painter.forward(increment * 2)
    painter.pendown()


for steps in range(num_walls):
    # increment wall_length
    wall_length += increment

    if steps > 4:
        # Randomize start of the door
        door_start = rand.randint(0,wall_length - (increment * 2))
        painter.forward(door_start)
        draw_door()

        # Go 40 Past the Door
        painter.forward(40)

        # Barrier Walls
        painter.left(90)
        painter.forward(increment*2)
        painter.backward(increment*2)
        painter.right(90)

        painter.forward(wall_length - door_start - (increment * 2) - 40)
    else:
        painter.forward(wall_length)

    painter.left(90)

painter.hideturtle()

wn = trtl.Screen()
wn.mainloop()



