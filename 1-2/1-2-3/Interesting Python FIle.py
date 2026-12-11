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
        current_letter = rand.choice(letter_list)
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

def type_a():
    if current_letter == "A":
        drop_apple()

def type_b():
    if current_letter == "B":
        drop_apple()

def type_c():
    if current_letter == "C":
        drop_apple()

def type_d():
    if current_letter == "D":
        drop_apple()

def type_e():
    if current_letter == "E":
        drop_apple()

def type_f():
    if current_letter == "F":
        drop_apple()

def type_g():
    if current_letter == "G":
        drop_apple()

def type_h():
    if current_letter == "H":
        drop_apple()

def type_i():
    if current_letter == "I":
        drop_apple()

def type_j():
    if current_letter == "J":
        drop_apple()

def type_k():
    if current_letter == "K":
        drop_apple()

def type_l():
    if current_letter == "L":
        drop_apple()

def type_m():
    if current_letter == "M":
        drop_apple()

def type_n():
    if current_letter == "N":
        drop_apple()

def type_o():
    if current_letter == "O":
        drop_apple()

def type_p():
    if current_letter == "P":
        drop_apple()

def type_q():
    if current_letter == "Q":
        drop_apple()

def type_r():
    if current_letter == "R":
        drop_apple()

def type_s():
    if current_letter == "S":
        drop_apple()

def type_t():
    if current_letter == "T":
        drop_apple()

def type_u():
    if current_letter == "U":
        drop_apple()

def type_v():
    if current_letter == "V":
        drop_apple()

def type_w():
    if current_letter == "W":
        drop_apple()

def type_x():
    if current_letter == "X":
        drop_apple()

def type_y():
    if current_letter == "Y":
        drop_apple()

def type_z():
    if current_letter == "Z":
        drop_apple()
#-----function calls-----
draw_apple(apple, current_letter)

# Method for keybinding a
wn.onkeypress(type_a, "A")
wn.onkeypress(type_b, "B")
wn.onkeypress(type_c, "C")
wn.onkeypress(type_d, "D")
wn.onkeypress(type_e, "E")
wn.onkeypress(type_f, "F")
wn.onkeypress(type_g, "G")
wn.onkeypress(type_h, "H")
wn.onkeypress(type_i, "I")
wn.onkeypress(type_j, "J")
wn.onkeypress(type_k, "K")
wn.onkeypress(type_l, "L")
wn.onkeypress(type_m, "M")
wn.onkeypress(type_n, "N")
wn.onkeypress(type_o, "O")
wn.onkeypress(type_p, "P")
wn.onkeypress(type_q, "Q")
wn.onkeypress(type_r, "R")
wn.onkeypress(type_s, "S")
wn.onkeypress(type_t, "T")
wn.onkeypress(type_u, "U")
wn.onkeypress(type_v, "V")
wn.onkeypress(type_w, "W")
wn.onkeypress(type_x, "X")
wn.onkeypress(type_y, "Y")
wn.onkeypress(type_z, "Z")
#Watches for event to respond to
wn.listen()


wn.mainloop()