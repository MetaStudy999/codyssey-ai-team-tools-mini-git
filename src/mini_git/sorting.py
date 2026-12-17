"""표준 정렬 함수 대신 직접 구현한 안정 병합 정렬을 제공한다."""

from typing import Any, Callable, Sequence, TypeVar

# 타입 변수(TypeVar)는 함수가 커밋, 숫자 등 여러 종류의 항목을 받을 수 있게 한다.
T = TypeVar("T")


def merge_sort(items: Sequence[T], key: Callable[[T], Any]) -> list[T]:
    """병합 정렬(Merge Sort): key 기준의 안정 정렬 결과를 새 목록으로 반환한다.

    평균·최악 시간 O(n log n), 보조 공간 O(n). 원본은 변경하지 않는다.
    key는 서로 <= 비교할 수 있는 값(예: 날짜, 이름)을 반환해야 한다.
    """
    # 분할 정복(Divide and Conquer): 원소가 0개 또는 1개면 이미 정렬된 상태이다.
    # 재귀 호출을 끝내는 조건이며 list()로 새 목록을 반환한다.
    if len(items) <= 1:
        return list(items)
    # 목록을 두 부분으로 나누어 각각 정렬한 뒤 하나로 병합한다.
    # //는 정수 나눗셈이다. 예: 5 // 2 = 2이므로 왼쪽 2개, 오른쪽 3개가 된다.
    middle = len(items) // 2
    # 재귀(Recursion): 같은 함수를 호출해 양쪽의 더 작은 목록을 정렬한다.
    left = merge_sort(items[:middle], key)
    right = merge_sort(items[middle:], key)
    result = []
    # i는 왼쪽 목록에서 읽을 위치, j는 오른쪽 목록에서 읽을 위치이다.
    i = j = 0
    # 두 목록에 아직 읽을 데이터가 있다면 맨 앞의 비교 값(key)을 비교한다.
    # 더 작은 값을 결과에 넣고 그쪽 위치만 한 칸 이동한다.
    while i < len(left) and j < len(right):
        # 동률이면 왼쪽을 먼저 선택하여 기존 순서를 보존한다.
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    # 한쪽 목록을 다 읽었으면 반대편에 남은 항목은 이미 정렬되어 있다.
    # 예: [1, 4]와 [2, 3]을 합치면 [1, 2, 3] 뒤에 남은 4를 붙인다.
    return result + left[i:] + right[j:]
