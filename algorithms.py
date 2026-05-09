import heapq


def dijkstra(graph, start, visualizer=None):
    distances = {node: float("inf") for node in graph.nodes()}
    previous = {node: None for node in graph.nodes()}

    distances[start] = 0
    pq = [(0, start)]
    visited = set()

    while pq:
        current_distance, current_node = heapq.heappop(pq)

        if current_node in visited:
            continue

        visited.add(current_node)

        if visualizer:
            visualizer.record_step(
                current=current_node,
                distances=distances,
                previous=previous,
                visited=visited,
                calculation_text=visualizer.tr(
                    "processing_node",
                    node=current_node
                )
            )

        for neighbor in graph.neighbors(current_node):
            weight = graph[current_node][neighbor]["weight"]
            new_distance = current_distance + weight
            old_distance = distances[neighbor]
            old_text = "∞" if old_distance == float("inf") else str(old_distance)

            if new_distance < distances[neighbor]:
                calculation_text = (
                    f"{current_node} → {neighbor}: "
                    f"{current_distance} + {weight} = {new_distance} < {old_text} → "
                    f"{visualizer.tr('update')}"
                )

                distances[neighbor] = new_distance
                previous[neighbor] = current_node
                heapq.heappush(pq, (new_distance, neighbor))
            else:
                calculation_text = (
                    f"{current_node} → {neighbor}: "
                    f"{current_distance} + {weight} = {new_distance} ≥ {old_text} → "
                    f"{visualizer.tr('skip')}"
                )

            if visualizer:
                visualizer.record_step(
                    current=neighbor,
                    distances=distances,
                    previous=previous,
                    visited=visited,
                    calculation_text=calculation_text
                )

    return distances, previous


def bellman_ford(graph, start, visualizer=None):
    distances = {node: float("inf") for node in graph.nodes()}
    previous = {node: None for node in graph.nodes()}

    distances[start] = 0
    nodes = list(graph.nodes())

    for iteration in range(len(nodes) - 1):
        updated = False

        if visualizer:
            visualizer.record_step(
                current=None,
                distances=distances,
                previous=previous,
                visited=set(),
                calculation_text=visualizer.tr(
                    "iteration_started",
                    iteration=iteration + 1
                )
            )

        for u, v, data in graph.edges(data=True):
            weight = data["weight"]

            if distances[u] == float("inf"):
                continue

            base_distance = distances[u]
            new_distance = base_distance + weight
            old_distance = distances[v]
            old_text = "∞" if old_distance == float("inf") else str(old_distance)

            if new_distance < distances[v]:
                distances[v] = new_distance
                previous[v] = u
                updated = True

                calculation_text = (
                    f"{u} → {v}: {base_distance} + {weight} = {new_distance} < {old_text} → "
                    f"{visualizer.tr('update')}"
                )
            else:
                calculation_text = (
                    f"{u} → {v}: {base_distance} + {weight} = {new_distance} ≥ {old_text} → "
                    f"{visualizer.tr('skip')}"
                )

            if visualizer:
                visualizer.record_step(
                    current=v,
                    distances=distances,
                    previous=previous,
                    visited=set(),
                    calculation_text=calculation_text
                )

        if not updated:
            if visualizer:
                visualizer.record_step(
                    current=None,
                    distances=distances,
                    previous=previous,
                    visited=set(),
                    calculation_text=visualizer.tr(
                        "no_updates",
                        iteration=iteration + 1
                    )
                )
            break

    for u, v, data in graph.edges(data=True):
        weight = data["weight"]

        if distances[u] != float("inf") and distances[u] + weight < distances[v]:
            if visualizer:
                visualizer.record_step(
                    current=v,
                    distances=distances,
                    previous=previous,
                    visited=set(),
                    calculation_text=visualizer.tr(
                        "negative_cycle",
                        u=u,
                        v=v
                    )
                )
            return distances, previous, True

    return distances, previous, False


