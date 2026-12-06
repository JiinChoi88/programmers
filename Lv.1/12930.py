def solution(s):
    
    s_list = list(s)
    size = len(s_list)
    count = 0
    
    for i in range(0,size,1):
        if s_list[i] == " ":
            count = 1
            
        if count%2 == 0:
            s_list[i] = s_list[i].upper()
            count += 1
        else:
            s_list[i]= s_list[i].lower()
            count += 1
    
    answer = ''.join(s_list)
    return answer