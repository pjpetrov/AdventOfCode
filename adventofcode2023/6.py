
'''
Time:      7  15   30
Distance:  9  40  200

Time:        47     84     74     67
Distance:   207   1394   1209   1014'''

times = [71530]
distances = [940200]

times = [47847467]
distances = [207139412091014]



result = 1
for race in range(len(times)):
    time = times[race]
    distance = distances[race]
    
    min_boost = int(distance / time)
    for boost in range(min_boost, time):
        travel_time = time - boost
        run_distance = boost * travel_time
        print(boost, travel_time, run_distance)
        if run_distance > distance:
            min_boost = boost
            break

    print(min_boost)

    max_boost = None
    for boost in reversed(range(min_boost, time)):
        travel_time = time - boost
        run_distance = boost * travel_time
        if run_distance > distance:
            max_boost = boost
            break

            #print(boost)
            #win += 1
    print(max_boost)

    print(max_boost - min_boost + 1)
    #print(time, distance, win)
    #result *= win

print(result)
