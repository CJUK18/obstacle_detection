import pygame

pygame.init()
pygame.font.init()
clock = pygame.time.Clock()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Robot Obstacle Simulator")
screen.fill((255, 255, 255))
robot_x = 400
robot_y = 300
font = pygame.font.Font(None, 36)
obstacles = [pygame.Rect(200, 150, 50, 50), pygame.Rect(500, 300, 50, 50), pygame.Rect(650, 450, 50, 50)]
collision_count = 0
sensor_status =  "Scanning"

def circle_rect_collision(circle_x, circle_y, radius, rect):
  closest_x = max(rect.left, min(circle_x, rect.right))
  closest_y = max(rect.top, min(circle_y, rect.bottom))

  distance_x = circle_x - closest_x
  distance_y = circle_y - closest_y
  return (distance_x**2) + (distance_y**2) <= (radius**2)

def distance_sensor(robot_x, robot_y, obstacles):
    nearest_distance = 200
    max_distance = 200
    for obstacle in obstacles:
        if (obstacle.top - 20 <= robot_y <= obstacle.bottom + 20 and
            0 <= obstacle.left - (robot_x + 20) < max_distance):
            distance = obstacle.left - (robot_x + 20)
            if distance < nearest_distance:
                nearest_distance = distance
    return nearest_distance

running = True
was_colliding = False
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
        if not was_colliding:
            collision_count += 1
        was_colliding = True
        robot_x, robot_y = previous_x, previous_y
    else:
        was_colliding = False
    sensor_distance = distance_sensor(robot_x, robot_y, obstacles)
    if sensor_distance <= 30:
        sensor_status = "Danger"
    elif 30 < sensor_distance <= 100:
        sensor_status = "Obstacle Approaching"
    else:
        sensor_status = "Clear"
    status_color = (255, 0, 0) if sensor_status == "Danger" else (255, 165, 0) if sensor_status == "Obstacle Approaching" else (0, 255, 0)
    screen.fill((255, 255, 255))
    pygame.draw.circle(screen, (0, 0, 255), (robot_x, robot_y), 20)
    for obstacle in obstacles:
        pygame.draw.rect(screen, (255, 0, 0), obstacle)
    text = font.render(f"Collisions: {collision_count}", True, (0, 0, 0))
    screen.blit(text, (10, 10))
    sensor_text = font.render(f"Sensor Distance: {sensor_distance} px", True, (0, 0, 0))
    screen.blit(sensor_text, (10, 50))
    status_text = font.render(f"Sensor Status: {sensor_status}", True, status_color)
    screen.blit(status_text, (10, 90))
    pygame.display.flip()
    clock.tick(60)
pygame.quit()



