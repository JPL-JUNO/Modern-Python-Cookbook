from typing import Union

scheme = [
    ("Brick_Red", (198, 45, 66)),
    ("color1", (198.00, 100.50, 45.00)),
    ("color2", (198.00, 45.00, 142.50)),
]


def hexify(r: float, g: float, b: float) -> str:
    return f"#{int(r) << 16 | int(g) << 8 |int(b):06X}"


# 问题在于想要给 src 添加类型注释
# 这样添加过于冗长，不显式
# 考虑先定义一些简单类型，再组合而成
def source_to_hex_0(
    src: list[tuple[str, Union[tuple[float, float, float], tuple[int, int, int]]]],
):
    return [(n, hexify(*color)) for n, color in src]


ColorCode = tuple[str, str]
ColorCodeList = list[ColorCode]
RGB_I = tuple[int, int, int]
RGB_F = tuple[float, float, float]
ColorRGB = tuple[str, Union[RGB_I, RGB_F]]
ColorRGBList = list[ColorRGB]


def source_to_hex(src: ColorRGBList) -> ColorCodeList:
    return [(n, hexify(*color)) for n, color in src]
