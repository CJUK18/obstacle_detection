import random
import time
def move_forward():
    print("Moving forward")
    time.sleep(1)  
def slow_down():
    print("Slowing down")
    time.sleep(1)  
def stop_and_turn():
    print("Stopping and turning")
    time.sleep(1)  
while True:
    distance = random.randint(5, 100)
    print("distance to obstacle", distance)
    if distance < 20:
        print("Obstacle detected! Stopping and turning.")
        stop_and_turn()
    elif distance > 50:
        print("Path is clear. Moving forward.")
        move_forward()
    elif distance >= 20 and distance <= 50:
        print("Obstacle detected! Slowing down.")
        slow_down()