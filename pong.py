import pygame, sys

# 初始化
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong Game")
clock = pygame.time.Clock()

# 颜色
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# 球参数
ball = pygame.Rect(WIDTH//2-15, HEIGHT//2-15, 30, 30)
ball_speed_x = 5
ball_speed_y = 5

# 挡板参数
paddle_width, paddle_height = 20, 100
player1 = pygame.Rect(50, HEIGHT//2 - paddle_height//2, paddle_width, paddle_height)
player2 = pygame.Rect(WIDTH-50-paddle_width, HEIGHT//2 - paddle_height//2, paddle_width, paddle_height)
paddle_speed = 7

# 分数
score1 = 0
score2 = 0
font = pygame.font.Font(None, 50)

# 游戏循环
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # 玩家控制
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w] and player1.top > 0:
        player1.y -= paddle_speed
    if keys[pygame.K_s] and player1.bottom < HEIGHT:
        player1.y += paddle_speed
    if keys[pygame.K_UP] and player2.top > 0:
        player2.y -= paddle_speed
    if keys[pygame.K_DOWN] and player2.bottom < HEIGHT:
        player2.y += paddle_speed

    # 球移动
    ball.x += ball_speed_x
    ball.y += ball_speed_y

    # 碰撞检测
    if ball.top <= 0 or ball.bottom >= HEIGHT:
        ball_speed_y *= -1
    if ball.colliderect(player1) or ball.colliderect(player2):
        ball_speed_x *= -1

    # 计分
    if ball.left <= 0:
        score2 += 1
        ball.center = (WIDTH//2, HEIGHT//2)
        ball_speed_x *= -1
    if ball.right >= WIDTH:
        score1 += 1
        ball.center = (WIDTH//2, HEIGHT//2)
        ball_speed_x *= -1

    # 绘制
    screen.fill(BLACK)
    pygame.draw.rect(screen, WHITE, player1)
    pygame.draw.rect(screen, WHITE, player2)
    pygame.draw.ellipse(screen, WHITE, ball)
    pygame.draw.aaline(screen, WHITE, (WIDTH//2, 0), (WIDTH//2, HEIGHT))

    # 显示分数
    text = font.render(f"{score1} : {score2}", True, WHITE)
    screen.blit(text, (WIDTH//2 - text.get_width()//2, 20))

    pygame.display.flip()
    clock.tick(60)