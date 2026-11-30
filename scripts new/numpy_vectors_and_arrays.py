import numpy as np 
import ada_c2_labs as lab

aqi_list = lab.fetch_epa('aqi')

aqi_array = np.array(aqi_list)

print(aqi_array.size)
print(aqi_array[:5])
print(np.max(aqi_array))
print(np.min(aqi_array))
print(np.median(aqi_array))
print(np.std(aqi_array))

