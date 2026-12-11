t = int(input())

for _ in range(t):
    a, b = map(int, input().split())
    xK, yK = map(int, input().split())
    xQ, yQ = map(int, input().split())

    moves = [
        (a, b), (-a, b),
        (a, -b), (-a, -b),
        (b, a), (-b, a),
        (b, -a), (-b, -a)
    ]

    king = set()
    queen = set()

    for dx, dy in moves:
        king.add((xK + dx, yK + dy))
        queen.add((xQ + dx, yQ + dy))

    print(len(king & queen))