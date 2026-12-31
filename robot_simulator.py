import pygame

pygame.init()
clock = pygame.time.Clock()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Robot Obstacle Simulator")
screen.fill((255, 255, 255))
robot_x = 400
robot_y = 300
obstacles = [pygame.Rect(200, 150, 50, 50), pygame.Rect(500, 300, 50, 50), pygame.Rect(650, 450, 50, 50)]
def circle_rect_collision(circle_x, circle_y, radius, rect):
  closest_x = max(rect.left, min(circle_x, rect.right))
  closest_y = max(rect.top, min(circle_y, rect.bottom))

  distance_x = circle_x - closest_x
  distance_y = circle_y - closest_y
  return (distance_x**2) + (distance_y**2) <= (radius**2)


running = True
while running:
    for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
    if not running: break
    previous_x, previous_y = robot_x, robot_y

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
    collision = False
    for obstacle in obstacles:
        if circle_rect_collision(robot_x, robot_y, 20, obstacle):
            print("Collision detected with obstacle at", obstacle.topleft)
            collision = True
            break
    if collision:
        robot_x, robot_y = previous_x, previous_y
    screen.fill((255, 255, 255))
    pygame.draw.circle(screen, (0, 0, 255), (robot_x, robot_y), 20)
    for obstacle in obstacles:
        pygame.draw.rect(screen, (255, 0, 0), obstacle)

    pygame.display.flip()
    clock.tick(60)
pygame.quit()