def kahn_algorithm(graph, visualizer=None):
    in_degree = {node: 0 for node in graph.nodes()}

    for u, v in graph.edges():
        in_degree[v] += 1

    queue = [node for node in graph.nodes() if in_degree[node] == 0]
    topological_order = []

    if visualizer:
        visualizer.record_step(
            current=None,
            distances=None,
            previous=None,
            visited=set(),
            calculation_text=visualizer.tr(
                "initial_zero_indegree",
                vertices=", ".join(queue) if queue else visualizer.tr("empty")
            ),
            shortest_path_edges=None
        )

    while queue:
        current = queue.pop(0)
        topological_order.append(current)

        if visualizer:
            visualizer.record_step(
                current=current,
                distances=None,
                previous=None,
                visited=set(topological_order),
                calculation_text=visualizer.tr(
                    "added_to_topological",
                    vertex=current
                ),
                shortest_path_edges=None
            )

        for neighbor in graph.neighbors(current):
            in_degree[neighbor] -= 1

            if visualizer:
                visualizer.record_step(
                    current=neighbor,
                    distances=None,
                    previous=None,
                    visited=set(topological_order),
                    calculation_text=visualizer.tr(
                        "removed_edge",
                        u=current,
                        v=neighbor,
                        degree=in_degree[neighbor]
                    ),
                    shortest_path_edges=None
                )

            if in_degree[neighbor] == 0:
                queue.append(neighbor)

                if visualizer:
                    visualizer.record_step(
                        current=neighbor,
                        distances=None,
                        previous=None,
                        visited=set(topological_order),
                        calculation_text=visualizer.tr(
                            "vertex_added_queue",
                            vertex=neighbor
                        ),
                        shortest_path_edges=None
                    )

    has_cycle = len(topological_order) != len(graph.nodes())
    return topological_order, has_cycle


def tarjan_algorithm(graph, visualizer=None):
    index = 0
    stack = []
    on_stack = set()

    indices = {}
    lowlink = {}
    components = []

    def strongconnect(v):
        nonlocal index

        indices[v] = index
        lowlink[v] = index
        index += 1
        stack.append(v)
        on_stack.add(v)

        if visualizer:
            visualizer.record_step(
                current=v,
                distances=None,
                previous=None,
                visited=set(stack),
                calculation_text=visualizer.tr(
                    "visit_vertex",
                    vertex=v,
                    index=indices[v],
                    lowlink=lowlink[v],
                    stack=", ".join(stack)
                ),
                shortest_path_edges=None,
                indices=indices,
                lowlink=lowlink,
                stack_state=stack.copy()
            )

        for w in graph.neighbors(v):
            if w not in indices:
                if visualizer:
                    visualizer.record_step(
                        current=w,
                        distances=None,
                        previous=None,
                        visited=set(stack),
                        calculation_text=visualizer.tr(
                            "tree_edge",
                            u=v,
                            v=w
                        ),
                        shortest_path_edges=None,
                        indices=indices,
                        lowlink=lowlink,
                        stack_state=stack.copy()
                    )

                strongconnect(w)
                lowlink[v] = min(lowlink[v], lowlink[w])

                if visualizer:
                    visualizer.record_step(
                        current=v,
                        distances=None,
                        previous=None,
                        visited=set(stack),
                        calculation_text=visualizer.tr(
                            "back_to_vertex",
                            u=v,
                            v=w,
                            lowlink=lowlink[v]
                        ),
                        shortest_path_edges=None,
                        indices=indices,
                        lowlink=lowlink,
                        stack_state=stack.copy()
                    )

            elif w in on_stack:
                lowlink[v] = min(lowlink[v], indices[w])

                if visualizer:
                    visualizer.record_step(
                        current=v,
                        distances=None,
                        previous=None,
                        visited=set(stack),
                        calculation_text=visualizer.tr(
                            "back_edge",
                            u=v,
                            v=w,
                            lowlink=lowlink[v]
                        ),
                        shortest_path_edges=None,
                        indices=indices,
                        lowlink=lowlink,
                        stack_state=stack.copy()
                    )

        if lowlink[v] == indices[v]:
            component = []

            while True:
                w = stack.pop()
                on_stack.remove(w)
                component.append(w)

                if w == v:
                    break

            components.append(component)

            if visualizer:
                visualizer.record_step(
                    current=v,
                    distances=None,
                    previous=None,
                    visited=set(),
                    calculation_text=visualizer.tr(
                        "found_component",
                        component=", ".join(component)
                    ),
                    shortest_path_edges=None,
                    indices=indices,
                    lowlink=lowlink,
                    stack_state=stack.copy()
                )

    for v in graph.nodes():
        if v not in indices:
            strongconnect(v)

    return components, indices, lowlink, stack.copy()


