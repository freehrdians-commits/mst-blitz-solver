# Minimum Spanning Tree solver (Kruskal + union-find).
# Reads the graph from /input/<id>.in and writes the MST total weight
# (or -1 when disconnected) to /output/<id>.out.
# Python 3.13, standard library only.

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def main():
    names = os.listdir(INPUT_DIR)
    in_name = names[0]
    with open(os.path.join(INPUT_DIR, in_name), "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    if n == 1:
        ans = 0
    elif m < n - 1:
        # Fewer edges than a spanning tree needs: cannot be connected.
        ans = -1
    else:
        # Edge triples are (u, v, w) starting at index 2.
        # Build (weight, u, v) tuples with C-level slicing/zip.
        # With exactly n-1 edges the MST (if connected) is the whole edge
        # set, so sorting is wasted work: skip it.
        if m == n - 1:
            edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
        else:
            edges = sorted(zip(nums[4::3], nums[2::3], nums[3::3]))

        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1

        for w, u, v in edges:
            if u == v:
                continue  # self-loop: never part of a spanning tree
            # Find root of u with path halving.
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            # Find root of v with path halving.
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                # Union by size.
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += w
                taken += 1
                if taken == need:
                    break

        ans = total if taken == need else -1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    if in_name.endswith(".in"):
        out_name = in_name[:-3] + ".out"
    else:
        out_name = in_name + ".out"
    with open(os.path.join(OUTPUT_DIR, out_name), "w") as f:
        f.write(str(ans))
        f.write("\n")


if __name__ == "__main__":
    main()
