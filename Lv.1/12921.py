def solution(n):
    if n == 2:
        return 1
    answer = 1                      # 2는 미리 셈
    for i in range(3, n + 1, 2):    # 홀수만 확인
        is_prime = True
        k = 3                       # i마다 k를 3부터 다시 시작
        while k * k <= i:           # √i까지만 나눠보기
            if i % k == 0:
                is_prime = False
                break
            k += 2
        if is_prime:
            answer += 1
    return answer