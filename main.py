import turtle
import time
import random

class Snake:
    def __init__(self):
        self.segments = []
        self.head = turtle.Turtle()
        self.head.speed(0)
        self.head.shape("square")
        self.head.color("black")
        self.head.penup()
        self.head.goto(0, 0)
        self.head.direction = "stop"

    def move(self):
        if self.head.direction == "up":
            y = self.head.ycor()
            self.head.sety(y + 20)
        if self.head.direction == "down":
            y = self.head.ycor()
            self.head.sety(y - 20)
        if self.head.direction == "left":
            x = self.head.xcor()
            self.head.setx(x - 20)
        if self.head.direction == "right":
            x = self.head.xcor()
            self.head.setx(x + 20)

    def go_up(self):
        if self.head.direction != "down":
            self.head.direction = "up"

    def go_down(self):
        if self.head.direction != "up":
            self.head.direction = "down"

    def go_left(self):
        if self.head.direction != "right":
            self.head.direction = "left"

    def go_right(self):
        if self.head.direction != "left":
            self.head.direction = "right"

    def add_segment(self):
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("grey")
        new_segment.penup()
        self.segments.append(new_segment)

    def reset(self):
        time.sleep(1)
        self.head.goto(0, 0)
        self.head.direction = "stop"
        for segment in self.segments:
            segment.goto(1000, 1000)
        self.segments.clear()

    def update_segments(self):
        # Move segments in reverse order
        for index in range(len(self.segments) - 1, 0, -1):
            x = self.segments[index - 1].xcor()
            y = self.segments[index - 1].ycor()
            self.segments[index].goto(x, y)
        
        # Move segment 0 to where the head is
        if len(self.segments) > 0:
            x = self.head.xcor()
            y = self.head.ycor()
            self.segments[0].goto(x, y)

class Food:
    def __init__(self):
        self.instance = turtle.Turtle()
        self.instance.speed(0)
        self.instance.shape("circle")
        self.instance.color("red")
        self.instance.penup()
        self.refresh()

    def refresh(self):
        x = random.randint(-290, 290)
        y = random.randint(-290, 290)
        self.instance.goto(x, y)

class Scoreboard:
    def __init__(self):
        self.score = 0
        self.high_score = 0
        self.pen = turtle.Turtle()
        self.pen.speed(0)
        self.pen.shape("square")
        self.pen.color("white")
        self.pen.penup()
        self.pen.hideturtle()
        self.pen.goto(0, 260)
        self.update_display()

    def update_display(self):
        self.pen.clear()
        self.pen.write(f"Score: {self.score} High Score: {self.high_score}", 
                       align="center", font=("Courier", 24, "normal"))

    def increase_score(self):
        self.score += 10
        if self.score > self.high_score:
            self.high_score = self.score
        self.update_display()

    def reset_score(self):
        self.score = 0
        self.update_display()

class Game:
    def __init__(self):
        self.wn = turtle.Screen()
        self.wn.title("Snake Game OOP by @Tushi")
        self.wn.bgcolor("green")
        self.wn.setup(width=600, height=600)
        self.wn.tracer(0)

        self.snake = Snake()
        self.food = Food()
        self.scoreboard = Scoreboard()
        self.delay = 0.1

        self.setup_controls()

    def setup_controls(self):
        self.wn.listen()
        self.wn.onkeypress(self.snake.go_up, "w")
        self.wn.onkeypress(self.snake.go_down, "s")
        self.wn.onkeypress(self.snake.go_left, "a")
        self.wn.onkeypress(self.snake.go_right, "d")

    def run(self):
        while True:
            self.wn.update()
            self.check_collisions()
            self.snake.update_segments()
            self.snake.move()
            self.check_self_collision()
            time.sleep(self.delay)

    def check_collisions(self):
        # Border collision
        if (self.snake.head.xcor() > 290 or self.snake.head.xcor() < -290 or 
            self.snake.head.ycor() > 290 or self.snake.head.ycor() < -290):
            self.snake.reset()
            self.scoreboard.reset_score()
            self.delay = 0.1

        # Food collision
        if self.snake.head.distance(self.food.instance) < 20:
            self.food.refresh()
            self.snake.add_segment()
            self.scoreboard.increase_score()
            self.delay -= 0.001

    def check_self_collision(self):
        for segment in self.snake.segments:
            if segment.distance(self.snake.head) < 20:
                self.snake.reset()
                self.scoreboard.reset_score()
                self.delay = 0.1

if __name__ == "__main__":
    game = Game()
    game.run()




   
        
