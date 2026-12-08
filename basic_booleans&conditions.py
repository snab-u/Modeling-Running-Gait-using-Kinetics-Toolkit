#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon May 11 21:28:29 2026

@author: sadeknabil
"""

def compare_speed(time1, time2, time3, distance12, distance23):
    """
    Check if an athlete accelerated or decelerated based on timing gates.

    Parameters
    ----------
    time1, time2, time3 : float
        Time at which the athlete passed through timing gate 1, 2, 3,
        in seconds.
    distance12, distance23 : float
        Distance between timing gates 1 and 2; and between timing gates
        2 and 3.

    Returns
    -------
    str
        Returns "accelerated", "decelerated", or "kept constant" according
        to the calculation.

    """
    if distance12/(time2-time1) == distance23/(time3-time2):
        return("kept constant")
    
    elif distance12/(time2-time1) < distance23/(time3-time2):
        return("accelerated")
        
    else:
        return("decelerated")
        
# Test the function:
print(compare_speed(1.0, 2.0, 3.0, 50, 50))
print(compare_speed(1.0, 2.0, 3.5, 50, 50))
print(compare_speed(1.0, 2.0, 2.5, 50, 50))

#%%

def rolling_dice(dice1, dice2):
    """
    Checks the value of two integers and prints a response depending on the integers.

    Parameters
    ----------
    dice1 : int
        First dice value.
    dice2 : int
        Second dice value.

    Returns
    -------
    str
        Returns "You got double-six!", "You got one six!", or "You got no six." according to the dice values
    """
    if dice1 == 6 and dice2 == 6:
        return("You got double-six!")
    elif dice1 != 6 and dice2 != 6:
        return ("You got no six.")
    else:
        return("You got one six!")
    
print(rolling_dice(6, 4))
        
        
        
        