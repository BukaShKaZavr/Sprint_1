time = '1h 45m,360s,25m,30m 120s,2h 60s'

sum_minutes = 0
list_time = time.split(',')

for i in list_time:
    split_time = i.split(' ')
    for j in split_time:
        if 'h' in j:
            sum_minutes += int(j.replace('h','')) * 60
        elif 'm' in j:
            sum_minutes += int(j.replace('m',''))
        elif 's' in j:
            sum_minutes += int(j.replace('s','')) // 60

print(f'Общее количество минут - {sum_minutes}')