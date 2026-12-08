#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Jun  9 17:07:22 2026

@author: sadeknabil
"""
import kineticstoolkit.lab as ktk
import Path
#%% For the C3D_files folder
directory = Path("path/to/your/folder")
filename = directory / "p2_trial33.c3d"
markers = ktk.read_c3d(filename)["Points"]
print(markers)

p = ktk.Player(markers)
p.up = "z"
p.anterior = "-y"

p.interconnections["RArm"] = {"Links": [
    ["RAC", "REP", "RWR"], #Right arm
    ["LAC", "LEP", "LWR"] #Left arm
]}

p.interconnections["RLeg"] = {"Links": [
    ["RASI", "RLEP"],
    ["RLEP", "RMEP"], 
    ["RLEP", "RLML"],
    ["RLML", "RMML"],
    ["RCAL", "RLML", "R5TH", "RCAL"] #Right leg
]}

p.interconnections["LLeg"] = {"Links": [
    ["LASI", "LLEP"],
    ["LLEP", "LMEP"],
    ["LLEP", "LLML"],
    [ "LLML", "LMML"], 
    ["LCAL", "LLML", "L5TH", "LCAL"] #Left leg
]}

p.interconnections["Torso"] = {"Links": [
    ["LAC", "RAC"] #Shoulders
]}
p.interconnections["Pelvic"] = {"Links":[
    ["LASI", "RASI"], #Pelvis
    ["LASI", "LGTR", "SACR"], #Left Hip
    ["RASI", "RGTR", "SACR"] #Right Hip
  ]}

running_skeleton = {
    # Torso & Hips
    'Shoulders': ['LAC', 'RAC'],
    'Pelvis_Front': ['LASI', 'RASI'],
    'Left_Hip_Side': ['LASI', 'LGTR', 'SACR'],
    'Right_Hip_Side': ['RASI', 'RGTR', 'SACR'],
    
    # Left Leg (Connects front hip to outside knee to outside ankle)
    'Left_Thigh': ['LASI', 'LLEP'],
    'Left_Knee_Joint': ['LLEP', 'LMEP'], # Line across the knee joint
    'Left_Shin': ['LLEP', 'LLML'],
    'Left_Ankle_Joint': ['LLML', 'LMML'], # Line across the ankle joint
    'Left_Foot_Base': ['LCAL', 'LLML', 'L5TH', 'LCAL'], # Triangle outline of foot
    
    # Right Leg
    'Right_Thigh': ['RASI', 'RLEP'],
    'Right_Knee_Joint': ['RLEP', 'RMEP'],
    'Right_Shin': ['RLEP', 'RLML'],
    'Right_Ankle_Joint': ['RLML', 'RMML'],
    'Right_Foot_Base': ['RCAL', 'RLML', 'R5TH', 'RCAL'],
    
    # Arms
    'Left_Arm': ['LAC', 'LEP', 'LWR'],
    'Right_Arm': ['RAC', 'REP', 'RWR']
}

