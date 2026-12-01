def unify(x, y, subs):
    if x == y:
        return subs
    if x.islower() and x.isalpha():
        subs[x] = y
        return subs
    if y.islower() and y.isalpha():
        subs[y] = x
        return subs
    return None
def resolve(c1, c2):
    for l1 in c1:
        for l2 in c2:
            if l1[0] != l2[0] and l1[1] == l2[1]:
                subs = {}
                if unify(l1[2], l2[2], subs) is not None:
                    result = []
                    for lit in c1:
                        if lit != l1:
                            result.append(lit)
                    for lit in c2:
                        if lit != l2:
                            result.append(lit)
                    result = list(set(result))
                    if not result:
                        return []
                    return result
    return None
def resolution(clauses):
    clauses = [list(c) for c in clauses]
    while True:
        new = []
        for i in range(len(clauses)):
            for j in range(i + 1, len(clauses)):
                result = resolve(clauses[i], clauses[j])
                if result == []:
                    print("Empty clause derived!")
                    print("Contradiction found.")
                    return
                if result is not None and result not in clauses and result not in new:
                    new.append(result)
        if not new:
            print("No contradiction found.")
            return
        clauses.extend(new)
clauses = [
    ["+P(a)", "+Q(a)"],
    ["-P(a)"],
    ["-Q(a)"]
]
resolution(clauses)
