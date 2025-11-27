import turtle

ekran=turtle.Screen()
ekran.title("TÜRK BAYRAĞI")
turtle.bgcolor("red")


kalem=turtle.Turtle()
kalem.pensize(5)
kalem.color("white")

kalem.left(10)
kalem.begin_fill()
for i in range(5):
    kalem.forward(100)
    kalem.right(144)
kalem.end_fill()


kalem.color("white")
kalem.up()
kalem.goto(55,-22)
kalem.down()
kalem.begin_fill()
kalem.circle(15)
kalem.end_fill()

kalem.up()
kalem.goto(-180,-170)
kalem.down()
kalem.begin_fill()
kalem.circle(150)
kalem.end_fill()


kalem.color("red")
kalem.up()
kalem.goto(-155,-145)
kalem.down()
kalem.begin_fill()
kalem.circle(125)
kalem.end_fill()

turtle.done()