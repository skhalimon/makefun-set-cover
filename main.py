#!/usr/bin/env python3
# Exact minimum set cover: branch and bound over bitmasks.
# Input: T, then per case "U M" and M lines "k e1 ... ek".
# Output: minimum number of subsets covering {0..U-1}, or -1.
import sys

sys.setrecursionlimit(10000)


def solve_one(universe, masks):
    full = (1 << universe) - 1
    if full == 0:
        return 0
    # Dedupe, drop empty, drop dominated (subset of another) sets.
    uniq = sorted(set(m for m in masks if m), key=lambda m: -m.bit_count())
    kept = []
    for m in uniq:
        if any(m | k == k for k in kept):
            continue
        kept.append(m)
    masks = kept
    covered = 0
    for m in masks:
        covered |= m
    if covered != full:
        return -1

    # Sets covering each element.
    by_elem = [[] for _ in range(universe)]
    for i, m in enumerate(masks):
        mm = m
        while mm:
            low = mm & -mm
            by_elem[low.bit_length() - 1].append(i)
            mm ^= low

    # Greedy upper bound.
    def greedy(uncovered):
        count = 0
        while uncovered:
            best = max(masks, key=lambda m: (m & uncovered).bit_count())
            gain = (best & uncovered).bit_count()
            if gain == 0:
                return 10 ** 9
            uncovered &= ~best
            count += 1
        return count

    # Multi-start greedy: plain, plus each set forced first.
    upper = greedy(full)
    for first in masks:
        rest = full & ~first
        if rest:
            upper = min(upper, 1 + greedy(rest))
        else:
            upper = 1
    best = [upper]
    seen = {}

    # Incompatibility: elements no single set covers together.
    # A clique there needs one distinct set per element (packing bound).
    incompat = [0] * universe
    for e in range(universe):
        together = 0
        for i in by_elem[e]:
            together |= masks[i]
        incompat[e] = full & ~together

    def packing_bound(uncovered):
        bound = 0
        rest = uncovered
        while rest:
            # Pick the element incompatible with the most remaining ones.
            pick, pick_score = -1, -1
            r = rest
            while r:
                low = r & -r
                e = low.bit_length() - 1
                score = (incompat[e] & rest).bit_count()
                if score > pick_score:
                    pick, pick_score = e, score
                r ^= low
            bound += 1
            rest &= incompat[pick]
        return bound

    max_cover = max(m.bit_count() for m in masks)

    def search(uncovered, depth):
        # Essential-set reduction: an element in one set forces that set.
        while uncovered:
            forced = -1
            r = uncovered
            while r:
                low = r & -r
                e = low.bit_length() - 1
                options = [i for i in by_elem[e] if masks[i] & uncovered]
                if not options:
                    return
                if len(options) == 1:
                    forced = options[0]
                    break
                r ^= low
            if forced < 0:
                break
            uncovered &= ~masks[forced]
            depth += 1
            if depth >= best[0]:
                return
        if not uncovered:
            if depth < best[0]:
                best[0] = depth
            return
        if depth + 1 >= best[0]:
            # Still may finish in one more set, but never worsen best.
            if depth + 1 < best[0] and any(
                m & uncovered == uncovered for m in masks
            ):
                best[0] = depth + 1
            return
        lower = -(-uncovered.bit_count() // max_cover)
        if depth + lower >= best[0]:
            return
        if depth + packing_bound(uncovered) >= best[0]:
            return
        prev = seen.get(uncovered)
        if prev is not None and prev <= depth:
            return
        seen[uncovered] = depth
        # Branch on the uncovered element with fewest covering sets.
        pick_options = None
        r = uncovered
        while r:
            low = r & -r
            e = low.bit_length() - 1
            options = [i for i in by_elem[e] if masks[i] & uncovered]
            if pick_options is None or len(options) < len(pick_options):
                pick_options = options
                if len(options) <= 2:
                    break
            r ^= low
        pick_options.sort(
            key=lambda i: -(masks[i] & uncovered).bit_count()
        )
        for i in pick_options:
            search(uncovered & ~masks[i], depth + 1)

    search(full, 0)
    return best[0]


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    pos = 0
    t = data[pos]
    pos += 1
    out = []
    for _ in range(t):
        if pos >= len(data):
            break
        universe, m = data[pos], data[pos + 1]
        pos += 2
        masks = []
        for _ in range(m):
            k = data[pos]
            pos += 1
            mask = 0
            for e in data[pos:pos + k]:
                if 0 <= e < universe:
                    mask |= 1 << e
            pos += k
            masks.append(mask)
        out.append(str(solve_one(universe, masks)))
    sys.stdout.write("\n".join(out) + ("\n" if out else ""))


if __name__ == "__main__":
    main()
