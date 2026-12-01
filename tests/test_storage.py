from visiontrack.storage.events import AssetEvent, InMemoryEventStore

def test_event_store_roundtrip():
    store = InMemoryEventStore()
    saved = store.append(AssetEvent("zone_enter", 3, "loading-bay", 42))
    assert saved["track_id"] == 3
    assert len(store.list_events()) == 1
