"""Original flat illustrations for the project cards, drawn on a 400x250 canvas."""

from . import theme
from .svg import flower, rect, star

WIDTH, HEIGHT = 400, 250


def pala() -> str:
    """A cold night: the evening cooling curve falling towards frost."""
    flakes = "".join(
        star(x, y, r, r * 0.25, 4, theme.WHITE) for x, y, r in ((52, 48, 9), (128, 30, 5), (196, 62, 7), (262, 34, 5), (356, 128, 7))
    )
    rows = "".join(
        f'<path d="M{-40 + i * 80} 250Q{60 + i * 48} 214 200 196" stroke="{theme.GREEN}" stroke-width="7" fill="none" stroke-linecap="round"/>'
        for i in range(7)
    )
    return (
        rect(0, 0, WIDTH, HEIGHT, theme.TEAL)
        + f'<circle cx="322" cy="66" r="34" fill="{theme.CREAM}"/><circle cx="308" cy="58" r="30" fill="{theme.TEAL}"/>'
        + flakes
        + f'<path d="M0 196H400V250H0Z" fill="#00413E"/>{rows}'
        + f'<path d="M34 92C120 96 150 150 232 160S330 172 366 172" stroke="{theme.PAPAYA}" stroke-width="9" fill="none" stroke-linecap="round"/>'
        + f'<circle cx="366" cy="172" r="14" fill="{theme.CREAM}"/><circle cx="366" cy="172" r="7" fill="{theme.PAPAYA}"/>'
    )


def bedrock() -> str:
    """Terminal windows resting on layers of rock."""
    strata = (
        f'<path d="M0 176Q100 156 200 176T400 170V250H0Z" fill="{theme.PAPAYA}"/>'
        f'<path d="M0 202Q110 184 210 202T400 196V250H0Z" fill="{theme.NIGHT}"/>'
        f'<path d="M0 228Q90 214 200 228T400 222V250H0Z" fill="{theme.LIME}"/>'
    )

    def window(x, y, prompt):
        dots = "".join(f'<circle cx="{x + 16 + i * 12}" cy="{y + 15}" r="3.5" fill="{c}"/>' for i, c in enumerate((theme.PAPAYA, theme.LIME, theme.GREEN)))
        return (
            rect(x, y, 146, 104, theme.NIGHT, 12)
            + dots
            + f'<path d="M{x + 18} {y + 42}l10 9l-10 9" stroke="{prompt}" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            + rect(x + 40, y + 48, 58, 6, theme.WHITE, 3)
            + rect(x + 18, y + 74, 88, 6, "#6B6F6F", 3)
        )

    return rect(0, 0, WIDTH, HEIGHT, theme.LAVENDER) + window(42, 66, theme.GREEN) + window(212, 44, theme.PAPAYA) + strata


def loopback() -> str:
    """A loop that only closes through an approved check."""
    return (
        rect(0, 0, WIDTH, HEIGHT, theme.LIME)
        + flower(34, 214, 46, 6, theme.GREEN)
        + star(366, 32, 44, 20, 8, theme.SALMON)
        + f'<path d="M200 47A78 78 0 1 0 278 125" stroke="{theme.NIGHT}" stroke-width="24" fill="none" stroke-linecap="round"/>'
        + f'<path d="M246 128L278 94L310 128Z" fill="{theme.NIGHT}" stroke="{theme.NIGHT}" stroke-width="8" stroke-linejoin="round"/>'
        + star(200, 125, 46, 38, 12, theme.PAPAYA)
        + f'<path d="M180 126l14 14l27 -29" stroke="{theme.WHITE}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    )


def finora() -> str:
    """A verified report beside growing stacks of coins."""

    def coins(x, count, fill):
        return "".join(
            rect(x, 204 - i * 19, 54, 16, fill, 8) for i in range(count)
        )

    rows = "".join(rect(58, 86 + i * 24, width, 7, theme.CREAM_LINE, 3.5) for i, width in enumerate((92, 70, 84)))
    return (
        rect(0, 0, WIDTH, HEIGHT, theme.SALMON)
        + f'<circle cx="236" cy="62" r="26" fill="{theme.LIME}"/>'
        + f'<g transform="rotate(-5 110 125)">{rect(36, 34, 148, 184, theme.WHITE, 14)}{rect(58, 58, 54, 11, theme.NIGHT, 5.5)}{rows}'
        + star(150, 182, 24, 19, 12, theme.TEAL)
        + f'<path d="M140 183l7 7l13 -14" stroke="{theme.WHITE}" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
        + rect(0, 222, WIDTH, 28, theme.PAPAYA)
        + coins(204, 2, theme.TEAL)
        + coins(268, 4, theme.LAVENDER)
        + coins(332, 6, theme.TEAL)
    )


ART = {"pala": pala, "bedrock": bedrock, "loopback": loopback, "finora": finora}
