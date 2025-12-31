import turtle as t
import time as u
p=t.Turtle()
s=t.Screen()
p.color('white')
p.speed(100)
t.bgcolor('black')
t.title('tictactoe game')
p.penup()
p.left(180)
p.forward(450)
p.backward(900)
p.right(90)
p.pendown()
p.forward(150)
p.left(90)
p.forward(900)
p.right(90)
p.forward(300)
p.right(90)
p.forward(900)
p.right(90)
p.forward(900)
p.right(90)
p.forward(900)
p.right(90)
p.forward(300)
p.right(90)
p.forward(900)
p.backward(900)
p.left(90)
p.forward(600)
p.right(90)
p.forward(300)
p.right(90)
p.forward(900) 
p.left(90)
p.forward(300)
p.left(90)
p.forward(900)
p.penup()
p.forward(500)
p.write('Start!')
p.backward(50)
p.left(90)
p.forward(600)
p.write(' double tapping any where  ')
p.right(90)
p.backward(50)
p.write("on screen frequently will " )
p.backward(50)
p.write("result in game termination" )
a=[1]
click=0
tm1=0
tm2=0
shrap=False
def get_loc(x,y):
    p.goto(x,y)
    p.pendown()
    global a,click,tm1,tm2,shrap
    tm2=u.perf_counter()
    if len(a)==2:
        a.pop(-1)
    else:    
        a=[1]
    if click<9 and ((tm2-tm1)>=1 or tm1==0) and shrap==False:   
        if a[0]%2!=0:
           p.circle(60)
           a.insert(0,0)
        else:
            p.left(45)
            p.forward(120)
            p.backward(240) 
            p.forward(120)
            p.right(90)
            p.forward(120)
            p.backward(240) 
            p.forward(120)
        p.penup()    
        click+=1
        tm1=u.perf_counter()
    else:
        p.pendown()   
        p.color("green")
        shrap=True     
s.onscreenclick(get_loc)
t.done()
    