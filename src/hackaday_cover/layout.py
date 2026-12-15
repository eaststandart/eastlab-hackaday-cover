"""Geometry helpers for diagonal-panel cover layouts."""


def boundary_at(top_x, bottom_x, y, height):
    """Return the horizontal coordinate of a slanted panel edge at y."""
    return top_x + (bottom_x - top_x) * y / height
