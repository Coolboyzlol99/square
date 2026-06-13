#Starting print
print("In this program I have made a square using turtle library")

#Importing turtle library
import turtle

#Making the square
square = turtle.Turtle()

for i in range(4):
    square.forward(100)
    square.right(90)

turtle.done()