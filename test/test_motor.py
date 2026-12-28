#!/usr/bin/env python3
"""Test that both rear wheels turn forward and backward as printed.

Lift the car so both rear wheels are off the ground before running.
Watch the two rear wheels during each step: both should turn in the
direction printed in the terminal.
"""

import time

from picarx import Picarx

SPEED = 30  # motor power in percent, same as 2.move.py
RUN_SECONDS = 2.0  # long enough to see the direction of both wheels
PAUSE_SECONDS = 1.0  # stop time between the two steps


def main():
    print("Lift both rear wheels off the ground before the test.")
    px = Picarx()  # reset the MCU and load the saved calibration
    try:
        px.set_dir_servo_angle(0)  # center the front wheels
        time.sleep(0.5)  # let the steering servo settle

        print(
            "1/2 FORWARD: both rear wheels should turn forward "
            "(the top of each wheel moves toward the front of the car).",
            flush=True,
        )
        px.forward(SPEED)  # drive both rear wheels forward
        time.sleep(RUN_SECONDS)
        px.stop()  # stop both motors
        time.sleep(PAUSE_SECONDS)

        print(
            "2/2 BACKWARD: both rear wheels should turn backward "
            "(the top of each wheel moves toward the rear of the car).",
            flush=True,
        )
        px.backward(SPEED)  # drive both rear wheels backward
        time.sleep(RUN_SECONDS)
        px.stop()  # stop both motors
        print("Test finished.")
    finally:
        px.stop()  # always leave both motors stopped


if __name__ == "__main__":
    main()
