import math


def create_linspace(start: float, stop: float, num: int) -> list[float]:
    """
    Generates a list of evenly spaced numbers over a specified interval [start, stop].
    Custom from-scratch replacement for numpy.linspace.

    :param start: The starting value of the sequence.
    :param stop: The end value of the sequence.
    :param num: Number of samples to generate (must be at least 2).
    :return: List of evenly spaced floats.
    """
    if num < 2:
        raise ValueError("Number of samples 'num' must be at least 2.")
    step = (stop - start) / (num - 1)
    return [start + i * step for i in range(num)]


def create_meshgrid(
    x_values: list[float], y_values: list[float]
) -> tuple[list[list[float]], list[list[float]]]:
    """
    Creates 2D coordinate matrices X and Y from 1D coordinate vectors.
    Custom from-scratch replacement for numpy.meshgrid.

    :param x_values: 1D list of X coordinates.
    :param y_values: 1D list of Y coordinates.
    :return: Tuple (X_grid, Y_grid) of 2D lists.
    """
    if not x_values or not y_values:
        raise ValueError("Coordinate lists cannot be empty.")
    x_grid = [list(x_values) for _ in y_values]
    y_grid = [[y for _ in x_values] for y in y_values]
    return x_grid, y_grid


def euclidean_distance(
    x1: float, y1: float, x2: float, y2: float, min_dist: float = 1e-5
) -> float:
    """
    Computes the 2D Euclidean distance between (x1, y1) and (x2, y2),
    clamped to a positive minimum threshold to prevent division by zero near slits.

    :param x1: X coordinate of the source.
    :param y1: Y coordinate of the source.
    :param x2: X coordinate of the target grid point.
    :param y2: Y coordinate of the target grid point.
    :param min_dist: Minimum allowed distance (> 0).
    :return: Clamped Euclidean distance r.
    """
    if min_dist <= 0:
        raise ValueError("Minimum distance threshold must be strictly positive.")
    dist = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    return max(dist, min_dist)


def attenuation_factor(distance: float) -> float:
    """
    Computes the physical 2D wave amplitude attenuation factor 1 / sqrt(r).

    :param distance: Distance r from the wave source (must be > 0).
    :return: Attenuation multiplier.
    """
    if distance <= 0:
        raise ValueError("Distance must be strictly positive.")
    return 1.0 / math.sqrt(distance)