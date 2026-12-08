#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun May 17 15:24:45 2026

@author: sadeknabil
"""

#Exercise 1
import matplotlib.pyplot as plt

t = [0.0, 2.0, 4.0, 6.0, 8.0, 10.0, 12.0, 14.0, 16.0, 18.0, 20.0]  # seconds
p = [0.0, 8.9, 28.0, 45.2, 60.4, 67.4, 75.5, 86.2, 93.0, 95.3, 100.0]  # metres

plt.plot(t, p)
plt.xlabel("Time (s)")
plt.ylabel("Position (m)")

plt.title("Race profile of a sprinter")

plt.grid(True)

#%%
#Exercise 2

import matplotlib.pyplot as plt

t = [0.0, 2.0, 4.0, 6.0, 8.0, 10.0, 12.0, 14.0, 16.0, 18.0, 20.0]  # seconds
p = [0.0, 8.9, 28.0, 45.2, 60.4, 67.4, 75.5, 86.2, 93.0, 95.3, 100.0]  # metres

timing_gates_time = [0.0, 2.65, 5.70, 10.25, 20.0]

plt.plot(t, p, label="Video camera")
plt.plot(timing_gates_time, [0, 25, 50, 75, 100], label="Timing gates")
plt.legend()

plt.xlabel("Time (s)")
plt.ylabel("Position (m)")

plt.title("Race profile of a sprinter")

plt.grid(True)
#%%
#Exercise 3
import matplotlib.pyplot as plt

# Video camera data
t = [0.0, 2.0, 4.0, 6.0, 8.0, 10.0, 12.0, 14.0, 16.0, 18.0, 20.0]  # seconds
p = [0.0, 8.9, 28.0, 45.2, 60.4, 67.4, 75.5, 86.2, 93.0, 95.3, 100.0]  # metres

# Timing gates data (placed at positions 0m, 25m, 50m, 75m, and 100m)
timing_gates_time = [0.0, 2.65, 5.70, 10.25, 20.0]  # seconds

plt.plot(t, p, "s-k", label="Video camera")
plt.plot(timing_gates_time, [0, 25, 50, 75, 100], "o--k", label="Timing gates")
plt.legend()

plt.xlabel("Time (s)")
plt.ylabel("Position (m)")

plt.title("Race profile of a sprinter")

plt.grid(True)
#%%
#Exercise 4
import matplotlib.pyplot as plt

force = [
    0.37571429, 0.39095238, 0.38333333, 0.37190476, 0.37952381, 0.36809524,
    0.40238095, 0.37571429, 0.37571429, 0.37571429, 0.39857143, 0.36047619,
    0.38333333, 0.36428571, 0.74142857, 0.97      , 0.29952381, 0.41761905,
    0.33380952, 0.38333333, 0.35285714, 0.37571429, 0.36428571, 0.38333333,
    0.36809524, 0.37571429, 0.36428571, 0.37571429, 0.38333333, 0.36047619,
    0.37571429, 0.36047619, 0.37190476, 0.36809524, 0.35285714, 0.35666667,
    0.37190476, 0.38333333, 0.36809524, 0.38333333, 0.36809524, 0.36428571,
    0.37571429, 0.36047619
]
     
time = [
    0. , 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1. , 1.1, 1.2,
    1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2. , 2.1, 2.2, 2.3, 2.4, 2.5,
    2.6, 2.7, 2.8, 2.9, 3. , 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8,
    3.9, 4. , 4.1, 4.2, 4.3
]
plt.plot(time, force)
plt.xlabel("Time(s)")
plt.ylabel("Force (uncalibrated signal in volts)")
points = plt.ginput(1)

def get_spike_time(time: list[float], force: list[float]) -> float:
    """
    Interactively get spike time by asking a user to click on it.

    This function plots the signal defined by `time` and `force`, then waits
    for the user to click on the spike, and then returns the spike time in
    seconds.

    Parameters
    ----------
    time
        A series of time, in seconds.

    force
        A series of force, that is the same length as `time`, in newtons.

    Returns
    -------
    float
        The time selected by the user, in seconds.

    """
    return points[0][0]


get_spike_time(time, force)




