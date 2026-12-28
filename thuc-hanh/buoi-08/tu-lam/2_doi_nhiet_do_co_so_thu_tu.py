n = int(input())
do_c = [i * 5 for i in range(n)]
do_f = map(lambda c: c * 9 / 5 + 32, do_c)

for stt, f in enumerate(do_f, start=1):
    print(f"{stt} {f:.1f}")