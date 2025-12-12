from turtle import Turtle, Screen
from random import randint
from time import sleep
from math import cos, sin, radians

GAME_WIDTH=800
GAME_HEIGHT=600
R_PADDLE_XCOR=380
L_PADDLE_XCOR=-380

screen = Screen()
screen.bgcolor("black")
screen.setup(width=GAME_WIDTH+40, height=GAME_HEIGHT+40)
screen.tracer(0)

### Draw Boundary ###
t = Turtle()
t.pencolor("red")
t.speed(0)
t.teleport(GAME_WIDTH//2, GAME_HEIGHT//2)
t.right(90)
t.forward(GAME_HEIGHT)
t.right(90)
t.forward(GAME_WIDTH)
t.right(90)
t.forward(GAME_HEIGHT)
t.right(90)
t.forward(GAME_WIDTH)
t.hideturtle()

### Draw middle divider ###
t.color("white")
t.teleport(0, -GAME_HEIGHT//2)
t.setheading(90)
for _ in range(0, GAME_HEIGHT):
    t.pendown()
    if _%5 == 0:
        t.penup()
    t.forward(1)
t.hideturtle()
del t
#####################

class Paddle():# {{{
    def __init__(self):
        self.paddle = Turtle("square")
        self.paddle.color("white")
        self.paddle.penup()
        self.paddle.shapesize(stretch_wid=5, stretch_len=1)

    def set_position(self, x, y):
        self.paddle.teleport(x,y)

    def move_up(self):
        y = self.paddle.ycor()+10
        if y <= (GAME_HEIGHT//2)-50:
            self.paddle.teleport(self.paddle.xcor(), y)

    def move_down(self):
        y = self.paddle.ycor()-10
        if y >= (-GAME_HEIGHT//2)+50:
            self.paddle.teleport(self.paddle.xcor(), y)

    def xcor(self):
        return self.paddle.xcor()

    def ycor(self):
        return self.paddle.ycor()# }}}

class Ball():# {{{
    def __init__(self):
        self.ball = Turtle("circle")
        self.ball.color("white")
        self.ball.penup()
        self.ball.setheading(randint(0,359))
        self.x_move = 10
        self.y_move = 10
        self.last_hit = "n" # n(none), w(wall), l(left-paddle), r(right-paddle)

    def move(self, l_paddle, r_paddle):
        if self.hit_horizontal_wall():
            self.bounce_off_horizontal_surface()
            self.last_hit = "w"
        # elif self.hit_left_vertical_wall() or self.hit_right_vertical_wall():
        #     self.bounce_off_vertical_surface()
        #     self.last_hit = "w"
        elif self.last_hit != "l" and self.hit_left_paddle(l_paddle):
            self.bounce_off_vertical_surface()
            self.last_hit = "l"
        elif self.last_hit != "r" and self.hit_right_paddle(r_paddle):
            self.bounce_off_vertical_surface()
            self.last_hit = "r"

        self.ball.teleport(self.ball.xcor()+self.x_move*cos(radians(self.ball.heading())), self.ball.ycor()+self.y_move*sin(radians(self.ball.heading())))

    def hit_horizontal_wall(self):
        wall_y = GAME_HEIGHT//2
        if self.ycor() >= wall_y-10 or self.ycor() <= -wall_y+10:
            return True
        return False

    def hit_left_vertical_wall(self):
        wall_x = GAME_WIDTH//2
        return self.xcor() <= -wall_x+20

    def hit_right_vertical_wall(self):
        wall_x = GAME_WIDTH//2
        return self.xcor() >= wall_x-20

    def hit_left_paddle(self, l_paddle):
        return self.xcor() <= L_PADDLE_XCOR+20 and l_paddle.ycor()-50-20 <= self.ycor() <= l_paddle.ycor()+50+20

    def hit_right_paddle(self, r_paddle):
        return self.xcor() >= R_PADDLE_XCOR-20 and r_paddle.ycor()-50-20 <= self.ycor() <= r_paddle.ycor()+50+20

    def bounce_off_vertical_surface(self):
        self.x_move *= -1

    def bounce_off_horizontal_surface(self):
        self.y_move *= -1

    def xcor(self):
        return self.ball.xcor()

    def ycor(self):
        return self.ball.ycor()

    def __del__(self):
        self.ball.clear()
        self.ball.hideturtle()# }}}

class Scoreboard:# {{{
    def __init__(self):
        self.scoreboard = Turtle()
        self.scoreboard.hideturtle()
        self.scoreboard.penup()
        self.scoreboard.color("white")
        self.left_score = 0
        self.right_score = 0

    def update_score(self, ball):
        if ball.hit_left_vertical_wall():
            self.right_score += 1
        elif ball.hit_right_vertical_wall():
            self.left_score += 1
        self.scoreboard.clear()
        self.scoreboard.write(arg=f"{self.left_score} | {self.right_score}", align="center", font=('Arial', 50, 'bold'))

    def set_position(self, x, y):
        self.scoreboard.teleport(x, y)# }}}

l_paddle = Paddle()
l_paddle.set_position(L_PADDLE_XCOR, 0)
r_paddle = Paddle()
r_paddle.set_position(R_PADDLE_XCOR, 0)

screen.listen()
screen.onkey(fun=l_paddle.move_up, key="w")
screen.onkey(fun=l_paddle.move_down, key="s")
screen.onkey(fun=r_paddle.move_up, key="Up")
screen.onkey(fun=r_paddle.move_down, key="Down")

scoreboard = Scoreboard()
scoreboard.set_position(0, GAME_HEIGHT//2-80)

while True:
    l_paddle.set_position(L_PADDLE_XCOR, 0)
    r_paddle.set_position(R_PADDLE_XCOR, 0)
    ball = Ball()
    scoreboard.update_score(ball)
    while not (ball.hit_left_vertical_wall() or ball.hit_right_vertical_wall()):
        ball.move(l_paddle, r_paddle)
        scoreboard.update_score(ball)
        screen.update()
        sleep(0.01)
    del ball
    sleep(1)

# ------------------------------------------------------------------------------
screen.exitonclick()
