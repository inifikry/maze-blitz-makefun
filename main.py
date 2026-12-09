"""64-Maze Blitz solver: bidirectional BFS over a flat padded grid.

Reads the single file in /input, writes answers to /output/<id>.out.
Python 3.13, standard library only, no network, no stdin/stdout.
"""

import os

WALL = 35  # ord('#')


def bfs(grid, w, n, s, e):
    """Shortest S->E distance, or -1 if unreachable.

    dist[v]: 0 = unvisited, d+1 = reached from S at distance d,
    -(d+1) = reached from E at distance d. The grid is padded with
    walls, so neighbours never leave the array. Each round expands
    one full level of the smaller frontier; the first meeting of the
    two searches is the shortest path.
    """
    dist = [0] * n
    dist[s] = 1
    dist[e] = -1
    fs = [s]
    fe = [e]
    ds = 0
    de = 0
    while fs and fe:
        if len(fs) <= len(fe):
            nxt = []
            ap = nxt.append
            nd = ds + 1
            nv = nd + 1
            for u in fs:
                v = u - w
                dv = dist[v]
                if dv == 0:
                    if grid[v] != WALL:
                        dist[v] = nv
                        ap(v)
                elif dv < 0:
                    return nd - 1 - dv
                v = u + w
                dv = dist[v]
                if dv == 0:
                    if grid[v] != WALL:
                        dist[v] = nv
                        ap(v)
                elif dv < 0:
                    return nd - 1 - dv
                v = u - 1
                dv = dist[v]
                if dv == 0:
                    if grid[v] != WALL:
                        dist[v] = nv
                        ap(v)
                elif dv < 0:
                    return nd - 1 - dv
                v = u + 1
                dv = dist[v]
                if dv == 0:
                    if grid[v] != WALL:
                        dist[v] = nv
                        ap(v)
                elif dv < 0:
                    return nd - 1 - dv
            fs = nxt
            ds = nd
        else:
            nxt = []
            ap = nxt.append
            nd = de + 1
            nv = -(nd + 1)
            for u in fe:
                v = u - w
                dv = dist[v]
                if dv == 0:
                    if grid[v] != WALL:
                        dist[v] = nv
                        ap(v)
                elif dv > 0:
                    return nd - 1 + dv
                v = u + w
                dv = dist[v]
                if dv == 0:
                    if grid[v] != WALL:
                        dist[v] = nv
                        ap(v)
                elif dv > 0:
                    return nd - 1 + dv
                v = u - 1
                dv = dist[v]
                if dv == 0:
                    if grid[v] != WALL:
                        dist[v] = nv
                        ap(v)
                elif dv > 0:
                    return nd - 1 + dv
                v = u + 1
                dv = dist[v]
                if dv == 0:
                    if grid[v] != WALL:
                        dist[v] = nv
                        ap(v)
                elif dv > 0:
                    return nd - 1 + dv
            fe = nxt
            de = nd
    return -1


def main():
    name = os.listdir('/input')[0]
    with open('/input/' + name, 'rb') as f:
        data = f.read()
    lines = data.split(b'\n')
    t = int(lines[0])
    pos = 1
    out = []
    ap = out.append
    for _ in range(t):
        parts = lines[pos].split()
        r = int(parts[0])
        c = int(parts[1])
        pos += 1
        w = c + 2
        grid = bytearray(b'#' * w)
        s = -1
        e = -1
        base = w
        for _ in range(r):
            row = lines[pos]
            pos += 1
            grid += b'#'
            grid += row
            grid += b'#'
            j = row.find(b'S')
            if j >= 0:
                s = base + 1 + j
            j = row.find(b'E')
            if j >= 0:
                e = base + 1 + j
            base += w
        grid += b'#' * w
        ap(str(bfs(grid, w, len(grid), s, e)))
    os.makedirs('/output', exist_ok=True)
    oid = name[:-3] if name.endswith('.in') else name
    with open('/output/' + oid + '.out', 'wb') as f:
        f.write(('\n'.join(out) + '\n').encode())


if __name__ == '__main__':
    main()
