import os

# '.' (46), 'S' (83), 'E' (69) -> '1'; everything else (walls and the '#'
# row separators) -> '0', so int(..., 2) packs a maze into one bit per cell.
_BITS = bytes(49 if i in (46, 83, 69) else 48 for i in range(256))
# Inverse map for the fallback: '0' -> 1 (blocked), '1' -> 0 (open).
_BLOCKED = bytes(1 if i == 48 else 0 if i == 49 else i for i in range(256))


def _queue_bfs(blocked, queue, exit_pos, width, dist):
    """Plain BFS over a padded bytearray; 1 means wall or already visited."""
    head = 0
    append = queue.append
    while head < len(queue):
        dist += 1
        end = len(queue)
        while head < end:
            p = queue[head]
            head += 1
            nb = p - 1
            if not blocked[nb]:
                if nb == exit_pos:
                    return dist
                blocked[nb] = 1
                append(nb)
            nb = p + 1
            if not blocked[nb]:
                if nb == exit_pos:
                    return dist
                blocked[nb] = 1
                append(nb)
            nb = p - width
            if not blocked[nb]:
                if nb == exit_pos:
                    return dist
                blocked[nb] = 1
                append(nb)
            nb = p + width
            if not blocked[nb]:
                if nb == exit_pos:
                    return dist
                blocked[nb] = 1
                append(nb)
    return -1


def solve(data):
    toks = data.split()
    pos = 1
    out = []
    for _ in range(int(toks[0])):
        rows = int(toks[pos])
        cols = int(toks[pos + 1])
        pos += 2
        # Joining rows with '#' gives a wall bit between rows, so with
        # width = cols + 1 the shifts +-1 and +-width never wrap an edge.
        grid = b"#".join(toks[pos:pos + rows])
        pos += rows
        n = len(grid)
        width = cols + 1
        start = grid.find(b"S")
        exit_idx = grid.find(b"E")
        # Pack the bitset with the start cell near the least significant
        # end: a big-int shift costs in proportion to the frontier's
        # highest set bit, so orienting the grid this way (bit i = cell i
        # when the start is in the first half, bit n-1-i otherwise) lets
        # the frontier int grow with the explored region instead of
        # spanning the whole grid from the first layer. Benchmarked on
        # 500x500 mazes this is ~5-18% faster on random/perfect/corridor
        # mazes and within ~1% on a fully open corner-to-corner maze,
        # where the extra byte reversal offsets the shift savings.
        if start * 2 < n - 1:
            rev = True
            frontier = 1 << start
            target = 1 << exit_idx
            avail = int(grid.translate(_BITS)[::-1], 2) ^ frontier
        else:
            rev = False
            frontier = 1 << (n - 1 - start)
            target = 1 << (n - 1 - exit_idx)
            avail = int(grid.translate(_BITS), 2) ^ frontier
        # The answer has the Manhattan distance's parity and is at least it,
        # so the target bit only needs testing on those layers.
        manhattan = abs(start // width - exit_idx // width) + abs(
            start % width - exit_idx % width
        )
        dist = 0
        check_at = 128
        while True:
            frontier = (
                (frontier << 1)
                | (frontier >> 1)
                | (frontier << width)
                | (frontier >> width)
            ) & avail
            if not frontier:
                out.append("-1")
                break
            dist += 1
            if dist >= manhattan and (dist - manhattan) & 1 == 0 and frontier & target:
                out.append(str(dist))
                break
            avail ^= frontier
            if dist == check_at:
                # A frontier still this small after 128 layers means a
                # corridor maze: per-cell BFS beats shifting a whole-grid
                # bitset for thousands of layers. Wide frontiers (open or
                # random mazes) stay on the bitset, which is far faster.
                if frontier.bit_count() <= 8:
                    bits = format(avail, "b").zfill(n)
                    if rev:
                        # Bit i holds cell i, so the binary string runs
                        # from the last cell to the first; flip it back
                        # into cell order for the bytearray grid.
                        bits = bits[::-1]
                    blocked = (
                        bytearray(b"\x01" * width)
                        + bytearray(bits.encode().translate(_BLOCKED))
                        + bytearray(b"\x01" * width)
                    )
                    queue = []
                    f = frontier
                    while f:
                        low = f & -f
                        cell = low.bit_length() - 1 if rev else n - low.bit_length()
                        queue.append(cell + width)
                        f ^= low
                    out.append(
                        str(_queue_bfs(blocked, queue, exit_idx + width, width, dist))
                    )
                    break
                check_at += 64
    return "\n".join(out) + "\n"


def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as fh:
        data = fh.read()
    result = solve(data)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out_name, "w") as fh:
        fh.write(result)


if __name__ == "__main__":
    main()
