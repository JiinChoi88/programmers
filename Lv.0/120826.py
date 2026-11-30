def solution(my_string, letter):
    test = list(my_string)
    result = list(my_string)
    size = len(result)
    
    for i in range(0,size,1):
        if test[i] == letter:
            result.remove(letter)
    
    answer = ''.join(result)
    return answer