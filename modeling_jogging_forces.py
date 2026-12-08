#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Jun 16 17:05:28 2026

@author: sadeknabil
"""

import kineticstoolkit.lab as ktk
import numpy as np
import opensim as osim
import matplotlib.pyplot as plt
import pandas as pd
import Path

#%% Velocity and Acceleration graphs


positions = ktk.TimeSeries()
positions.time = np.arange(0, 10, 0.1)
positions.data["Negative Sinus"] = np.sin(positions.time)
 
acceleration = ktk.TimeSeries()
acceleration.time = np.arange(0, 10, 0.1)
acceleration.data["Sinus"] = -np.sin(acceleration.time)

velocity = ktk.TimeSeries()
velocity.time = np.arange(0, 10, 0.1)
velocity.data["Cosinus"] = np.cos(velocity.time)

plt.subplot(1, 3, 1)
positions.plot("Negative Sinus")

plt.subplot(1, 3, 2)
acceleration.plot("Sinus")

plt.subplot(1, 3, 3)
velocity.plot(["Cosinus"])

plt.tight_layout()

#%% Extracting Marker and Positional data of the joints

#Loading the OpenSim model
model_path = Path("path/to/your/opensim/folder")
model = osim.Model( Path / "OpenSim/4.5/Models/Gait2392_Simbody/gait2392_aligned_markers.osim")

state = model.initSystem() 

def get_joint_coords(joint, side):
    """
    gets the joint coords of a any joint in the OSIM model by retreiving the parent frame and joint set

    Parameters
    ----------
    joint : str
        The name of the joint (e.g. "knee")
    side : str
        The side (e.g. "r" for right, "l" for left)
    Returns
    -------
    A generated array representing the coordinates of the joint
    """
    
    joint_name = f"{joint}_{side}"
    
    extracted_joint = model.getJointSet().get(joint_name) # retreiving the joint set from the model
    
    child_frame = extracted_joint.get_frames(1)
    
    joint_positions = child_frame.getTransformInGround(state).p() # retreiving the transform frame
    
    return np.array([joint_positions.get(0), joint_positions.get(1), joint_positions.get(2)])


get_joint_coords("knee", "r")
get_joint_coords("knee", "l")

get_joint_coords("hip", "r")
get_joint_coords("hip", "l")

get_joint_coords("ankle", "r")
get_joint_coords("ankle", "l")

get_joint_coords("mtp", "r")
get_joint_coords("mtp", "l")

get_joint_coords("subtalar", "r")
get_joint_coords("subtalar", "l")

#Right Knee

joint_set = model.getJointSet()
knee_joint = joint_set.get("knee_r")

parent_frame_knee = knee_joint.getParentFrame()
frame_transform_knee = parent_frame_knee.getTransformInGround(state) 

translation = frame_transform_knee.p()
knee_x = translation.get(0)
knee_y = translation.get(1)
knee_z = translation.get(2)

n_frames = len(positions.time)

#Translations of the Rknee
translation_input = np.zeros((n_frames, 3))
translation_input[:, 0] = knee_x
translation_input[:, 1] = knee_y
translation_input[:, 2] = knee_z

#Right Ankle
ankle_joint  = joint_set.get("ankle_r")

parent_frame_ankle = ankle_joint.getParentFrame()
frame_transform_ankle = parent_frame_ankle.getTransformInGround(state)

translation = frame_transform_ankle.p()
ankle_x = translation.get(0)
ankle_y = translation.get(1)
ankle_z = translation.get(2)

#Translations of the Rankle
translation_input = np.zeros((n_frames, 3))
translation_input[:, 0] = ankle_x
translation_input[:, 1] = ankle_y
translation_input[:, 2] = ankle_z

#Right Hip
hip_joint = joint_set.get("hip_r")

parent_frame = hip_joint.getParentFrame()
frame_transform_hip = parent_frame.getTransformInGround(state)

translation = frame_transform_hip.p()
hip_x = translation.get(0)
hip_y = translation.get(1)
hip_z = translation.get(2)

#Translations of the Rhip
translation_input = np.zeros((n_frames, 3))
translation_input[:, 0] = hip_x
translation_input[:, 1] = hip_y
translation_input[:, 2] = hip_z

#Right subtalar

subtalar_joint = joint_set.get("subtalar_r")

parent_frame_subtalar = subtalar_joint.getParentFrame()
frame_transform_subtalar = parent_frame_subtalar.getTransformInGround(state)

translation = frame_transform_subtalar.p()
subtalar_x = translation.get(0)
subtalar_y = translation.get(1)
subtalar_z = translation.get(2)

#Translations of the Rsubtalar
translation_input = np.zeros((n_frames, 3))
translation_input[:, 0] = subtalar_x
translation_input[:, 1] = subtalar_y
translation_input[:, 2] = subtalar_z

#Right mtp

mtp_joint = joint_set.get("mtp_r")

parent_frame_mtp = mtp_joint.getParentFrame()
frame_transform_mtp = parent_frame_mtp.getTransformInGround(state)

translation = frame_transform_mtp.p()
mtp_x = translation.get(0)
mtp_y = translation.get(1)
mtp_z = translation.get(2)


#Translations of the Rmtp
translation_input = np.zeros((n_frames, 3))
translation_input[:, 0] = mtp_x
translation_input[:, 1] = mtp_y
translation_input[:, 2] = mtp_z

#Left knee
joint_set = model.getJointSet()
knee_joint = joint_set.get("knee_l")

parent_frame_knee = knee_joint.getParentFrame()
frame_transform_knee = parent_frame_knee.getTransformInGround(state) 

translation = frame_transform_knee.p()
knee_x = translation.get(0)
knee_y = translation.get(1)
knee_z = translation.get(2)

#Translations of the Lknee
translation_input = np.zeros((n_frames, 3))
translation_input[:, 0] = knee_x
translation_input[:, 1] = knee_y
translation_input[:, 2] = knee_z

modified_translation = translation_input.copy()
modified_translation[:, 1] = modified_translation[:, 1] - 0.4

#Left Ankle
ankle_joint  = joint_set.get("ankle_l")

parent_frame_ankle = ankle_joint.getParentFrame()
frame_transform_ankle = parent_frame_ankle.getTransformInGround(state)

translation = frame_transform_ankle.p()
ankle_x = translation.get(0)
ankle_y = translation.get(1)
ankle_z = translation.get(2)

#Translations of the Lankle
translation_input = np.zeros((n_frames, 3))
translation_input[:, 0] = ankle_x
translation_input[:, 1] = ankle_y
translation_input[:, 2] = ankle_z

#Left Hip
hip_joint = joint_set.get("hip_l")

parent_frame = hip_joint.getParentFrame()
frame_transform_hip = parent_frame.getTransformInGround(state)

translation = frame_transform_hip.p()
hip_x = translation.get(0)
hip_y = translation.get(1)
hip_z = translation.get(2)

#Translations of the Lhip
translation_input = np.zeros((n_frames, 3))
translation_input[:, 0] = hip_x
translation_input[:, 1] = hip_y
translation_input[:, 2] = hip_z

#Left subtalar

subtalar_joint = joint_set.get("subtalar_l")

parent_frame_subtalar = subtalar_joint.getParentFrame()
frame_transform_subtalar = parent_frame_subtalar.getTransformInGround(state)

translation = frame_transform_subtalar.p()
subtalar_x = translation.get(0)
subtalar_y = translation.get(1)
subtalar_z = translation.get(2)

#Translations of the Lsubtalar
translation_input = np.zeros((n_frames, 3))
translation_input[:, 0] = subtalar_x
translation_input[:, 1] = subtalar_y
translation_input[:, 2] = subtalar_z

#Left mtp

mtp_joint = joint_set.get("mtp_l")

parent_frame_mtp = mtp_joint.getParentFrame()
frame_transform_mtp = parent_frame_mtp.getTransformInGround(state)

translation = frame_transform_mtp.p()
mtp_x = translation.get(0)
mtp_y = translation.get(1)
mtp_z = translation.get(2)

#Translations of the Lmtp
translation_input = np.zeros((n_frames, 3))
translation_input[:, 0] = mtp_x
translation_input[:, 1] = mtp_y
translation_input[:, 2] = mtp_z

#%%Generating movement using a fourier transform (prediction model)

import numpy as np

frames = np.arange(100)
t_normalized = (frames / 100) * (2 * np.pi)

#Fourier coefficients
angle_fourier = {
    "hip":   {"bias": 10.0,  "coef": [15.0, 5.0,   2.0, -1.0,  0.5, -0.2]},  # Shifting around a 10° forward tilt
    "knee":  {"bias": 25.0,  "coef": [25.0, 15.0,  5.0,  2.0, -2.0,  1.0]}, # Bending up to 45°-60°
    "ankle": {"bias": -5.0,  "coef": [5.0,  2.0,   -3.0, -2.0,  1.0,  0.8]}   # Subtle ankle flexing
}



def joint_movement(joint, phase_shift):
    """
    Takes the joint angle, applies a multi harmonic fourier series, and returns a 100x3 matrix of joint movement.

    Parameters
    ----------
    joint : str
        The name of the joint
    phase_shift: int
        The shift, unique to each joint
    Returns
    -------
    A generated array representing the movement of the joint
    """

    t = -t_normalized + phase_shift
    c = angle_fourier[joint]["coef"]
    bias = angle_fourier[joint]["bias"]
    
    wave = (
        c[0]*np.cos(t)   + c[1]*np.sin(t) +    # 1st Harmonic
        c[2]*np.cos(2*t) + c[3]*np.sin(2*t) +  # 2nd Harmonic
        c[4]*np.cos(3*t) + c[5]*np.sin(3*t)    # 3rd Harmonic
    )
    
    return bias + wave

left_leg_shift = np.pi

# Generate Right Leg Angles
hip_r   = joint_movement("hip",   0)
knee_r  = joint_movement("knee",  0)
ankle_r = joint_movement("ankle", 0)

# Generate Left Leg Angles
hip_l   = joint_movement("hip", phase_shift=np.pi)
knee_l  = joint_movement("knee", phase_shift=np.pi)
ankle_l = joint_movement("ankle", phase_shift=np.pi)


# Converting the right and left leg's angular data to a .mot file for OpenSim's Inverse Dynamics tool

import pandas as pd

left_raw_hip       = hip_l
left_raw_knee      = knee_l
left_raw_ankle     = ankle_l

right_raw_hip       = hip_r
right_raw_knee      = knee_r
right_raw_ankle     = ankle_r

time_array = np.arange(100.0) / 100
    
data = {
    'time': time_array,
    'hip_flexion_r': hip_r,
    'knee_angle_r': -1 * knee_r,
    'ankle_angle_r': ankle_r,
    'hip_flexion_l': hip_l,
    'knee_angle_l': -1 * knee_l,
    'ankle_angle_l': ankle_l,
}
df = pd.DataFrame(data)

output_path = Path("output/folder")
output_filename = Path / "combined_leg_angular_data.mot"

with open(output_filename, 'w') as f:
    f.write("Coordinates\n")
    f.write("version=1\n")
    f.write(f"nRows={len(df)}\n")
    f.write(f"nColumns={len(df.columns)}\n")
    f.write("inDegrees=yes\n\n")
    f.write("endheader\n")
    
    df.to_csv(f, sep='\t', index=False)
    
#%% Converting the right leg's raw coordinates to a .trc file for OpenSim's IK tool


output_filename = 'right_leg_marker_data.trc'


with open(output_filename, 'w') as f:
    f.write("PathFileType\t4\t(X/Y/Z)\tright_leg_marker_data.trc\n")
    f.write("DataRate\tCameraRate\tNumFrames\tNumMarkers\tUnits\tOrigDataRate\tOrigDataStartFrame\tOrigNumFrames\n")
    f.write("100.0\t100.0\t100\t5\tmm\t100.0\t1\t100\n")
    
    f.write("Frame#\tTime\tHip_Marker\t\t\tKnee_Marker\t\t\tAnkle_Marker\t\t\tSubtalar_Marker\t\t\tMTP_marker\t\t\n")
    f.write("\t\tX1\tY1\tZ1\tX2\tY2\tZ2\tX3\tY3\tZ3\tX4\tY4\tZ4\tX5\tY5\tZ5\n\n")
    
    for frame in range(100):
        time = frame / 100.0
        
        row_str = (
            f"{frame+1}\t{time:.3f}\t"
            f"{raw_hip[frame,0]:.4f}\t{raw_hip[frame,1]:.4f}\t{raw_hip[frame,2]:.4f}\t"
            f"{raw_knee[frame,0]:.4f}\t{raw_knee[frame,1]:.4f}\t{raw_knee[frame,2]:.4f}\t"
            f"{raw_ankle[frame,0]:.4f}\t{raw_ankle[frame,1]:.4f}\t{raw_ankle[frame,2]:.4f}\t"
            f"{raw_subtalar[frame,0]:.4f}\t{raw_subtalar[frame,1]:.4f}\t{raw_subtalar[frame,2]:.4f}\t"
            f"{raw_mtp[frame,0]:.4f}\t{raw_mtp[frame,1]:.4f}\t{raw_mtp[frame,2]:.4f}\n"
        )
        f.write(row_str)

        
# Project reflection:
# The first time I ran the inverse dynamics tool, my legs were swinging, but my knee was completely straight. It just looked like a pendulum moving up and down and back. 
# I was struggling to understand why the knee joint wasn’t bending, until I did some digging into my code and found out that my hip and knee joint angle data were switched in the data dictionary I created for the .mot file. 
# After switching the data, I ran the ID tool again and my knee joint started bending! But it wasn’t a good typa bend though, and it was bending upwards instead of downwards which is the opposite of how it should be moving. 
# This was also a pretty simple fix, and I just made the knee angles negative to make it go the opposite direction.
# I ran the ID tool for a THIRD time and found that it worked! My knee, hip, and ankles were bending properly, and the movement finally resembled a walking gait. 
# However, there was still one problem: It looked like it was walking backwards, almost like a moonwalk. To fix this, I made the t_normalized variable (which contains my time array) negative to essential play the movement backwards.
# That leads me to where I am now. It worked, and now I have officially generated a walking gait from my angular data. It took some debugging, but it was worth it. 
# It was actually a whole lot simpler than generating experimental marker data and using the IK tool. Way less error prone, since I’m literally directly telling the joints how to move across a certain time frame.
