# overlay.py: one folder of links with the newest version of every final frame; prints what is still missing
import os
R = '/home/user/konark/'; out = R + 'film_frames'; os.makedirs(out, exist_ok=True); src = {}
for d, a, b in (('final', 0, 2063), ('local', 140, 279), ('local', 440, 559), ('ring', 1816, 1839), ('patch', 0, 2063), ('patch2', 0, 2063), ('patch3', 0, 2063), ('flame2', 1840, 1855)):
    for i in range(a, b + 1):
        p = '%s%s/f_%05d.png' % (R, d, i)
        if os.path.exists(p): src[i] = (p, d)
for i, (p, d) in src.items():
    q = '%s/f_%05d.png' % (out, i)
    if os.path.lexists(q): os.remove(q)
    os.symlink(p, q)
def runs(L):
    o = []
    for i in L:
        if o and i == o[-1][1] + 1: o[-1][1] = i
        else: o.append([i, i])
    return o
print('have', len(src), 'missing', runs([i for i in range(2064) if i not in src])); n = [i for i in list(range(176, 203)) + list(range(441, 454)) + list(range(1840, 1859)) if src.get(i, ('', ''))[1] not in ('patch', 'patch2', 'patch3', 'flame2')]; print('patches still to come', runs(n))
