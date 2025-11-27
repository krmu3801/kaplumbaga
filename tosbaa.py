import turtle

ekran=turtle.Screen()
turtle.bgcolor("red")#arka plan rengini ayarladık



kalem=turtle.Turtle()
kalem.pensize(10)
kalem.color("black")
for k in range(30):
    for i in range(10):
        kalem.speed(12)  # maximum 12 oluyomus galiba hızı emin degilim
        kalem.forward(100)
        kalem.right(36) #dış açısı 90 olan bir dönüş yapıyor
    kalem.right(12)


turtle.done()


