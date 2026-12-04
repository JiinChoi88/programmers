def solution(s):
    answer = True
    s_list = list(s)
    if (len(s_list) == 4 ) or (len(s_list)==6):
        answer = True
    else:
        answer = False
        return answer
    
    for i in range(0,len(s_list),1):
        if not s_list[i].isdigit():
            return False
        
    return answer