#!/usr/bin/env pybricks-micropython
from pybricks.hubs import EV3Brick
from pybricks.ev3devices import (Motor, TouchSensor, ColorSensor,
                                 InfraredSensor, UltrasonicSensor, GyroSensor)
from pybricks.parameters import Port, Stop, Direction, Button, Color
from pybricks.tools import wait, StopWatch, DataLog
from pybricks.robotics import DriveBase
from pybricks.media.ev3dev import SoundFile, ImageFile

from pid import PIDController as pid
from math import pi

# Create your objects here.
ev3 = EV3Brick()
l_motor = Motor(Port.A)
r_motor = Motor(Port.B)
color = ColorSensor(Port.S1)
refl = ColorSensor(Port.S2)
drive_table = Motor(Port.C)
claw = Motor(Port.D)

SPEED = 999999999999999999
WHEEL_DIAMETER = 42

robot = DriveBase(l_motor, r_motor, WHEEL_DIAMETER)
lineFollower = pid(1, 0, 0, 50, 100)

# Write your program here.
ev3.speaker.beep()

def distOnLine(target):
    now = l_motor.angle()
    while l_motor.angle() - now < target:
        robot.drive(SPEED, lineFollower())
    robot.stop()

def angle2dist(angle):
    return angle * pi * WHEEL_DIAMETER / 360