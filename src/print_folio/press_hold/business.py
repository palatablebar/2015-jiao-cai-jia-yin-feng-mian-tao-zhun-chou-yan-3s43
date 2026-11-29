from math import ceil, floor
from ..settings import SPEC


def evaluate(row, signals, y, limit, slack):
    a, b, c, d = signals
    if row.revision == 1 and d > .7:
        return y, 0, '重取套版后校样', '高速套版前旧样'
    if not .29 <= c <= .73:
        return y + abs(c - .5), 2, '墨密度核对', None
    return y, int(y >= limit), '套准复核', None
