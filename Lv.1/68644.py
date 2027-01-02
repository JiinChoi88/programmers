def solution(numbers):
    answer = []
    size1 = len(numbers)
    
    for i in range(0,size1,1):
        for k in range(0,size1,1):
            if i == k:
                continue
            if numbers[i]+numbers[k] in answer:
                continue
            else:
                answer.append(numbers[i]+numbers[k])
    
    answer.sort()
    return answer