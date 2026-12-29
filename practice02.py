import statistics 


ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
ages.sort() #sort the ages
min_age = min(ages) #find the minimum age
max_age = max(ages) #find the maximum age
median_age = statistics.median(ages) #find the middle value
avg_age = sum(ages) / len(ages) #find the average
range_age = max(ages) - min(ages) #find the range
print(ages) 
print("The minimum age is:" , min_age) 
print("The maximum age is:" , max_age) 
print(median_age)
print(avg_age)
print(range_age) 

#Compare the value of (min - average) and (max - average), use abs() method
value1 = abs(min_age - avg_age)
value2 = abs(max_age - avg_age)
if value1 > value2:
    print("Min is further from average than Max.")
elif value1 < value2:
    print("Max is further from average than Min.")
elif value1 == value2:
    print("Min and Max is on the same distance from average.")

