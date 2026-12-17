"""커밋 그래프의 부모 우선 정렬과 경로·조상 탐색을 제공한다."""

from typing import Iterator, Mapping

from .repository import Commit


def child_index(nodes: Mapping[str, Commit]) -> dict[str, list[str]]:
    """부모 링크를 뒤집어 각 커밋의 자식 목록을 만든다."""
    # 커밋 ID별 빈 자식 목록을 만든다. 저장된 Commit에는 부모 ID만 있다.
    # 예: B의 부모가 A라면 A의 자식 목록에 B를 추가한다.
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
    # 남은 부모 수: 아직 출력되지 않은 부모가 몇 개인지 기록한다.
    # 예: A -> B -> C (부모에서 자식 방향)이면 A=0, B=1, C=1로 시작한다.
    remaining = {
        commit_hash: len(node.parents) for commit_hash, node in nodes.items()
    }
    children = child_index(nodes)
    # 부모가 0개인 커밋부터 대기 목록(Queue)에 넣으면 부모 우선 순서를 만들 수 있다.
    queue = [
        commit_hash for commit_hash, count in remaining.items() if count == 0
    ]
    result = []
    # 리스트에 추가되는 노드를 순서대로 처리하여 부모가 먼저 출력된다.
    for commit_hash in queue:
        # 대기 목록의 커밋을 출력한 것으로 표시한다.
        result.append(nodes[commit_hash])
        for child in children[commit_hash]:
            # 부모 하나의 출력이 끝났으므로 그 자식의 남은 부모 수를 감소시킨다.
            remaining[child] -= 1
            # 모든 부모가 출력되었을 때만 자식 커밋을 대기 목록에 추가한다.
            if remaining[child] == 0:
                queue.append(child)
    # 모든 커밋을 처리하지 못했다면 순환 연결(Cycle)이 있어 선후 순서를 정할 수 없다.
    if len(result) != len(nodes):
        raise ValueError('cycle detected')
    return result


def neighbors(
    nodes: Mapping[str, Commit],
    children: Mapping[str, list[str]],
    commit_hash: str,
) -> Iterator[str]:
    """PATH에서 부모와 자식 연결을 모두 탐색 가능한 이웃으로 해석한다."""
    # yield from은 목록을 한 항목씩 전달한다. PATH는 부모/자식을 모두 이웃으로 본다.
    # 이 때문에 같은 부모를 가진 서로 다른 브랜치 사이도 경로를 찾을 수 있다.
    yield from nodes[commit_hash].parents
    yield from children[commit_hash]


def shortest_path(
    nodes: Mapping[str, Commit], start: str, end: str
) -> str | None:
    """간선 수가 최소인 경로 중 화살표 연결 문자열의 사전순 최소값을 반환한다.

    연결되지 않으면 None이다. 커밋 ID에는 화살표 구분자가 없어야 한다.
    """
    # 출발·도착 ID가 실제로 있는지 확인하고, 같은 ID라면 이동 횟수가 0이다.
    if start not in nodes or end not in nodes:
        raise KeyError(start if start not in nodes else end)
    if start == end:
        return start

    children = child_index(nodes)
    distance = _distances_to_end(nodes, children, start, end)
    if start not in distance:
        return None
    return _restore_path(nodes, children, distance, start, end)


def _distances_to_end(
    nodes: Mapping[str, Commit],
    children: Mapping[str, list[str]],
    start: str,
    end: str,
) -> dict[str, int]:
    """도착점에서 너비 우선 탐색으로 출발점까지의 거리를 계산한다.

    출발점까지 도달하면 탐색을 멈춘다. 연결되지 않으면 출발점은
    반환된 거리 사전에 없다.
    """
    # BFS는 가까운 이웃부터 방문하며 모든 간선의 비용은 1이다.
    distance = {end: 0}
    queue = [end]
    # 리스트 끝에 이웃을 추가해 발견 순서대로 처리한다.
    for current in queue:
        if current == start:
            break
        for neighbor in neighbors(nodes, children, current):
            # 거리 사전을 방문 기록으로 사용해 중복 방문을 막는다.
            if neighbor not in distance:
                distance[neighbor] = distance[current] + 1
                queue.append(neighbor)
    return distance


def _restore_path(
    nodes: Mapping[str, Commit],
    children: Mapping[str, list[str]],
    distance: Mapping[str, int],
    start: str,
    end: str,
) -> str:
    """거리 감소 후보 중 화살표 문자열 사전순으로 경로를 복원한다."""
    # 거리가 1씩 줄어드는 이웃만 선택하면 최단 경로가 된다.
    # ID 접두사가 겹칠 수 있어 구분자까지 포함해 사전순으로 비교한다.
    # 출발점부터 도착점까지 남은 거리가 1씩 줄어드는 방향으로 경로를 복원한다.
    # 같은 길이의 경로가 여럿이면 전체 화살표 문자열의 사전순이 앞선 경로를 선택한다.
    path = [start]
    while distance[path[-1]] > 1:
        current = path[-1]
        # min은 최단 거리를 유지하는 후보 이웃 중 사전순으로 앞선 ID를 선택한다.
        candidates = (
            neighbor for neighbor in neighbors(nodes, children, current)
            if distance.get(neighbor) == distance[current] - 1
        )
        path.append(min(candidates, key=lambda neighbor: neighbor + '->'))
    path.append(end)
    # 예: 커밋 ID 세 개를 c000003->c000001->c000002로 연결한다.
    return '->'.join(path)


def ancestors(nodes: Mapping[str, Commit], start: str) -> list[str]:
    """부모 링크만 스택으로 탐색하며 시작 노드와 중복 조상은 제외한다."""
    # ANCESTORS는 PATH와 달리 부모 방향만 따라가는 깊이 우선 탐색(DFS)이다.
    # 시작 ID는 미리 방문 처리해 조상 결과에서 제외한다.
    seen = {start}
    # 스택(Stack)은 나중에 넣은 항목을 먼저 꺼내는 후입선출(LIFO) 구조이다.
    stack = [start]
    result = []
    while stack:
        # 스택의 마지막 커밋을 꺼내 부모들을 검사한다.
        for parent in nodes[stack.pop()].parents:
            # 여러 경로에서 같은 조상을 만나도 한 번만 기록하고 탐색한다.
            if parent not in seen:
                seen.add(parent)
                result.append(parent)
                stack.append(parent)
    return result
