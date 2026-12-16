from typing import Iterator, Mapping

from .repository import Commit


def child_index(nodes: Mapping[str, Commit]) -> dict[str, list[str]]:
    """부모 링크를 뒤집어 각 커밋의 자식 목록을 만든다."""
    children = {commit_hash: [] for commit_hash in nodes}
    for commit_hash, node in nodes.items():
        for parent in node.parents:
            children[parent].append(commit_hash)
    return children


def parent_first(nodes: Mapping[str, Commit]) -> list[Commit]:
    """칸(Kahn)의 위상 정렬: 모든 부모가 출력된 커밋만 출력한다.

    DAG가 필요한 이유: A와 B가 서로 부모인 사이클이라면 각각 먼저
    출력되어야 하므로 선후 순서를 정할 수 없다. 남은 부모 수가 0인
    후보가 없게 되어 출력 개수 불일치로 cycle detected 오류를 낸다.
    현재 매 호출에 자식 색인을 다시 만들며 시간·공간은 O(V+E)이다.
    대규모 입력에는 증분 자식 색인이나 버전별 캐시를 검토할 수 있지만
    전체 탐색·출력 비용과 현재 제품 구현은 그대로 유지한다.
    """
    remaining = {commit_hash: len(node.parents) for commit_hash, node in nodes.items()}
    children = child_index(nodes)
    queue = [commit_hash for commit_hash, count in remaining.items() if count == 0]
    result = []
    # 리스트에 추가되는 노드를 순서대로 처리하여 부모가 먼저 출력된다.
    for commit_hash in queue:
        result.append(nodes[commit_hash])
        for child in children[commit_hash]:
            remaining[child] -= 1
            if remaining[child] == 0:
                queue.append(child)
    if len(result) != len(nodes):
        raise ValueError('cycle detected')
    return result


def neighbors(nodes: Mapping[str, Commit], children: Mapping[str, list[str]],
              commit_hash: str) -> Iterator[str]:
    """PATH에서 부모와 자식 연결을 모두 탐색 가능한 이웃으로 해석한다."""
    yield from nodes[commit_hash].parents
    yield from children[commit_hash]


def shortest_path(nodes: Mapping[str, Commit], start: str, end: str) -> str | None:
    """간선 수가 최소인 경로 중 화살표 연결 문자열의 사전순 최소값을 반환한다.

    연결되지 않으면 None이다. 커밋 ID에는 화살표 구분자가 없어야 한다.
    """
    if start not in nodes or end not in nodes:
        raise KeyError(start if start not in nodes else end)
    if start == end:
        return start

    # 도착점에서 너비 우선 탐색(BFS)으로 최소 거리를 계산한다.
    children = child_index(nodes)
    distance = {end: 0}
    queue = [end]
    for current in queue:
        if current == start:
            break
        for neighbor in neighbors(nodes, children, current):
            if neighbor not in distance:
                distance[neighbor] = distance[current] + 1
                queue.append(neighbor)
    if start not in distance:
        return None

    # 거리가 1씩 줄어드는 이웃만 선택하면 최단 경로가 된다.
    # ID 접두사가 겹칠 수 있어 구분자까지 포함해 사전순으로 비교한다.
    path = [start]
    while distance[path[-1]] > 1:
        current = path[-1]
        path.append(min(
            (neighbor for neighbor in neighbors(nodes, children, current)
             if distance.get(neighbor) == distance[current] - 1),
            key=lambda neighbor: neighbor + '->',
        ))
    path.append(end)
    return '->'.join(path)


def ancestors(nodes: Mapping[str, Commit], start: str) -> list[str]:
    """부모 링크만 스택으로 탐색하며 시작 노드와 중복 조상은 제외한다."""
    seen = {start}
    stack = [start]
    result = []
    while stack:
        for parent in nodes[stack.pop()].parents:
            if parent not in seen:
                seen.add(parent)
                result.append(parent)
                stack.append(parent)
    return result
