def solution(n, m):
    answer = []
    result1 = 1
    result2 = 1
    
    if m<n:
        c = m
        m = n
        n = c
    
    for i in range(n,1,-1):
        if (m%i==0)and(n%i == 0):
            result1 = i
            break
    if m%n == 0:
        result1 = n
        
        
        
    left = 1
    right = 1
    while n*left != m*right:
        if n*left < m*right:
            left+=1
        else:
            right+=1
        
    result2 = n*left
    answer.append(result1)
    answer.append(result2)
        
    return answer