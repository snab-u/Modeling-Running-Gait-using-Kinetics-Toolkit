#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue May 19 17:57:44 2026

@author: sadeknabil
"""

import numpy as np

#%%
#Exercise 1
force = np.zeros((250))
force
#%%
#Exercise 2
np.ones((15, 3))
#%%
#Exercise 3

import numpy as np

# The initial time is 0 s
# The final time corresponds to 2.5 seconds
# The number of points is 2.5 * 100Hz = 250.

time = np.arange(251) / 100

time
#%%
#Exercise 4
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 1, 100)
s = -9.81
v = s * t

plt.plot(t, v)
plt.xlabel("Time (s)")
plt.ylabel("Velocity (m/s**2")
plt.grid(True)
#%%
#Exercise 5
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 1, 100)

x = 10
y = -9.81 * t

v = np.sqrt(x**2 + y**2)

plt.plot(t, v)
plt.xlabel("Time (s)")
plt.ylabel("Total Velocity (m/s**2")
plt.grid(True)
#%%
#Exercise 6
import numpy as np
import matplotlib.pyplot as plt

def plot_force(mass: float):
    """
    Determine the backward force of a person walking on an inclined treadmill.

    Parameters
    ----------
    mass : float
        The mass of the person.

    Returns
    -------
    Backwards force the person is generating
    """
    angle = np.linspace(-20, 20, 100)
    force = mass * 9.81 * np.sin(np.deg2rad(angle))
    plt.plot(angle, force)
    plt.xlabel("Angle")
    plt.ylabel("Force")
    plt.grid(True)


plot_force(65)
#%%
#Exercise 6

import numpy as np

forces = np.array(
    [
        [0.17619048, 0.82380952, 17.61904762],
        [0.21428571, 0.78571429, 21.42857143],
        [0.17619048, 0.82380952, 17.61904762],
        [0.17619048, 0.82380952, 17.61904762],
        [0.17619048, 0.82380952, 17.61904762],
        [0.32857143, 0.67142857, 32.85714286],
        [0.25238095, 0.74761905, 25.23809524],
        [0.17619048, 0.82380952, 17.61904762],
        [0.29047619, 0.70952381, 29.04761905],
        [0.32857143, 0.67142857, 32.85714286],
        [0.25238095, 0.74761905, 25.23809524],
        [0.21428571, 0.78571429, 21.42857143],
        [0.67142857, 0.32857143, 67.14285714],
        [8.1, -7.1, 810.0],
        [8.70952381, -7.70952381, 870.95238095],
        [8.02380952, -7.02380952, 802.38095238],
        [7.26190476, -6.26190476, 726.19047619],
        [7.75714286, -6.75714286, 775.71428571],
        [9.47142857, -8.47142857, 947.14285714],
        [9.85238095, -8.85238095, 985.23809524],
        [9.54761905, -8.54761905, 954.76190476],
        [8.63333333, -7.63333333, 863.33333333],
        [7.83333333, -6.83333333, 783.33333333],
        [6.76666667, -5.76666667, 676.66666667],
        [5.2047619, -4.2047619, 520.47619048],
        [2.95714286, -1.95714286, 295.71428571],
        [1.50952381, -0.50952381, 150.95238095],
        [0.48095238, 0.51904762, 48.0952381],
        [-0.01428571, 1.01428571, -1.42857143],
        [0.02380952, 0.97619048, 2.38095238],
        [0.17619048, 0.82380952, 17.61904762],
        [0.02380952, 0.97619048, 2.38095238],
        [0.06190476, 0.93809524, 6.19047619],
        [0.06190476, 0.93809524, 6.19047619],
        [0.06190476, 0.93809524, 6.19047619],
        [0.02380952, 0.97619048, 2.38095238],
        [0.06190476, 0.93809524, 6.19047619],
        [0.13809524, 0.86190476, 13.80952381],
    ]
)

mean_forces = np.array(np.mean(forces, axis=0))
resulting_forces = np.array(np.sqrt(np.sum(forces**2, axis=1)))
mean_resulting_forces = np.array(np.mean(resulting_forces))

print("====Mean Forces====")
print(mean_forces)
print("====Resulting Forces====")
print(resulting_forces)
print("====Mean of Resulting Forces====")
print(mean_resulting_forces)
#%%
#Exercise 7
import numpy as np
import matplotlib.pyplot as plt

force = np.array(
    [
        17.61, 21.42, 17.61, 17.61, 17.61, 32.85, 25.23, 17.61, 29.04, 32.85,
        25.23, 21.42, 67.14, 810.0, 870.95, 802.38, 726.19, 775.71, 947.14,
        985.23, 954.76, 863.33, 783.33, 676.66, 520.47, 295.71, 150.95, 48.09,
        -1.42, 2.38, 17.61, 2.38, 6.19, 6.19, 6.19, 2.38, 6.19, 13.80,
    ]
)

is_weight_support = force>100

plt.plot(force, label="Vertical forces") 
plt.plot(is_weight_support * 1000, label="Weight Support Phase")
plt.xlabel("# Sample")
plt.ylabel("Force(N)")
plt.grid(True)
#%%
#Exercise 8
import numpy as np
import matplotlib.pyplot as plt

acc = [0.01, 0.01, 0.00, 0.00, 0.02, 0.77, 0.82, 0.86, 0.81, 0.74, 0.07, 0.02]
time = np.array([0, 0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.07, 0.08, 0.09, 0.1, 0.11])

acc_array = np.array(acc)
acc_modified = acc_array.copy()
acc_modified[:-4] = acc_modified[4:]
acc_modified[-4:] = 0

plt.plot(time, acc, "o-r", label="Original data")
plt.plot(time, acc_modified, "o--b",  label="Modified data")
plt.legend()
plt.xlabel("Time (s)")
plt.ylabel("Acceleration")
plt.grid(True)
#%%
#Exercise 9
import numpy as np

step_length = np.array(
    [0.707, 0.730, 0.752, 0.707, 0.691, 0.726, 0.722, 0.726, 0.710, 0.661]
)  # in meters

print(step_length[2:])
print(step_length[-2:])
print(step_length[2:-3])
print(step_length[2::2])
int_mask = [0, 2, 4, 5, 6]
print(step_length[int_mask])
boolean_mask = [True, False, False, False, False, False, False, False, False, True]
print(step_length[boolean_mask])
#%%
#Exercise 10
import numpy as np
import matplotlib.pyplot as plt
p = np.array(
    [
        0.    , 0.0099, 0.0196, 0.0291, 0.0384, 0.0475, 0.0564, 0.0651,
        0.0736, 0.0819, 0.09  , 0.0979, 0.1056, 0.1131, 0.1204, 0.1275,
        0.1344, 0.1411, 0.1476, 0.1539, 0.16  , 0.1659, 0.1716, 0.1771,
        0.1824, 0.1875, 0.1924, 0.1971, 0.2016, 0.2059, 0.21  , 0.2139,
        0.2176, 0.2211, 0.2244, 0.2275, 0.2304, 0.2331, 0.2356, 0.2379,
        0.24  , 0.2419, 0.2436, 0.2451, 0.2464, 0.2475, 0.2484, 0.2491,
        0.2496, 0.2499, 0.25  , 0.2499, 0.2496, 0.2491, 0.2484, 0.2475,
        0.2464, 0.2451, 0.2436, 0.2419, 0.24  , 0.2379, 0.2356, 0.2331,
        0.2304, 0.2275, 0.2244, 0.2211, 0.2176, 0.2139, 0.21  , 0.2059,
        0.2016, 0.1971, 0.1924, 0.1875, 0.1824, 0.1771, 0.1716, 0.1659,
        0.16  , 0.1539, 0.1476, 0.1411, 0.1344, 0.1275, 0.1204, 0.1131,
        0.1056, 0.0979, 0.09  , 0.0819, 0.0736, 0.0651, 0.0564, 0.0475,
        0.0384, 0.0291, 0.0196, 0.0099
    ]
)

t = np.arange(100)/100
v = (p[2:] - p[0:-2])/(t[2:] - t[0:-2])

plt.plot(t[1:-1], v, label = "Velocity")
plt.plot(t, p, label = "Position")
plt.legend()
plt.xlabel("Time (s)")
plt.ylabel("Position")
plt.grid(True)
#%%
#Exercise 11
signal = np.array(
    [
        0.436, 0.493, 0.467, 0.467, 0.482, 0.497, 0.474, 0.493, 0.474, 0.467,
        0.470, 0.455, 0.482, 0.501, 0.470, 0.482, 0.467, 0.467, 0.558, 0.413,
        0.463, 0.444, 0.463, 0.417, 0.528, 0.455, 0.486, 0.459, 0.490, 0.459,
    ]
)

filtered_signal = signal.copy()
i = 0
for each_measurement in range(len(filtered_signal) - 2):
    signal_average = np.sum(filtered_signal[i:i+3]) / 3
    filtered_signal[i] = signal_average
    i += 1
    
filtered_signal

plt.plot(signal, label = "Raw")
plt.plot(filtered_signal, label = "Filtered")
plt.legend()
#%%
#Exercise 12
import numpy as np

forces = np.array(
    [
        [0.17619048, 0.82380952, 17.61904762],
        [0.21428571, 0.78571429, 21.42857143],
        [0.17619048, 0.82380952, 17.61904762],
        [0.17619048, 0.82380952, 17.61904762],
        [0.17619048, 0.82380952, 17.61904762],
        [0.32857143, 0.67142857, 32.85714286],
        [0.25238095, 0.74761905, 25.23809524],
        [0.17619048, 0.82380952, 17.61904762],
        [0.29047619, 0.70952381, 29.04761905],
        [0.32857143, 0.67142857, 32.85714286],
        [0.25238095, 0.74761905, 25.23809524],
        [0.21428571, 0.78571429, 21.42857143],
        [0.67142857, 0.32857143, 67.14285714],
        [8.1, -7.1, 810.0],
        [8.70952381, -7.70952381, 870.95238095],
        [8.02380952, -7.02380952, 802.38095238],
        [7.26190476, -6.26190476, 726.19047619],
        [7.75714286, -6.75714286, 775.71428571],
        [9.47142857, -8.47142857, 947.14285714],
        [9.85238095, -8.85238095, 985.23809524],
        [9.54761905, -8.54761905, 954.76190476],
        [8.63333333, -7.63333333, 863.33333333],
        [7.83333333, -6.83333333, 783.33333333],
        [6.76666667, -5.76666667, 676.66666667],
        [5.2047619, -4.2047619, 520.47619048],
        [2.95714286, -1.95714286, 295.71428571],
        [1.50952381, -0.50952381, 150.95238095],
        [0.48095238, 0.51904762, 48.0952381],
        [-0.01428571, 1.01428571, -1.42857143],
        [0.02380952, 0.97619048, 2.38095238],
        [0.17619048, 0.82380952, 17.61904762],
        [0.02380952, 0.97619048, 2.38095238],
        [0.06190476, 0.93809524, 6.19047619],
        [0.06190476, 0.93809524, 6.19047619],
        [0.06190476, 0.93809524, 6.19047619],
        [0.02380952, 0.97619048, 2.38095238],
        [0.06190476, 0.93809524, 6.19047619],
        [0.13809524, 0.86190476, 13.80952381],
    ]
)

z_forces = forces[:, 2]
support_phase = z_forces > 10
x_forces = forces[:, 0]

mean_x = np.mean(x_forces[support_phase])

print(f"The mean of x forces during ground contact was: {mean_x:.3f}")