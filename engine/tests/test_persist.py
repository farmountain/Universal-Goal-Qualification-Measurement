"""Persistence tests (Phase 5 proof-run wiring): state survives a
save/load round-trip with status, content hash and hash chain intact;
tampered state refuses to load."""

import json
import os
import tempfile
import unittest

from ugqm_engine import Engine, Status
from ugqm_engine.persist import load_engine, save_engine
from ugqm_engine.store import ChainBroken
from tests.test_engine import pilot_shaped_contract


class PersistenceTest(unittest.TestCase):
    def _engine(self):
        eng = Engine()
        c = eng.register(pilot_shaped_contract())
        eng.begin_qualification(c)
        eng.submit_gate1(c)
        return eng, c

    def test_round_trip_preserves_status_hash_and_chain(self):
        eng, c = self._engine()
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "state.json")
            save_engine(eng, path)
            loaded = load_engine(path)
        c2 = loaded.get(c.contract_id, c.version)
        self.assertEqual(c2.status, Status.GATE1_PENDING)
        self.assertEqual(c2.content_hash(), c.content_hash())
        self.assertTrue(loaded.store.verify_chain())
        self.assertEqual(len(loaded.store), len(eng.store))
        # Lifecycle continues from restored state.
        loaded.approve_gate1(c2, approver="goal-giver")
        self.assertEqual(c2.status, Status.FROZEN)

    def test_tampered_state_refuses_to_load(self):
        eng, _c = self._engine()
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "state.json")
            save_engine(eng, path)
            data = json.load(open(path))
            data["records"][0]["payload"]["version"] = 999
            json.dump(data, open(path, "w"))
            with self.assertRaises(ChainBroken):
                load_engine(path)


if __name__ == "__main__":
    unittest.main()
