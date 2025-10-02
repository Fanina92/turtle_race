from turtle import Turtle, Screen
import random

is_race_on = False
screen = Screen()
screen.setup(500,400)
user_bet = screen.textinput(title = "make your bet", prompt = "Which turtle win the race? Enter a color: ")
print(user_bet)

colors= ["red", "orange", "yellow", "green", "blue", "purple"]
all_turtles = []
y = -125
for i in range(0,6):
    new_turtle = Turtle(shape="turtle")
    new_turtle.color(colors[i])
    new_turtle.penup()
    new_turtle.goto(-220, y)
    y+= 50
    all_turtles.append(new_turtle)

if user_bet:
    is_race_on = True

while is_race_on:
    for turtle in all_turtles:
        if turtle.xcor() > 230:
            is_race_on = False
            winning_color = turtle.pencolor
            if winning_color == user_bet:
                print(f"You have won, the winning Turtle is {winning_color}")

            else:
                print(f"You have lost, the winning Turtle is {winning_color}")
        else:
            random_distance = random.randint(0,10)
            turtle.forward(random_distance)

screen.exitonclick()