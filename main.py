import sys

d = list(map(int, sys.stdin.buffer.read().split()))
n = d[0]
edges = sorted(zip(d[4::3], d[2::3], d[3::3]))
parent = list(range(n))
size = [1] * n
total = taken = 0
for w, u, v in edges:
    ru = u
    while parent[ru] != ru:
        parent[ru] = parent[parent[ru]]
        ru = parent[ru]
    rv = v
    while parent[rv] != rv:
        parent[rv] = parent[parent[rv]]
        rv = parent[rv]
    if ru != rv:
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == n - 1:
            break
print(total if taken == n - 1 else -1)
