"""Greedy prep scheduling across parallel stations."""

STATION_COUNT = 2

Station = tuple[int, int]  # (station_id, current_load_seconds)


def build_prep_schedule(line_preps: list[int]) -> list[Station]:
    """Assign each line, in request order, to the least loaded station.

    Ties go to the lowest station_id. Returns stations sorted by load,
    busiest first.
    """
    stations: list[Station] = [(n, 0) for n in range(1, STATION_COUNT + 1)]

    for line_prep in line_preps:
        index = min(range(len(stations)), key=lambda i: stations[i][1])
        station_id, load = stations[index]
        stations[index] = (station_id, load + line_prep)  # tuples are immutable

    return sorted(stations, key=lambda station: station[1], reverse=True)