def kosaraju_algorithm(graph, visualizer=None):
    visited = set()
    finish_order = []

    def dfs_first_pass(v):
        visited.add(v)

        if visualizer:
            visualizer.record_step(
                current=v,
                distances=None,
                previous=None,
                visited=visited.copy(),
                calculation_text=visualizer.tr(
                    "first_dfs",
                    vertex=v
                ),
                shortest_path_edges=None,
                indices={"Order": finish_order.copy()},
                lowlink={"Transposed": []},
                stack_state=[]
            )

        for neighbor in graph.neighbors(v):
            if neighbor not in visited:
                dfs_first_pass(neighbor)

        finish_order.append(v)

        if visualizer:
            visualizer.record_step(
                current=v,
                distances=None,
                previous=None,
                visited=visited.copy(),
                calculation_text=visualizer.tr(
                    "finished_vertex",
                    vertex=v
                ),
                shortest_path_edges=None,
                indices={"Order": finish_order.copy()},
                lowlink={"Transposed": []},
                stack_state=[]
            )

    for node in graph.nodes():
        if node not in visited:
            dfs_first_pass(node)

    transposed_graph = graph.reverse(copy=True)

    if visualizer:
        visualizer.record_step(
            current=None,
            distances=None,
            previous=None,
            visited=set(),
            calculation_text=visualizer.tr("graph_transposed"),
            shortest_path_edges=None,
            indices={"Order": finish_order.copy()},
            lowlink={"Transposed": []},
            stack_state=[]
        )

    visited.clear()
    components = []
    transpose_trace = []

    def dfs_second_pass(v, component):
        visited.add(v)
        component.append(v)
        transpose_trace.append(v)

        if visualizer:
            visualizer.record_step(
                current=v,
                distances=None,
                previous=None,
                visited=visited.copy(),
                calculation_text=visualizer.tr(
                    "second_dfs",
                    vertex=v
                ),
                shortest_path_edges=None,
                indices={"Order": finish_order.copy()},
                lowlink={"Transposed": transpose_trace.copy()},
                stack_state=[]
            )

        for neighbor in transposed_graph.neighbors(v):
            if neighbor not in visited:
                dfs_second_pass(neighbor, component)

    for node in reversed(finish_order):
        if node not in visited:
            component = []

            dfs_second_pass(node, component)
            components.append(component)

            if visualizer:
                visualizer.record_step(
                    current=node,
                    distances=None,
                    previous=None,
                    visited=visited.copy(),
                    calculation_text=visualizer.tr(
                        "found_component",
                        component=", ".join(component)
                    ),
                    shortest_path_edges=None,
                    indices={"Order": finish_order.copy()},
                    lowlink={"Transposed": transpose_trace.copy()},
                    stack_state=[]
                )

    return components, list(reversed(finish_order)), transpose_trace


def prim_algorithm(graph, start, visualizer=None):
    visited = set()
    mst_edges = []
    total_weight = 0

    priority_queue = [(0, start, None)]

    while priority_queue:
        weight, current, parent = heapq.heappop(priority_queue)

        if current in visited:
            continue

        visited.add(current)

        if parent is not None:
            mst_edges.append((parent, current))
            total_weight += weight

        if visualizer:
            visualizer.record_step(
                current=current,
                distances=None,
                previous=None,
                visited=visited.copy(),
                calculation_text=(
                    visualizer.tr(
                        "added_mst_edge",
                        u=parent,
                        v=current,
                        weight=weight
                    )
                    if parent is not None
                    else visualizer.tr(
                        "starting_vertex",
                        vertex=current
                    )
                ),
                shortest_path_edges=mst_edges.copy()
            )

        for neighbor in graph.neighbors(current):
            if neighbor not in visited:
                edge_weight = graph[current][neighbor].get("weight", 1)

                heapq.heappush(
                    priority_queue,
                    (edge_weight, neighbor, current)
                )

    is_disconnected = len(visited) != len(graph.nodes())

    if visualizer and is_disconnected:
        visualizer.record_step(
            current=None,
            distances=None,
            previous=None,
            visited=visited.copy(),
            calculation_text=visualizer.tr("graph_disconnected"),
            shortest_path_edges=mst_edges.copy()
        )

    return mst_edges, total_weight, visited, is_disconnected