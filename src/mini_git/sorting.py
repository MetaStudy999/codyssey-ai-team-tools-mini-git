from typing import Any, Callable, Sequence, TypeVar

T = TypeVar("T")


def merge_sort(items: Sequence[T], key: Callable[[T], Any]) -> list[T]:
    """병합 정렬(Merge Sort): key 기준의 안정 정렬 결과를 새 목록으로 반환한다.

    평균·최악 시간 O(n log n), 보조 공간 O(n). 원본은 변경하지 않는다.
    key는 서로 <= 비교할 수 있는 값(예: 날짜, 이름)을 반환해야 한다.
    """
    if len(items) <= 1:
        return list(items)
    # 목록을 두 부분으로 나누어 각각 정렬한 뒤 하나로 병합한다.
    middle = len(items) // 2
    left = merge_sort(items[:middle], key)
    right = merge_sort(items[middle:], key)
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        # 동률이면 왼쪽을 먼저 선택하여 기존 순서를 보존한다.
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    return result + left[i:] + right[j:]
