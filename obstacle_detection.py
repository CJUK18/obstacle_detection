import random
import time
obstacles_detected = 0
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
        obstacles_detected += 1
        print("Obstacle detected! Stopping and turning.")
        stop_and_turn()
    elif distance > 50:
        print("Path is clear. Moving forward.")
        move_forward()
    else:
        print("Obstacle detected! Slowing down.")
        slow_down()
    print("Total obstacles detected:", obstacles_detected)  
    if obstacles_detected >= 5:
        print("Max obstacles detected. Shut down")
        break