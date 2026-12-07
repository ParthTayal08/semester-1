def calculate_rectangle_area(width: float, height: float) -> float:
    """Calculate and return the area of a rectangle given width and height."""
    if width < 0 or height < 0:
        raise ValueError("Width and height must be non-negative.")
    return float(width * height)