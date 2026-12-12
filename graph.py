def child_index(nodes):
    """Reverse the shared commit-to-parent links for log and path traversal."""
    children = {commit_hash: [] for commit_hash in nodes}
    for commit_hash, node in nodes.items():
        for parent in node.parents:
            children[parent].append(commit_hash)
    return children


def parent_first(nodes):
    """Emit each node after all its parents using Kahn's topological traversal."""
    remaining = {commit_hash: len(node.parents) for commit_hash, node in nodes.items()}
    children = child_index(nodes)
    queue = [commit_hash for commit_hash, count in remaining.items() if count == 0]
    result = []
    for commit_hash in queue:
        result.append(nodes[commit_hash])
        for child in children[commit_hash]:
            remaining[child] -= 1
            if remaining[child] == 0:
                queue.append(child)
    if len(result) != len(nodes):
        raise ValueError('cycle detected')
    return result


def neighbors(nodes, children, commit_hash):
    """Treat parent and child links as undirected neighbors."""
    yield from nodes[commit_hash].parents
    yield from children[commit_hash]


def shortest_path(nodes, start, end):
    """Return the least arrow-joined shortest path, or None if disconnected.

    Commit IDs cannot contain the arrow delimiter.
    """
    if start not in nodes or end not in nodes:
        raise KeyError(start if start not in nodes else end)
    if start == end:
        return start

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

    # Every distance-decreasing step gives a shortest suffix. Include the
    # delimiter when comparing next IDs, since one ID may prefix another.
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


def ancestors(nodes, start):
    """Follow parent links iteratively, excluding start and duplicate ancestors."""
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
