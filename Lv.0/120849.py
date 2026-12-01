def solution(my_string):
    answer = []
    test = list(my_string)
    size = len(test)
    
    for i in range(0,size,1):
        if test[i] == "a":
            continue
        elif test[i] == "i":
            continue
        elif test[i] == "o":
            continue
        elif test[i] == "e":
            continue
        elif test[i] == "u":
            continue
        else:
            answer.append(test[i])
        
    answer_2 = ''.join(answer)
    return answer_2