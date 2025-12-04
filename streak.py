import turtle

# Setup
turtle.bgcolor('black')
turtle.color('red')
turtle.pensize(3)

# Draw the heart shape
turtle.begin_fill() # Start filling the shape
turtle.left(50)
turtle.forward(133)
turtle.circle(50, 200)
turtle.right(140)
turtle.circle(50, 200)
turtle.forward(133)
turtle.end_fill() # End filling the shape

# Move turtle to position for text and write
turtle.penup() # Lift the pen so it doesn't draw while moving
turtle.goto(0, -100) # Move to a position below the heart
turtle.color('white') # Change text color to white for contrast
turtle.write("My streak partner", align="center", font=("Arial", 20, "normal"))
turtle.hideturtle() # Hide the turtle icon
turtle.done() # Keep the window open until closed manually
