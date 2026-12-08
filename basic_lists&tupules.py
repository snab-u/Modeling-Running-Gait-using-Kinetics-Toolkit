#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue May 12 19:24:15 2026

@author: sadeknabil
"""
#Exercise 1

# y-coordinates of each heel strike, in meters
y = [0.13, 0.72, 1.29, 1.93, 2.55, 3.12, 3.71, 4.34, 4.95, 5.56]

def calculate_step_length(y, step):
    """
    Calculate the step length of a given step.

    Parameters
    ----------
    y : list[float]
        A list of every heel strike's y coordinates for a given recording.
    step : int
        The index of the step we want to calculate, the first step being 0.

    Returns
    -------
    float
        The requested step length.
    """
    if step+1 < len(y):
        return(y[step+1] - y[step])

    else:
        return(0)
# Test it
print(calculate_step_length(y, 0))
print(calculate_step_length(y, 1))
print(calculate_step_length(y, 2))
print(calculate_step_length(y, 9))
#%%
#Exercise 2

#Questions 1: This is an index error because the first value starts a 0,
#which means that there are really in total 9 values in this list
#When 9 was inputted into the function, it could not find [step+1] because
#there is no existing value after 9 on the index

#Question 2: Added a condition (if statement); if step + 1 is equal to or
#greater than 9, then it will return the value 0
#%%
#Exercise 3
list_of_strings = ["zero", "one", "two", "three", "four", "five"]

list_of_strings[6::-1]
#%%
#Exercise 4
# y-coordinates of each heel strike, in meters
y = [0.13, 0.72, 1.29, 1.93, 2.55, 3.12, 3.71, 4.34, 4.95, 5.56]

y_right = y[1:-1:2]
y_left = y[2::2]

#Print the results
print(y_right)
print(y_left)
#%%
#Exercise 5
max_flexion = [
    [ 98.5,  91.2,  94. ,  93.6,  98. ,  95.9,  96. ,  97. ,  99. , 103.2],
    [104.1, 105.2, 106.4, 104.6, 106. , 105.1, 108.3, 109.8, 112.2, 111.8],
    [114.9, 111.1, 112.5, 117.4, 116.8, 119.3, 118.3, 117.9, 120.8, 120.9],
    [122.3, 123.6, 123.6, 127.6, 125.4, 127. , 130.3, 129.7, 128.7, 131.2],
]
max_flexion[0] [0] = 93.5

#Test the new list
max_flexion

#Exercise 6
one_list = max_flexion[0]
one_list.extend(max_flexion[1])
one_list.extend(max_flexion[2])
one_list.extend(max_flexion[3])

one_list




