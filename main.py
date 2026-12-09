import os
import sys

_TABLE = bytes(1 if i == 35 else 0 for i in range(256))  # '#' -> 1, rest -> 0


# Grid layout: rows are joined by a single '#' separator, with W = C + 1 '#'
# cells in front and behind, so the flat array is (R + 2) rows of width W and
# every neighbour (+-1, +-W) is a valid index that needs no bounds check.
# Meeting rule: cells are marked 2 (reached from S) or 3 (reached from E). When
# expanding a cell whose neighbour carries the other side's mark, the shortest
# path is exactly depthA + depthB + 1 steps (steps, not cells on the path).
def solve(rows, R, C):
    W = C + 1
    raw = b'#' * W + b'#'.join(rows) + b'#' * (W + 1)
    s = raw.find(b'S')
    e = raw.find(b'E')
    g = bytearray(raw.translate(_TABLE))
    g[s] = 2
    g[e] = 3
    cur = [s]
    oth = [e]
    cm, om = 2, 3
    cd = od = 0
    while True:
        if len(cur) > len(oth):
            cur, oth = oth, cur
            cm, om = om, cm
            cd, od = od, cd
        new = []
        add = new.append
        for c in cur:
            n = c - 1
            v = g[n]
            if v == 0:
                g[n] = cm
                add(n)
            elif v == om:
                return cd + od + 1
            n = c + 1
            v = g[n]
            if v == 0:
                g[n] = cm
                add(n)
            elif v == om:
                return cd + od + 1
            n = c - W
            v = g[n]
            if v == 0:
                g[n] = cm
                add(n)
            elif v == om:
                return cd + od + 1
            n = c + W
            v = g[n]
            if v == 0:
                g[n] = cm
                add(n)
            elif v == om:
                return cd + od + 1
        if not new:
            return -1
        cur = new
        cd += 1


def run(data):
    tok = data.split()
    t = int(tok[0])
    p = 1
    out = []
    for _ in range(t):
        R = int(tok[p])
        C = int(tok[p + 1])
        p += 2
        out.append(solve(tok[p:p + R], R, C))
        p += R
    return '\n'.join(map(str, out)) + '\n'


def main():
    if os.path.isdir('/input'):
        names = sorted(f for f in os.listdir('/input') if f.endswith('.in'))
        if names:
            name = names[0]
            with open('/input/' + name, 'rb') as f:
                data = f.read()
            res = run(data)
            os.makedirs('/output', exist_ok=True)
            with open('/output/' + name[:-3] + '.out', 'w') as f:
                f.write(res)
            return
    sys.stdout.write(run(sys.stdin.buffer.read()))


main()
