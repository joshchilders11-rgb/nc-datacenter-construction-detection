"""The parts of the test-negative draw that are new in version 2 (the matching
rules themselves are version 1's and are tested in tests/test_random_parcels.py)."""

import random_parcels as rp
import sample_test_negatives as stn


def test_seed_is_new_and_two_negatives_are_drawn_per_positive():
    assert stn.SEED == 20261214 and stn.SEED != rp.SEED
    assert stn.N_PER_SITE == 2


def test_parcels_in_a_data_center_inventory_are_skipped_and_counted():
    counters = {"skipped_inventory": 0}
    cands = [{"id": "111"}, {"id": 222}, {"id": "333"}]
    kept = list(stn.skip_inventory(cands, {"222", "333"}, counters))
    assert [c["id"] for c in kept] == ["111"]
    assert counters["skipped_inventory"] == 2


def test_skipping_is_lazy_so_land_cover_is_not_read_for_parcels_never_reached():
    seen = []

    def stream():
        for i in ("a", "b", "c"):
            seen.append(i)
            yield {"id": i}

    it = stn.skip_inventory(stream(), set(), {"skipped_inventory": 0})
    next(it)
    assert seen == ["a"]
