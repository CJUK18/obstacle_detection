import pygame

pygame.init()
clock = pygame.time.Clock()
clock.tick(60)
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Robot Obstacle Simulator")
screen.fill((255, 255, 255))
robot_x = 400
robot_y = 300


running = True
while running:
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        robot_x -= 5
    if keys[pygame.K_RIGHT]:
        robot_x += 5
    if keys[pygame.K_UP]:
        robot_y -= 5
    if keys[pygame.K_DOWN]:
        robot_y += 5
    robot_x = max(20, min(robot_x, 780))
    robot_y = max(20, min(robot_y, 580))
    screen.fill((255, 255, 255))
    pygame.draw.circle(screen, (0, 0, 255), (robot_x, robot_y), 20)
    pygame.display.flip()
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
pygame.quit()



