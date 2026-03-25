from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        with open("data.txt") as file:
            contents = int(file.read())
        self.high_score = contents
        self.color("white")
        self.penup()
        self.goto(-10, 280)
        self.pendown()
        self.hideturtle()
        self.update_scoreboard()

    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score
            with open("data.txt","w") as file:
                file.write(f"{self.high_score}")
        self.score = 0
        self.update_scoreboard()
    def calculate(self):
        self.score += 1
        self.update_scoreboard()

    def game_over(self):
        self.goto(0, 0)
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(f"Score : {self.score}  Highest Score: {self.high_score}", False, "center", ("Arial", 14, "normal"))
