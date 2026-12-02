import sys
from collections import deque


def solve(R, C, grid, L=4):
    N = R * C
    flat = ''.join(grid)
    s = flat.index('S')
    d = flat.index('D')
    dirs = ((1, 0), (-1, 0), (0, 1), (0, -1))

    # 1) If S and D are not connected through non-stone cells -> -1
    seen = [False] * N
    seen[s] = True
    stack = [s]
    while stack:
        u = stack.pop()
        x, y = divmod(u, C)
        for dx, dy in dirs:
            a, b = x + dx, y + dy
            if 0 <= a < R and 0 <= b < C:
                v = a * C + b
                if not seen[v] and flat[v] != '#':
                    seen[v] = True
                    stack.append(v)
    if not seen[d]:
        return -1

    # 2) Dijkstra / 0-1 BFS on states (cell, last planted seed).
    #    The seed is stored as an offset (seed position - current cell),
    #    only while it is within Manhattan distance L of the cell.
    offs = [(dx, dy) for dx in range(-L, L + 1)
            for dy in range(-L, L + 1) if abs(dx) + abs(dy) <= L]
    K = len(offs)
    NONE = K                                  # "no remembered seed"
    oid = {o: i for i, o in enumerate(offs)}
    shift = [[NONE] * 4 for _ in range(K + 1)]
    covers = [False] * (K + 1)               # does this seed cover the cell?
    for i, (dx, dy) in enumerate(offs):
        covers[i] = abs(dx) + abs(dy) <= 2
        for k, (mx, my) in enumerate(dirs):
            shift[i][k] = oid.get((dx - mx, dy - my), NONE)
    D2 = [(dx, dy) for dx in range(-2, 3) for dy in range(-2, 3)
          if abs(dx) + abs(dy) <= 2]

    INF = 1 << 30
    W = K + 1
    dist = [INF] * (N * W)
    dist[s * W + NONE] = 0
    planted_from = [False] * N               # planting moves from this cell done?
    dq = deque([(0, s, NONE)])

    while dq:
        du, u, o = dq.popleft()
        if du > dist[u * W + o]:
            continue
        if u == d:
            return du
        x, y = divmod(u, C)
        first = not planted_from[u]          # first pop of u = its smallest cost
        planted_from[u] = True
        for k in range(4):
            a, b = x + dirs[k][0], y + dirs[k][1]
            if not (0 <= a < R and 0 <= b < C):
                continue
            w = a * C + b
            ch = flat[w]
            if ch == '#':
                continue
            o2 = shift[o][k]
            # free move: S, D, '*' or a water cell already covered by the remembered seed
            if ch != '.' or covers[o2]:
                if dist[w * W + o2] > du:
                    dist[w * W + o2] = du
                    dq.appendleft((du, w, o2))
            # cost 1: plant a new seed within distance 2 of the water cell w
            if first and ch == '.':
                for qx, qy in D2:
                    pa, pb = a + qx, b + qy
                    if 0 <= pa < R and 0 <= pb < C and flat[pa * C + pb] != '#':
                        q = oid[(qx, qy)]
                        if dist[w * W + q] > du + 1:
                            dist[w * W + q] = du + 1
                            dq.append((du + 1, w, q))
    return -1


def main():
    data = sys.stdin.read().split()
    R, C = int(data[0]), int(data[1])
    print(solve(R, C, data[2:2 + R]))


if __name__ == "__main__":
    main()