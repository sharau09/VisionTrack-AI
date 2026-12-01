from visiontrack.core.zones import Zone, ZoneEventEngine, point_in_polygon

def test_point_in_polygon_inside_and_outside():
    polygon = [(0, 0), (10, 0), (10, 10), (0, 10)]
    assert point_in_polygon((5, 5), polygon)
    assert not point_in_polygon((15, 5), polygon)

def test_zone_entry_and_exit_events():
    zone = Zone("restricted", [(0, 0), (10, 0), (10, 10), (0, 10)])
    engine = ZoneEventEngine([zone])
    assert engine.update(7, (5, 5), 1)[0]["event_type"] == "zone_enter"
    assert engine.update(7, (6, 5), 2) == []
    assert engine.update(7, (20, 5), 3)[0]["event_type"] == "zone_exit"
