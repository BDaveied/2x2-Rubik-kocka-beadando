import collections
import random
import time

base_cycles = {
    'U': [(0, 1, 3, 2), (8, 4, 16, 12), (5, 17, 13, 9)],
    'F': [(8, 9, 11, 10), (2, 12, 21, 7), (5, 3, 14, 20)],
    'R': [(12, 13, 15, 14), (3, 16, 23, 11), (9, 1, 18, 21)]
}

def get_perm(cycles):
    p = list(range(24))
    for c in cycles:
        p[c[1]], p[c[2]], p[c[3]], p[c[0]] = c[0], c[1], c[2], c[3]
    return p

perms = {}
for name, cycles in base_cycles.items():
    p1 = get_perm(cycles)
    p2 = [p1[p1[i]] for i in range(24)]
    p3 = [p1[p2[i]] for i in range(24)]
    perms[name], perms[name + '2'], perms[name + "'"] = p1, p2, p3

def is_solved(state):
    return all(state[i] == state[i+1] == state[i+2] == state[i+3] for i in range(0, 24, 4))

def solve_bfs(start):
    if is_solved(start): return []
    queue = collections.deque([start])
    visited = {start: (None, None)}
    
    while queue:
        curr = queue.popleft()
        _, last_move = visited[curr]
        for move, perm in perms.items():
            if last_move and move[0] == last_move[0]: continue
            nxt = tuple(curr[p] for p in perm)
            if nxt not in visited:
                visited[nxt] = (curr, move)
                if is_solved(nxt):
                    path = []
                    while nxt != start:
                        nxt, m = visited[nxt]
                        path.append(m)
                    return path[::-1]
                queue.append(nxt)
    return None

def print_cube(s):
    print(f"     {s[0]} {s[1]}\n     {s[2]} {s[3]}")
    print(f"{s[4]} {s[5]}  {s[8]} {s[9]}  {s[12]} {s[13]}  {s[16]} {s[17]}")
    print(f"{s[6]} {s[7]}  {s[10]} {s[11]}  {s[14]} {s[15]}  {s[18]} {s[19]}")
    print(f"     {s[20]} {s[21]}\n     {s[22]} {s[23]}")

def main():
    colors = ['F', 'N', 'Z', 'P', 'K', 'S']
    state = tuple(c for c in colors for _ in range(4))
    
    while True:
        print("\n=== 2x2 RUBIK KOCKA ===")
        print_cube(state)
        cmd = input("\n[S]zétkeverés | [M]egoldás | [A]laphelyzet | [K]ilépés: ").strip().upper()
        
        if cmd == 'S':
            last_face = None
            for _ in range(15):
                m = random.choice([x for x in perms.keys() if x[0] != last_face])
                state = tuple(state[p] for p in perms[m])
                last_face = m[0]
            print("\nKocka megkeverve!")
        elif cmd == 'M':
            print("\nMegoldás keresése (BFS)...")
            start_t = time.time()
            path = solve_bfs(state)
            elapsed = time.time() - start_t
            if path is None:
                print(f"Nincs megoldás! (Hibás állás) - {elapsed:.2f} mp")
            else:
                print(f"Kirakva {len(path)} lépésből! ({elapsed:.2f} mp)")
                print(f"Lépések: {' '.join(path)}")
                if path and input("\nSzeretnéd látni a lépéseket? (i/n): ").strip().lower() == 'i':
                    for step in path:
                        state = tuple(state[p] for p in perms[step])
                        print(f"\nLépés: {step}")
                        print_cube(state)
                        time.sleep(0.8)
        elif cmd == 'A':
            state = tuple(c for c in colors for _ in range(4))
            print("\nVisszaállítva alaphelyzetbe.")
        elif cmd == 'K':
            print("Viszlát!")
            break

if __name__ == "__main__":
    main()