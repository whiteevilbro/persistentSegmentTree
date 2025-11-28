import time

from pstree import PMaxSTree

from random import randint,seed

if __name__ == '__main__':
    N = 100
    M = 50
    seed(time.time())
    arr = [randint(0, N) for i in range(M)]

    ordarr = sorted([(i, arr[i]) for i in range(M)], key=lambda x: x[1], reverse=True)

    start = [0 for i in range(M)]
    tr = PMaxSTree.build(start)

    versions = [tr]
    for i, el in ordarr:
        versions.append(versions[-1].update(i, 1))

    K = 1000

    ks = ((randint(0, N), (t := sorted([randint(0, M - 1), randint(0, M - 1)]))) for i in range(K))

    for k, (start, end) in ks:
        end += 1
        l, r = 0, len(ordarr)
        while r - l > 1:
            m = (l + r) >> 1
            if ordarr[m][1] < k:
                r = m
            else:
                l = m
        if l != 0 or k <= ordarr[0][1]:
            l += 1
        answer = versions[l].sum(start, end)
        ra = len(list(filter(lambda x: x >= k, arr[start: end])))

        if ra != answer:
            print(arr)
            print(ordarr)
            print('l:', l)
            print(ks)
            print('k:', k)
            print(answer)
            print(ra)
            print()