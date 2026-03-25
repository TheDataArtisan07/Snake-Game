from turtle import Turtle

move_distance = 20
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0


class Snake:
    def __init__(self):
        all_blocks = []
        self.x = 0
        self.y = 0
        for block in range(3):
            turtle = Turtle()
            turtle.penup()
            turtle.shape("square")
            turtle.color("white")
            turtle.width(5)
            turtle.setposition(self.x, self.y)
            self.x -= 20
            all_blocks.append(turtle)
        self.list = all_blocks
        self.length = len(all_blocks) - 1
        self.last = all_blocks[self.length]
        self.head = self.list[0]

    def create_snake(self):
        for block in range(3):
            self.add_segment()

    def add_segment(self):
        turtle = Turtle()
        turtle.penup()
        turtle.shape("square")
        turtle.color("white")
        turtle.width(5)
        self.extend()
        turtle.setposition(self.x, self.y)
        self.x -= 20
        self.list.append(turtle)

    def extend(self):
        length = len(self.list)
        self.x = self.list[length - 1].xcor()
        self.y = self.list[length - 1].ycor()

    def move(self):
        for index in range(len(self.list) - 1, 0, -1):
            x = self.list[index - 1].xcor()
            y = self.list[index - 1].ycor()
            self.list[index].goto(x, y)
        self.head.forward(move_distance)

    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)

    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)

    def reset(self):
        for seg in self.list:
            seg.goto(1000, 1000)
        self.list.clear()
        all_blocks = []
        self.x = 0
        self.y = 0
        for block in range(3):
            turtle = Turtle()
            turtle.penup()
            turtle.shape("square")
            turtle.color("white")
            turtle.width(5)
            turtle.setposition(self.x, self.y)
            self.x -= 20
            all_blocks.append(turtle)
        self.list = all_blocks
        self.length = len(all_blocks) - 1
        self.last = all_blocks[self.length]
        self.head = self.list[0]



