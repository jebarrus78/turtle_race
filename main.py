from turtle import Turtle, Screen
import random

screen = Screen()
screen.tracer(0)


# --- Screen size input ---
width_input = 1200
height_input = 1200
screen_width = int(width_input)
screen_height = int(height_input)

screen.setup(width=screen_width, height=screen_height)

# --- Number of turtles ---
num_turtles = screen.numinput("Turtles", "How many turtles?", minval=1, maxval=50)
num_turtles = int(num_turtles)

# Starting X (left side, padding)
start_x = -(screen_width // 2) + 40

# --- Colors (auto-extend if needed) ---
base_colors = [
    "red", "blue", "green", "purple", "orange", "yellow",
    "pink", "brown", "black", "cyan", "magenta", "lime"
]

colors = []
while len(colors) < num_turtles:
    colors.extend(base_colors)
colors = colors[:num_turtles]

# --- Dynamic Y positions ---
spacing = screen_height / (num_turtles + 1)
y_positions = [(screen_height / 2) - spacing * (i + 1) for i in range(num_turtles)]

# --- Create turtles ---
all_turtles = []

for y, color in zip(y_positions, colors):
    # Turtle
    racer = Turtle(shape="turtle")
    racer.color(color)
    racer.penup()
    racer.goto(x=start_x, y=y)
    all_turtles.append(racer)

    # Color label next to turtle
    label = Turtle()
    label.hideturtle()
    label.penup()
    label.goto(start_x - 120, y - 8)  # adjust label position
    label.write(color, align="left", font=("Arial", 12, "normal"))

screen.update()
screen.tracer(1)
# --- User bet (show color list clearly) ---
color_list_str = "\n".join(colors)
bet_prompt = f"Which turtle will win?\n\nAvailable colors:\n{color_list_str}"

user_bet = screen.textinput(title="Make your bet", prompt=bet_prompt)
print(user_bet)

# Race control
is_race_on = False
if user_bet:
    is_race_on = True

finish_line_x = (screen_width // 2) - 40

# --- Race loop ---
while is_race_on:
    for turtle in all_turtles:
        turtle.forward(random.randint(0, 20))

        if turtle.xcor() > finish_line_x:
            is_race_on = False
            winning_color = turtle.pencolor()

            if winning_color == user_bet:
                print(f"You've WON! The {winning_color} turtle won the race!")
            else:
                print(f"You lost! The {winning_color} turtle won the race!")
            break

screen.exitonclick()
