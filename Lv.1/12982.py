def solution(d, budget):
    answer = 0
    
    size = len(d)
    count = 0
    while (size >= 0)and(len(d)>0):
        min_number = min(d)
        if budget - min_number >= 0:
            budget -= min_number
            d.remove(min_number)
            count += 1
        size -= 1
    answer = count
    return answer