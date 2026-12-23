import ctypes
from ctypes import wintypes

try:
    from PIL import ImageDraw
except ImportError:
    ImageDraw = None


class POINT(ctypes.Structure):
    _fields_ = [("x", wintypes.LONG), ("y", wintypes.LONG)]


def get_cursor_position():
    point = POINT()
    if ctypes.windll.user32.GetCursorPos(ctypes.byref(point)):
        return point.x, point.y
    return None


def draw_cursor_overlay(image, origin=(0, 0)):
    """
    Draw a visible cursor marker on a screenshot.
    origin is the screenshot's top-left position in virtual-screen coordinates.
    """
    if ImageDraw is None:
        return image, None

    position = get_cursor_position()
    if position is None:
        return image, None

    x = position[0] - origin[0]
    y = position[1] - origin[1]

    if not (0 <= x < image.width and 0 <= y < image.height):
        return image, None

    image = image.convert("RGB")
    draw = ImageDraw.Draw(image)

    radius = 17
    draw.ellipse(
        (x - radius, y - radius, x + radius, y + radius),
        outline=(255, 0, 0),
        width=4,
    )
    draw.line((x - 25, y, x + 25, y), fill=(255, 0, 0), width=2)
    draw.line((x, y - 25, x, y + 25), fill=(255, 0, 0), width=2)

    return image, (position[0], position[1])
