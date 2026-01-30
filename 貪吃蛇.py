import turtle
import random
import time

# 設定
CELL_SIZE = 20
GRID_WIDTH = 32
GRID_HEIGHT = 24
WINDOW_WIDTH = CELL_SIZE * GRID_WIDTH
WINDOW_HEIGHT = CELL_SIZE * GRID_HEIGHT
GAME_SPEED = 0.1  # 秒

# 顏色
BG_COLOR = "#000000"
SNAKE_COLOR = "#00C800"
SNAKE_HEAD_COLOR = "#009600"
FOOD_COLOR = "#C80000"
TEXT_COLOR = "#FFFFFF"

# 初始化視窗
screen = turtle.Screen()
screen.setup(width=WINDOW_WIDTH, height=WINDOW_HEIGHT)
screen.bgcolor(BG_COLOR)
screen.title("貪吃蛇 Snake")
screen.tracer(0)

# 繪製邊框
border = turtle.Turtle()
border.speed(0)
border.pensize(2)
border.pencolor("#404040")
border.hideturtle()
border.penup()
border.goto(-WINDOW_WIDTH // 2, -WINDOW_HEIGHT // 2)
border.pendown()
for _ in range(4):
    border.forward(WINDOW_WIDTH if border.xcor() == -WINDOW_WIDTH // 2 or border.xcor() == WINDOW_WIDTH // 2 else WINDOW_HEIGHT)
    border.left(90)

# 分數顯示
score_display = turtle.Turtle()
score_display.speed(0)
score_display.color(TEXT_COLOR)
score_display.hideturtle()
score_display.penup()
score_display.goto(-WINDOW_WIDTH // 2 + 10, WINDOW_HEIGHT // 2 - 30)

# 遊戲結束訊息
game_over_display = turtle.Turtle()
game_over_display.speed(0)
game_over_display.color(TEXT_COLOR)
game_over_display.hideturtle()
game_over_display.penup()

# 蛇的初始化
snake = [(0, 0), (-CELL_SIZE, 0), (-CELL_SIZE * 2, 0)]
direction = (CELL_SIZE, 0)
next_direction = direction

# 食物的初始化
def spawn_food():
    while True:
        x = random.randint(-WINDOW_WIDTH // 2 + CELL_SIZE, WINDOW_WIDTH // 2 - CELL_SIZE)
        y = random.randint(-WINDOW_HEIGHT // 2 + CELL_SIZE, WINDOW_HEIGHT // 2 - CELL_SIZE)
        # 對齐到網格
        x = (x // CELL_SIZE) * CELL_SIZE
        y = (y // CELL_SIZE) * CELL_SIZE
        if (x, y) not in snake:
            return (x, y)

food = spawn_food()

# 食物烏龜
food_turtle = turtle.Turtle()
food_turtle.shape("square")
food_turtle.color(FOOD_COLOR)
food_turtle.penup()
food_turtle.shapesize(CELL_SIZE / 20, CELL_SIZE / 20)
food_turtle.goto(food)

# 蛇的烏龜
snake_turtles = []
for i, (x, y) in enumerate(snake):
    t = turtle.Turtle()
    t.shape("square")
    t.color(SNAKE_HEAD_COLOR if i == 0 else SNAKE_COLOR)
    t.penup()
    t.shapesize(CELL_SIZE / 20, CELL_SIZE / 20)
    t.goto(x, y)
    snake_turtles.append(t)

# 遊戲狀態
score = 0
game_over = False
game_speed = GAME_SPEED

# 鍵盤控制
def move_up():
    global next_direction
    if direction[1] == 0:  # 不允許反向
        next_direction = (0, CELL_SIZE)

def move_down():
    global next_direction
    if direction[1] == 0:
        next_direction = (0, -CELL_SIZE)

def move_left():
    global next_direction
    if direction[0] == 0:
        next_direction = (-CELL_SIZE, 0)

def move_right():
    global next_direction
    if direction[0] == 0:
        next_direction = (CELL_SIZE, 0)

def restart():
    global snake, direction, next_direction, food, score, game_over, game_speed
    snake = [(0, 0), (-CELL_SIZE, 0), (-CELL_SIZE * 2, 0)]
    direction = (CELL_SIZE, 0)
    next_direction = direction
    score = 0
    game_over = False
    game_speed = GAME_SPEED
    
    # 清除舊的烏龜
    for t in snake_turtles:
        t.hideturtle()
    snake_turtles.clear()
    
    # 重建蛇
    for i, (x, y) in enumerate(snake):
        t = turtle.Turtle()
        t.shape("square")
        t.color(SNAKE_HEAD_COLOR if i == 0 else SNAKE_COLOR)
        t.penup()
        t.shapesize(CELL_SIZE / 20, CELL_SIZE / 20)
        t.goto(x, y)
        snake_turtles.append(t)
    
    food = spawn_food()
    food_turtle.goto(food)
    
    game_over_display.clear()
    score_display.clear()

def quit_game():
    screen.bye()

# 綁定鍵盤
screen.listen()
screen.onkey(move_up, "Up")
screen.onkey(move_up, "w")
screen.onkey(move_down, "Down")
screen.onkey(move_down, "s")
screen.onkey(move_left, "Left")
screen.onkey(move_left, "a")
screen.onkey(move_right, "Right")
screen.onkey(move_right, "d")
screen.onkey(restart, "r")
screen.onkey(quit_game, "q")
screen.onkey(quit_game, "Escape")

# 主遊戲迴圈
while True:
    time.sleep(game_speed)
    
    if not game_over:
        # 更新方向（移除 global direction 錯誤）
        if (next_direction[0] != -direction[0] or next_direction[1] != -direction[1]):
            direction = next_direction
        
        # 計算新頭部位置
        new_head = (snake[0][0] + direction[0], snake[0][1] + direction[1])
        
        # 邊界檢查
        if (new_head[0] < -WINDOW_WIDTH // 2 or new_head[0] >= WINDOW_WIDTH // 2 or
                new_head[1] < -WINDOW_HEIGHT // 2 or new_head[1] >= WINDOW_HEIGHT // 2):
            game_over = True
        # 撞到自己
        elif new_head in snake:
            game_over = True
        else:
            snake.insert(0, new_head)
            
            # 吃到食物
            if new_head == food:
                score += 1
                food = spawn_food()
                food_turtle.goto(food)
                game_speed = max(0.03, GAME_SPEED - score * 0.003)
            else:
                snake.pop()
            
            # 更新蛇的視覺
            new_turtle = turtle.Turtle()
            new_turtle.shape("square")
            new_turtle.color(SNAKE_HEAD_COLOR)
            new_turtle.penup()
            new_turtle.shapesize(CELL_SIZE / 20, CELL_SIZE / 20)
            new_turtle.goto(new_head)
            snake_turtles.insert(0, new_turtle)
            
            # 更新舊頭部為身體顏色
            if len(snake_turtles) > 1:
                snake_turtles[1].color(SNAKE_COLOR)
            
            # 移除尾部
            if len(snake_turtles) > len(snake):
                old_turtle = snake_turtles.pop()
                old_turtle.hideturtle()
    
    # 更新分數顯示
    score_display.clear()
    score_display.write(f"分數: {score}", font=("Arial", 20, "normal"))
    
    # 遊戲結束顯示
    if game_over:
        game_over_display.goto(0, 0)
        game_over_display.write("遊戲結束", align="center", font=("Arial", 40, "bold"))
        game_over_display.goto(0, -40)
        game_over_display.write("按 R 重新開始，Q 離開", align="center", font=("Arial", 16, "normal"))
    
    screen.update()