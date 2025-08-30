import turtle

print("\nShapes: \n1. Polygon \n2. Star \n3. The Spiral \n4. Square")
choose = int(input("Please choose a shape: "))

if(choose == 1):
    polygon = turtle.Turtle()
    turtle.Screen().bgcolor("black")
    turtle.Screen().setup(300,400)
    polygon.pencolor("white")
    polygon.hideturtle()

    sides = 6
    length = 70
    angle = 360 / sides

    for i in range(sides):
        polygon.forward(length)
        polygon.right(angle)

    turtle.done()

if(choose == 2):
    star = turtle.Turtle()
    turtle.Screen().bgcolor("black")
    star.pencolor("white")
    star.hideturtle()

    star.forward(100)

    star.left(120)
    star.forward(100)
    
    star.left(120)
    star.forward(100)

    star.penup()
    
    star.right(150)
    star.forward(50)

    star.pendown()
    star.right(90)
    star.forward(100)

    star.right(120)
    star.forward(100)

    star.right(120)
    star.forward(100)

    turtle.done()

if(choose == 3):
    THE_SPIRAL = turtle.Turtle()
    THE_SPIRAL2 = turtle.Screen()
    THE_SPIRAL2.setup(1920,200)
    THE_SPIRAL2.bgcolor("black")
    THE_SPIRAL.pencolor("white")
    THE_SPIRAL.hideturtle()
    THE_SPIRAL2.title("THE SPIRAL")
    itloops = 0
    bigger = 0
    while itloops == 0:
        for loops in range(5):
            THE_SPIRAL.fd(bigger + 1)
            THE_SPIRAL.left(90)
            bigger -= 1
        bigger += 1

if(choose == 4):
    square = turtle.Turtle()
    turtle.Screen().bgcolor("black")
    turtle.Screen().setup(300,400)
    square.pencolor("white")
    square.hideturtle()

    sides = 4
    length = 70
    angle = 360 / sides

    for i in range(sides):
        square.forward(length)
        square.right(angle)

    turtle.done()

else:
    print("What?")