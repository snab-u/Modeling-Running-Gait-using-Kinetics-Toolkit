#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun May 10 12:32:20 2026

@author: sadeknabil
"""
#Exercise 1
def print_info(participant,firstname, lastname, age, height, weight):
    print("=============")
    print(f"Participant {participant}: {firstname} {lastname}")
    print(f"{age} years old")
    print(f"Height: {height} m")
    print(f"Weight: {weight} kg")
    print(f"BMI: {weight/(height**2):.2f}")
    print("=============")
    
print_info(1, "Catherina", "Smith", 20, 1.5, 50.2)
# %%
#Exercise 2
def calculate_bmi(height, weight):
    bmi = weight/(height**2)
    return bmi

print(calculate_bmi(1.5, 50.2))
# %%
#Exercise 3: Docstrings and Return values
#When doing data analysis on NumPy or Matplotlib, make sure to document your functions
def format_info(participant, firstname, lastname, age, height, weight):
    """
   Format the provided information into a human-readable string.

   Parameters
   ----------
   i_participant : int
       Identifier for the participant
   first_name : str
       First name (given name) of the participant
   last_name : str
       Last name (surname) of the participant
   age : float
       Age of the participant, in years
   height : float
       Height of the participant, in meters
   weight : float
       Weight of the participant, in kg

   Returns
   -------
   str
       A human-readable string based on the provided information.

   """
    info = (
    "=============\n"
    f"Participant {participant}: {firstname} {lastname}\n"
    f"{age} years old\n"
    f"Height: {height} m\n"
    f"Weight: {weight} kg\n"
    f"BMI: {calculate_bmi(height, weight):.2f}\n"
    "============="
)
    return info
print(format_info(1, "Catherina", "Smith", 20, 1.5, 50.2))
# %%
#Exercise 4

def calculate_speed(firstgate, secondgate, distance=50):
    """
    Calulate the average velocity of the sprinter across a certain distance.

    Parameters
    ----------
    firstgate : float
        The time, in seconds, that the sprinter crossed the first gate.
    secondgate : float
        The time, in seconds, that the sprinter crossed the second gate.
    distance : int, optional
        Measured in meters the sprinter traveled. The default is 50.

    Returns
    -------
    float
        Velocity of the sprinter, measured in m*s**-1 or m/s
    """
    return (distance/(secondgate-firstgate))
print(calculate_speed(1.3, 6.7))
print(calculate_speed(1.3, 6.7, distance=75))















