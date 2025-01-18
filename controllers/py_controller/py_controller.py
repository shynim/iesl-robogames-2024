from controller import Robot, Camera

def run_robot(robot):
    """ Wall following robot """

    # get the time step of the current world.
    timestep = int(robot.getBasicTimeStep())
    max_speed = 6.24
    check_colour = False

    # Enable motors
    left_motor = robot.getDevice('left wheel motor')
    right_motor = robot.getDevice('right wheel motor')

    left_motor.setPosition(float('inf'))
    left_motor.setVelocity(0.0)

    right_motor.setPosition(float('inf'))
    right_motor.setVelocity(0.0)

    # Enable proximity sensors
    prox_sensors = []
    for ind in range(8):
        sensor_name = 'ps' + str(ind)
        prox_sensors.append(robot.getDistanceSensor(sensor_name))
        prox_sensors[ind].enable(timestep)

    # Enable camera
    camera = robot.getDevice('camera')
    camera.enable(timestep)
    # camera.recognitionEnable(timestep)
    camera.enableRecognitionSegmentation()

    def detectEnd():
        image = camera.getImageArray()
        if image:
        # display the components of each pixel
            for x in range(0,camera.getWidth()):
                for y in range(0,camera.getHeight()):
                    red   = image[x][y][0]
                    green = image[x][y][1]
                    blue  = image[x][y][2]
                    gray  = (red + green + blue) / 3
                    if((green - red) > 30 and (green - blue) > 30):
                        print('Found green')
                        left_motor.setVelocity(0.0)
                        right_motor.setVelocity(0.0)
                        exit()
                        
                        return
                        
                    print('r='+str(red)+' g='+str(green)+' b='+str(blue))

    # Main loop:
    # perform simulation steps until Webots is stopping the controller
    while robot.step(timestep) != -1:
        # Read the sensors:
        for ind in range(8):
            print('ind: {}, val: {}'.format(ind, prox_sensors[ind].getValue()))

        # Process sensor data here.
        right_wall = prox_sensors[2].getValue() > 75
        right_corner = prox_sensors[1].getValue() > 75
        front_wall = prox_sensors[0].getValue() > 80

        left_speed = max_speed
        right_speed = max_speed

        if front_wall:
            print("Turn right in place")
            left_speed = -max_speed
            right_speed = max_speed

            if not check_colour:
                detectEnd()
                check_colour = True

        else:
            if right_wall:
                check_colour = False
                print("Drive forward")
                left_speed = max_speed
                right_speed = max_speed

            else:
                print("Turn left")
                left_speed = max_speed
                right_speed = max_speed / 6

            if right_corner:
                left_speed = max_speed / 6
                right_speed = max_speed

        # Enter here functions to send actuator commands, like:
        left_motor.setVelocity(left_speed)
        right_motor.setVelocity(right_speed)

if __name__ == "__main__":
    # create the Robot instance.
    my_robot = Robot()
    run_robot(my_robot)