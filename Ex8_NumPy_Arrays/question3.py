'''
A smart city monitoring system records the Air Quality Index (AQI) at four monitoring stations
over five consecutive days. The environmental department wants to identify pollution hotspots
and determine when pollution levels cross specified limits.
aqi = np.array([ [85, 92, 110, 95, 105], [120, 135, 128, 140, 132], [65, 70, 75, 68, 72], [155, 160,
148, 170, 165] ])
a) Display the dimensions, shape and size of the AQI data.
b) Extract the AQI readings of the second monitoring station and the readings recorded on the
fourth day across all stations.
c) Identify all AQI readings greater than 150.
d) Identify the row and column positions of all readings greater than 150.
e) Display the complete records of monitoring stations where at least one day's AQI reading
exceeded 150.
f) Identify the monitoring station with the maximum individual AQI reading and display its
complete five-day record.
g) Count the number of days on which each monitoring station recorded an AQI greater than 100.
'''

import numpy as np
aqi = np.array([
    [85, 92, 110, 95, 105],
    [120, 135, 128, 140, 132],
    [65, 70, 75, 68, 72],
    [155, 160, 148, 170, 165]
])
above_limit = aqi > 150



station_maxima = aqi.max(axis=1)
station_index = station_maxima.argmax()
print("Dimensions:", aqi.ndim)
print("Shape:", aqi.shape)
print("Size:", aqi.size)
print("Station 2 readings:", aqi[1, :])
print("Day 4 readings:", aqi[:, 3])
print("Readings above 150:", aqi[above_limit])
print("Row and column positions:", np.argwhere(above_limit))
print("Stations with a reading above 150:")
print(aqi[above_limit.any(axis=1)])
print("Station with the maximum reading (index):", station_index)
print("Its five-day record:", aqi[station_index])
print("Days above 100 by station:", (aqi > 100).sum(axis=1))
