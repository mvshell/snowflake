import turtle
import random

fraction = 0.70
step = 50
turn = 60
cutoff = 0.3

sc = turtle.Screen()
sc.setup(width=1000, height=1000)
sc.bgcolor("black")


t = turtle.Turtle()
t.shape("turtle")
t.pencolor("white")
t.speed(5)
t.pendown()
t.pensize(5)


def stem():
    arr = [1]
    while True:
        if arr[-1] < 0.1:
            break
        arr.append(arr[-1]*fraction)
    return arr

def branch(arr, n):
    brr = [(arr[n]-0.1)*fraction]
    while True:
        if brr[-1] < 0.5:
            break
        brr.append((brr[-1]-0.1)*fraction)
    return brr

def mark_node():
    t.dot(8, "blue")

def draw(arr, side):
    for i in range(len(arr)):
        brr = branch(arr, i)
        count=0
        for j in range(len(brr)):
            chosen_one = random.choices(color, weights=(brr[j], 1-brr[j]), k=1)[0]
            if chosen_one == "black":
                return
            t.pencolor(chosen_one)

            while count == 0:
                if side == "right":
                    t.right(turn)
                else:
                    t.left(turn)
                count = 1
            t.forward(step*brr[j])
            mark_node()

            pos = t.position()
            drxn = t.heading()

            draw_both(brr)

            t.penup()
            t.goto(pos)
            t.setheading(drxn)
            t.pendown()

def draw_both(arr):
    pos = t.position()
    drxn = t.heading()
    start_state = random.getstate()

    draw(arr, "right")
    after_right_state = random.getstate()

    t.penup()
    t.goto(pos)
    t.setheading(drxn)
    t.pendown()

    random.setstate(start_state)
    draw(arr, "left")
    random.setstate(after_right_state)

    t.penup()
    t.goto(pos)
    t.setheading(drxn)
    t.pendown()

mark_node()
arr = stem()
color = ["white", "black"]

def draw_tree():
    t.forward(step)
    mark_node()

    for i in range(len(arr)):
        chosen_one = random.choices(color, weights=(arr[i], 1-arr[i]), k=1)[0]
        if chosen_one == "black":
            continue
        t.pencolor(chosen_one)

        t.forward(step)
        mark_node()
        pos = t.position()
        drxn = t.heading()

        draw_both(arr)

        t.penup()
        t.goto(pos)
        t.setheading(drxn)
        t.pendown()

origin = t.position()
start_heading = t.heading()
tree_random_state = random.getstate()
sc.tracer(0, 0)

for copy_index in range(6):
    t.penup()
    t.goto(origin)
    t.setheading(start_heading + copy_index * 60)
    t.pendown()
    random.setstate(tree_random_state)
    draw_tree()

sc.update()

turtle.done()
