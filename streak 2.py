import turtle 

# setup
turtle.bgcolor('black')
turtle.color('red')
turtle.pensize('3')

# Draw the heart shape 
turtle.begin_fill () # start filling the shape
turtle.left(50)
turtle.forward(133)
turtle.circle(50, 200)
turtle.right(140)
turtle.circle(50, 200)
turtle.forward(133)
turtle.end_fill () # end filling the shape 

# move turtle to position for text and write 
turtle.penup # Lift the pen so it doesn't draw while moving
turtle.goto(0,-100) # move to a position below the heart 
turtle.color('green') # change text color to green for contrast 
turtle.write("My streak partner",align="center", font=("Times New Roman", 20, "normal"))
turtle.hideturtle() # hide the turtle icon 
turtle.done( ) #keep the window open until it until it close manually 