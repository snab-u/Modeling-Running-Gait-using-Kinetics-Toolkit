#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu May 14 18:59:08 2026

@author: sadeknabil
"""
#Exercise 1
# y-coordinates of each heel strike, in meters
y = [0.13, 0.72, 1.29, 1.93, 2.55, 3.12, 3.71, 4.34, 4.95, 5.56]

step_lengths = []
n_steps = len(y) - 1

i = 0
while  i < n_steps:
    step_lengths.append(y[i+1] - y[i])
    i += 1

print(step_lengths)
#%%
#Exercise 2

measurements = []

continue_asking = True

while continue_asking:
    max_flexion = (input("Enter max shoulder flexion (deg), or Enter to stop:"))
    if (max_flexion) == "":
        continue_asking = False
    else:    
        measurements.append(float(max_flexion))

print(f"Max sholuder flexion: {measurements}")
#%%
#Exercise 3
grf = [
    0.5, 0.9, 0.2, 0.0, 0.3, 0.2, 0.4, 0.7, 5.5, 7.1, 4.5, 37.7, 180.8,
    400.2, 603.1, 598.4, 584.2, 620.6, 635.5, 602.7, 246.0, 14.5, -1.2,
    -0.7, 0.4, 0.5, 0.8, 0.6
]

def calculate_step_time(grf, threshold, sampling_frequency):
    """
    Calculate the step time using vertical ground reaction forces.

    Parameters
    ----------
    grf : list[float]
        A list of vertical ground reaction forces in newtons. There must
        be only one step in this list.
    threshold : float
        A value above which we consider the step begins, and below which
        the step ends.
    sampling_frequency : float
        The sampling frequency in Hz.

    Returns
    -------
    float
        The duration of the step.

    """
    current_index = 0
    while grf[current_index] < threshold:
        current_index += 1
        step_begins = current_index
    while grf[current_index] >= threshold:
        current_index += 1
        step_ends = current_index
    return(step_ends - step_begins)/ sampling_frequency

# Test it
calculate_step_time(grf, threshold=50, sampling_frequency=20)
#%%
#Exercise 4
meters = [0.329, 0.009, 0.210, 0.726, 0.686, 0.912, 0.285, 0.833, 0.334, 0.165]
#Create a list to input the values in
millimeters = []
#Create the loop. Multiply each element by 1000 to get millimeters and append it to the list
for each_measurement in meters:
    millimeters.append(each_measurement*1000)

#Test it
print(millimeters)
#%%
#Exercise 5
#Create a list to input values into
deg = []
measurement_1 = float(input("Enter max shoulder flexion (deg) [measurement 1]:"))
measurement_2 = float(input("Enter max shoulder flexion (deg) [measurement 2]:"))
measurement_3 = float(input("Enter max shoulder flexion (deg) [measurement 3]:"))
for i in range(1):
    print(f"[{measurement_1}, {measurement_2}, {measurement_3}]")

#%%
#OR you could do it this way:
# Initialize an empty list of measurements
measurements = []

# Ask the values
for i in range(3):
    str_value = input(
        f"Enter max shoulder flexion (deg) [measurement {i + 1}]: "
    )
    measurements.append(float(str_value))

# Print the result
print("Max shoulder flexion:", measurements)
#%%
#Exercise 6
# y-coordinates of each heel strike, in meters
y = [0.13, 0.72, 1.29, 1.93, 2.55, 3.12, 3.71, 4.34, 4.95, 5.56]
step_lengths = []
i = 0
n_steps = len(y) - 1

for heel_strike in range(n_steps):
    step_lengths.append(y[i+1]-y[i])
    i += 1

print(step_lengths)
#%%
#Exercise 7
push_force = [
    91.19, 99.22, 93.11, 91.76, 94.93, 96.54, 92.27, 96.01, 92.48,
    94.89, 91.55, 90.82, 97.91, 93.19, 95.65, 93.07, 93.65, 90.57,
    98.71, 99.97, 95.72, 96.27, 92.67, 93.4 , 98.84, 92.63, 97.03,
    93.93, 98.34, 95.82, 99.39, 99.29, 92.74, 90.29, 94.57, 90.69,
    93.16, 95.01, 93.16, 97.04, 97.23, 98.9 , 90.26, 97.46, 92.4 ,
    90.84, 97.39, 93.56, 97.47, 93.93
]

carriage_speed = [
    1.05, 1.08, 1.04, 1.09, 1.04, 1.06, 1.04, 1.05, 1.05, 1.05, 1.04,
    1.01, 1.09, 1.09, 1.05, 1.01, 1.06, 1.03, 1.08, 1.08, 1.09, 1.00,
    1.00, 1.00, 1.01, 1.05, 1.06, 1.03, 1.07, 1.02, 1.03, 1.07, 1.07,
    1.02, 1.04, 1.06, 1.00, 1.01, 1.00, 1.04, 1.08, 1.00, 1.02, 1.06,
    1.03, 1.06, 1.05, 1.01, 1.04, 1.00,
]

def calculate_power(force, speed):
    """
    Calculate the power based on force and speed.

    Parameters
    ----------
    force : list[float]
        A list of forces in newtons.
    speed : list[float]
        A list of speeds in m/s. Its length must be the same as force.

    Returns
    -------
    list[float]
        A list of powers in watts.

    """
    
    watts = []
    corresponding_speed = len(carriage_speed)
    i = 0
    for measurement in range(corresponding_speed):
        watts.append(push_force[i] * carriage_speed[i])
    return watts

calculate_power(push_force, carriage_speed)
#%%
#Exercise 
list_of_positions = [
    30.5, 30.511, 30.523, 30.535, 30.548, 30.56, 30.572, 30.584, 30.595, 30.606,
    30.619, 30.631, 30.645, 30.658, 30.672, 30.687, 30.702, 30.716, 30.731,
    30.746, 30.763, 30.779, 30.795, 30.81, 30.824, 30.838, 30.853, 30.868, 30.884,
    30.901, 30.917, 30.934, 30.951, 30.969, 30.988, 31.006, 31.024, 31.042, 31.059,
    31.076, 31.092, 31.109, 31.125, 31.143, 31.161, 31.178, 31.196, 31.214, 31.232,
    31.25
]

def calculate_speed(position, sampling_frequency):
    """
    Calculate speed based on position.

    Parameters
    ----------
    position : list[float]
        A list of positions in metres.
    sampling_frequency : float
        The frequency at which the positions were measured in Hz.

    Returns
    -------
    list[float]
        A list of speeds in m/s. This list is the same size as `position`.
        Since speed cannot be calculated for the first and last times, values
        of zero are returned for these times.
    
    """

    speed = [0]
    t = 1

    for position in range(1,len(list_of_positions) - 1):
        speed.append(((list_of_positions[t+1] - list_of_positions[t-1]) * sampling_frequency)/2)
    speed.append (0)
    return speed
        
# Test this function
calculate_speed(list_of_positions, 100)
        



    
    