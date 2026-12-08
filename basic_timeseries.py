#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon May 25 17:49:27 2026

@author: sadeknabil
"""

import kineticstoolkit.lab as ktk
import numpy as np
import matplotlib.pyplot as plt

#Exercise 1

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

ts = ktk.TimeSeries()
ts.time  = np.arange(0, 1, 0.01) #Create an array of time that matches the number of values in p
ts = ts.add_data("Position", p) #Add data to the TimeSeries
ts = ts.add_info("Position", "Unit", "m") #Add info about how the position, p, is measured

ts.plot() #Plot it
#%%
#Exercise 2

import kineticstoolkit.lab as ktk
import matplotlib.pyplot as plt

ts = ktk.load(ktk.doc.download("kinetics_wheelchair_propulsion_events.ktk.zip"))
ts.plot()

ts.events

print(ts.count_events('recovery'), "occurrences in the event 'recovery'")
print(ts.count_events('push'), "occurrences in the event 'push'")

i = 0
recovery_times = []
push_times = []

for i in range(ts.count_events('recovery')):
    event = ts.get_index_at_event('recovery', occurrence = i)
    recovery_times.append(float(ts.time[event]))
    i += 1
for i in range(ts.count_events('push')):
    event = ts.get_index_at_event('push', occurrence = i)
    push_times.append(float(ts.time[event]))
    i += 1
    
print(recovery_times)
print(push_times)
#%%
#Exercise 3

import kineticstoolkit.lab as ktk

ts = ktk.load(ktk.doc.download("kinetics_wheelchair_propulsion_events.ktk.zip"))
ts.plot()

print(ts.data.keys())

peak_Mz = []

i = 0
recovery_indexes = []
push_indexes = []

for i in range(ts.count_events('recovery')):
    event = ts.get_index_at_event('recovery', occurrence = i)
    recovery_indexes.append(event)
    i += 1
for i in range(ts.count_events('push')):
    event = ts.get_index_at_event('push', occurrence = i)
    push_indexes.append(event)
    i += 1

print(recovery_indexes)
print(push_indexes)

for push_start, recovery_start in zip(push_indexes, recovery_indexes):
    push_phase = ts.get_ts_between_indexes(push_start, recovery_start)
    
    data_between = push_phase.data['Moments'][:, 2]
    peak_moment = float(np.max(data_between))
    peak_Mz.append(peak_moment)

peak_Mz.pop(4)
peak_Mz.pop(3)
print(peak_Mz)
#%%
#Exercise 4

import kineticstoolkit.lab as ktk
import numpy as np

filename = ktk.doc.download("emg_biceps_brachii.ktk.zip")
emg = ktk.load(filename)

envelope = ktk.filters.butter(emg, btype="bandpass", fc=[20, 500])
envelope.data["BicepsBrachiiR"] = np.abs(envelope.data["BicepsBrachiiR"])
envelope = ktk.filters.butter(envelope, fc=10)

envelope = envelope.rename_data("BicepsBrachiiR", "Envelope")
emg = emg.merge(envelope)
emg.plot()