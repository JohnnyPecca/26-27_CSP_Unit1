#   a123_apple_1.py
import turtle as trtl
import random as rand
#-----setup-----
apple_image = "apple.gif" # Store the file name of your shape

wn = trtl.Screen()
wn.setup(width=1.0, height=1.0)
wn.addshape(apple_image) # Make the screen aware of the new file
wn.bgpic("background.gif")

ground_height = -200
apple = trtl.Turtle()
apple.penup()

drawer = trtl.Turtle()
drawer.penup()
drawer.hideturtle()
drawer.goto(0, 100)

letter_list = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M",
               "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]

current_letter = "A"

#-----functions-----
#TODO Create a function that takes a turtle as its parameter and gives that turtle (apple)
# a new location on the tree, only if the list of letters is not empty. Associate the
# turtle with a new letter selected at random from the list of letters
def reset_apple(active_apple):
    # Global Values
    global current_letter
    global letter_list
    # Check if there is letters in the list
    if (len(letter_list) != 0):
        # Move to a new random location
        active_apple.goto(rand.randint(-265, 300), rand.randint(50,170))
        # Change the letter
        current_letter = letter_list.pop()
        # Draw the new apple and letter
        draw_apple(active_apple, current_letter)




# given a turtle, set that turtle to be shaped by the image file
def draw_apple(active_apple, current_level):
  active_apple.shape(apple_image)
  active_apple.showturtle()
  draw_letter(current_level)
  wn.update()

def drop_apple():
    # Watching the apple drop physically, dropping it to the ground
    # Clearing letter, hiding turtle, not showing the apple reset and resetting the apple
    wn.tracer(True)
    apple.goto(apple.xcor(), ground_height)
    drawer.clear()
    apple.hideturtle()
    wn.tracer(False)
    reset_apple(apple)

def draw_letter(current_letter):
    drawer.color("white")
    drawer.write(current_letter, font=("Arial", 74, "bold"))


#-----function calls-----
draw_apple(apple, current_letter)

# Method for keybinding a
wn.onkeypress(drop_apple, "a")

# Watches for event to respond to
wn.listen()


wn.mainloop()