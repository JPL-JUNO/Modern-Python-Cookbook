import random
from enum import Enum
import collections


class Die(str, Enum):
    d_1 = "\u2680"
    d_2 = "\u2681"
    d_3 = "\u2682"
    d_4 = "\u2683"
    d_5 = "\u2684"
    d_6 = "\u2685"


def zonk(n: int = 6) -> tuple[Die, ...]:
    faces = list(Die)
    return tuple(random.choice(faces) for _ in range(n))


def eval_zonk_6(hand: tuple[Die, ...]) -> str:
    assert len(hand) == 6, "Only works for 6-dice zonk."
    unique: set[Die] = set(hand)

    faces = list(Die)
    small_straights = [set(faces[:-1]), set(faces[1:])]

    if len(unique) == 6:  # 六个数字全不一样
        return "large straight"
    elif len(unique) == 5 and unique in small_straights:
        # 必须是 12345 或者 23456，13456 是不行的
        return "small straight"
    elif len(unique) == 2:
        return "three of a kind"
    elif len(unique) == 1:  # 六个数字豹子
        return "six of a kind"
    elif len(unique) in (3, 4):
        frequencies: set[int] = set(collections.Counter(hand).values())
        if 3 in frequencies or 4 in frequencies:
            return "three of a kind"
        elif Die.d_1 in unique:
            return "ace"
    return "Zonk!"
