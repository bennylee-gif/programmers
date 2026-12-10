# 프로그래머스 Lv.0 짝수의 합
# https://school.programmers.co.kr/learn/courses/30/lessons/120831
# 정수 n이 주어질 때, n 이하의 짝수를 모두 더한 값을 return


def solution(n):
    return sum(range(2, n + 1, 2))


if __name__ == "__main__":
    # 문제의 입출력 예
    assert solution(10) == 30
    assert solution(4) == 6
    print("테스트 통과")
