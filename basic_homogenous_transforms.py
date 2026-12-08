#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Jun  4 14:03:22 2026

@author: sadeknabil
"""

#%%
#Exercise 1

import numpy as np

angle = np.radians(50)

x_axis = [np.cos(angle), -np.sin(angle), 0]
y_axis = [np.sin(angle), np.cos(angle), 0]
z_axis = [0, 0, 1]
position = [0.34, 0.371, 0]

global_t_transform = np.array([
    [x_axis[0], x_axis[1], x_axis[2], position[0]],
    [y_axis[0], y_axis[1], y_axis[2], position[1]],
    [z_axis[0], z_axis[1], z_axis[2], position[2]],
    [   0,          0,          0,          1]
    ])

global_t_transform
#%%
#Exercise 2

import kineticstoolkit.lab as ktk

ktk.geometry.create_point_series(
    [[3,4,5],
    [4,5,5],
    [5,6,5],
    [6,7,5],
    [7,8,5]]
    )
#%%
#Exercise 3

ktk.geometry.create_vector_series(
    [[1,2,0]]
    )
#%%
#Exercise 4
import kineticstoolkit.lab as ktk

frame = ktk.geometry.create_transform_series(
    angles=[[0],[15],[25]], seq="z", degrees=True, positions=[[0.34,0.371,0]]
    )

frame
#%%
#Exercise 5a
import kineticstoolkit.lab as ktk

point = [[1,2,0,1]]
rotated_point = ktk.geometry.rotate(
    point, angles=[20], degrees=True, seq="z"
        )
final_point = ktk.geometry.translate(rotated_point, translations = [[-1,0,0]])

final_point
#%%
#Exercise 5b
import kineticstoolkit.lab as ktk
import numpy as np

transform = ktk.geometry.create_transform_series(
    angles=[20], seq="z", positions=[[-1,0,0]], degrees=True
    )

p = np.array([[1,2,0,1]])

final_transform = ktk.geometry.matmul(transform, p)

final_transform
#%%
#Exercise 6a

import kineticstoolkit.lab as ktk
import numpy as np

trajectory = np.array(
   [
    [3.0, 4.0, 5.0, 1.0],
    [4.0, 5.0, 5.0, 1.0],
    [5.0, 6.0, 5.0, 1.0],
    [6.0, 7.0, 5.0, 1.0],
    [7.0, 8.0, 5.0, 1.0]
   ]
 )

transform = ktk.geometry.create_transform_series(
            angles=[20], degrees=True, seq="z", positions=[[-1.0, 0.0, 0.0]]
    )

final_trajectory = ktk.geometry.matmul(transform, trajectory)

final_trajectory
#%%
#Exercise 6b

import kineticstoolkit.lab as ktk
import numpy as np

trajectory = np.array([
    [3.0, 4.0, 5.0, 1.0],
    [4.0, 5.0, 5.0, 1.0],
    [5.0, 6.0, 5.0, 1.0],
    [6.0, 7.0, 5.0, 1.0],
    [7.0, 8.0, 5.0, 1.0]
    ])

trajectory_rotated = ktk.geometry.rotate(
    trajectory, angles=[20], seq="z", degrees=True,
            )

final_trajectory = ktk.geometry.translate(trajectory_rotated, translations=[[-1,0,0]])

final_trajectory
#%%
#Exercise 7a

import kineticstoolkit.lab as ktk
import numpy as np

T = np.array([[0, -0.5, 0, 1]])

transform = ktk.geometry.create_transform_series(
    angles=[[0], [5], [10], [15]], degrees=True, seq="z"
    )

final_point = ktk.geometry.matmul(transform, T)

final_point
#%%
#Exercise 7b

import kineticstoolkit.lab as ktk
import numpy as np

T = np.array([[0, -0.5, 0, 1]])

T_rotated = ktk.geometry.rotate(
    T, angles=[[0], [5], [10], [15]], degrees=True, seq="z"
    )

final_point = ktk.geometry.translate(T_rotated, translations=[[0,0,0]])

final_point

