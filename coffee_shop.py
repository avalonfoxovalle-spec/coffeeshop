import turtle

t = turtle.Turtle()
d = turtle.Turtle()
c = turtle.Turtle()
ch = turtle.Turtle()
m = turtle.Turtle()
a = turtle.Turtle()



def draw_t(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor("#E2F1FC")
    t.begin_fill()
    t.forward(50)
    t.right(90)
    t.forward(50)
    t.right(90)
    t.forward(50)
    t.right(90)
    t.forward(50)
    t.right(90)
    t.end_fill()

def draw_d(x, y):
    d.penup()
    d.goto(x, y)
    d.pendown()
    d.fillcolor("#967B71")
    d.begin_fill()
    d.forward(50)
    d.right(90)
    d.forward(50)
    d.right(90)
    d.forward(50)
    d.right(90)
    d.forward(50)
    d.right(90)
    d.end_fill()
def draw_c(x, y):
    c.penup()
    c.goto(x, y)
    c.pendown()
    c.fillcolor("#5C473E")
    c.begin_fill()
    c.forward(50)
    c.right(90)
    c.forward(50)
    c.right(90)
    c.forward(50)
    c.right(90)
    c.forward(50)
    c.right(90)
    c.end_fill()
def draw_ch(x, y):
    ch.penup()
    ch.goto(x, y)
    ch.pendown()
    ch.fillcolor("#F9DEB0")
    ch.begin_fill()
    ch.forward(50)
    ch.right(90)
    ch.forward(50)
    ch.right(90)
    ch.forward(50)
    ch.right(90)
    ch.forward(50)
    ch.right(90)
    ch.end_fill()
def draw_m(x, y):
    m.penup()
    m.goto(x, y)
    m.pendown()
    m.fillcolor("#8AC24A")
    m.begin_fill()
    m.forward(50)
    m.right(90)
    m.forward(50)
    m.right(90)
    m.forward(50)
    m.right(90)
    m.forward(50)
    m.right(90)
    m.end_fill()
def draw_a(x, y):
    a.penup()
    a.goto(x, y)
    a.pendown()
    a.fillcolor("#2F211E")
    a.begin_fill()
    a.forward(50)
    a.right(90)
    a.forward(50)
    a.right(90)
    a.forward(50)
    a.right(90)
    a.forward(50)
    a.right(90)
    a.end_fill()


cyd = input ("coose your drink ")
if cyd == "iced latte":
    draw_t(50, 50) 
if cyd == "iced latte":    
    draw_d(50, 100)
if cyd == "latte":
    draw_d(50,50)
if cyd == "cappuccino":
    draw_c(50,50)
if cyd == "iced cappuccino":
    draw_c(50,50) 
if cyd == "iced cappuccino": 
    draw_t(50,100)
if cyd == "chai": 
    draw_ch(50,100)
if cyd == "iced chai":
    draw_ch(50,100)
if cyd == "iced chai":
    draw_t(50,50)
if cyd == "3.141592654":
    print("this is a coffee shop not a pi shop")
if cyd == ("matcha"):
    draw_m(50,50)
if cyd == ("iced matcha"):
    draw_m(50,100)  
if cyd == ("iced matcha"):
    draw_t(50,50)
if cyd == ("amaricano"):
    draw_a(50,50)
if cyd == ("iced amaricano"):
    draw_a(50,100)
if cyd == ("iced amaricano"):
    draw_t(50,50)


else:
    print("if nothing shows up hit the green button and try somthing else or same thing spelled diferently")

turtle.done()






