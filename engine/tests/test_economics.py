"""Token economics wiring tests: mapping records, aggregation
arithmetic on synthetic rows, measured/unavailable labelling, dollar
upper-bound only with a named rate source."""

import unittest

from ugqm_engine import (
    Contract, Criterion, EconomicsRefused, Engine, GoalTuple,
    agent_mapping, build_economics_records, record_agent_mapping,
    record_economics, token_usage_sql,
)


def make_contract(cid="synthetic-economics"):
    return Contract(
        contract_id=cid, title="Economics", version=1,
        goal=GoalTuple("v", "b", "t", "m", "c", "e", "d"),
        criteria=[Criterion("C1", "s", "m", "e")])


MAPPING = [
    {"role": "executor", "slot": 5, "incarnation": 1, "agent_id": "agent-a"},
    {"role": "executor", "slot": 5, "incarnation": 2, "agent_id": "agent-b"},
    {"role": "verifier", "slot": 6, "incarnation": 1, "agent_id": "agent-c"},
]


class MappingTest(unittest.TestCase):
    def setUp(self):
        self.eng = Engine()
        self.contract = make_contract()

    def test_mapping_round_trip_multiple_incarnations(self):
        for entry in MAPPING:
            record_agent_mapping(self.eng, self.contract, **entry)
        self.assertEqual(agent_mapping(self.eng, self.contract), MAPPING)
        self.assertTrue(self.eng.store.verify_chain())

    def test_mapping_idempotent_and_rewrite_refused(self):
        record_agent_mapping(self.eng, self.contract, **MAPPING[0])
        again = record_agent_mapping(self.eng, self.contract, **MAPPING[0])
        self.assertEqual(again.seq, 0)
        with self.assertRaises(EconomicsRefused):
            record_agent_mapping(self.eng, self.contract, "executor", 5, 1,
                                 "agent-other")

    def test_mapping_validation(self):
        for args in [("bogus", 5, 1, "agent-a"),
                     ("executor", 0, 1, "agent-a"),
                     ("executor", 5, 0, "agent-a"),
                     ("executor", 5, 1, "bad id; DROP"),
                     ("executor", 5, 1, "")]:
            with self.assertRaises(EconomicsRefused):
                record_agent_mapping(self.eng, self.contract, *args)


class AggregationTest(unittest.TestCase):
    ROWS = [
        {"agent_id": "agent-a", "input_tokens": 100, "output_tokens": 10,
         "message_count": 2},
        {"agent_id": "agent-b", "input_tokens": 50, "output_tokens": 5,
         "message_count": 1},
        {"agent_id": "agent-c", "input_tokens": 200, "output_tokens": 20,
         "message_count": 3},
        {"agent_id": "agent-unrelated", "input_tokens": 999,
         "output_tokens": 999, "message_count": 1},
    ]

    def test_per_slot_and_run_totals(self):
        records = build_economics_records(MAPPING, self.ROWS, "2026-12-30")
        executor, verifier, total = records
        self.assertEqual((executor["input_tokens"],
                          executor["output_tokens"],
                          executor["message_count"]), (150, 15, 3))
        self.assertEqual(executor["agent_ids"], ["agent-a", "agent-b"])
        self.assertTrue(executor["measured"])
        self.assertIn("overhead", executor["note"])
        self.assertEqual((verifier["input_tokens"],
                          verifier["output_tokens"]), (200, 20))
        self.assertEqual((total["input_tokens"], total["output_tokens"]),
                         (350, 35))
        self.assertTrue(total["measured"])
        self.assertNotIn("usd_upper_bound", total)

    def test_raw_per_message_rows_aggregate(self):
        rows = [{"agent_id": "agent-a", "input_tokens": 60,
                 "output_tokens": 4},
                {"agent_id": "agent-a", "input_tokens": 40,
                 "output_tokens": 6}]
        records = build_economics_records(MAPPING[:1], rows, "t")
        self.assertEqual(records[0]["input_tokens"], 100)
        self.assertEqual(records[0]["message_count"], 2)

    def test_unavailable_never_zero_and_partial_labelled(self):
        rows = [r for r in self.ROWS if r["agent_id"] == "agent-a"]
        records = build_economics_records(MAPPING, rows, "t")
        executor, verifier, total = records
        self.assertFalse(executor["measured"])
        self.assertEqual(executor["availability"], "partial")
        self.assertEqual(executor["input_tokens"], 100)
        self.assertEqual(verifier["availability"], "unavailable")
        self.assertIsNone(verifier["input_tokens"])
        self.assertFalse(total["measured"])
        self.assertIn("measured subtotal", total["note"])

    def test_dollar_upper_bound_requires_named_rate_source(self):
        with self.assertRaises(EconomicsRefused):
            build_economics_records(
                MAPPING, self.ROWS, "t",
                rate={"input_per_million": 4, "output_per_million": 20})
        records = build_economics_records(
            MAPPING, self.ROWS, "t",
            rate={"input_per_million": 4, "output_per_million": 20,
                  "source": "docs pricing 2026-12-30"})
        total = records[-1]
        self.assertEqual(total["usd_upper_bound"],
                         round((350 * 4 + 35 * 20) / 1_000_000, 6))
        self.assertIn("upper bound", total["usd_note"])
        self.assertEqual(total["usd_rate_source"],
                         "docs pricing 2026-12-30")

    def test_sql_helper(self):
        sql = token_usage_sql(MAPPING)
        self.assertIn("agent.agent_message_token_usage", sql)
        for agent_id in ("agent-a", "agent-b", "agent-c"):
            self.assertIn(f"'{agent_id}'", sql)
        with self.assertRaises(EconomicsRefused):
            token_usage_sql([])
        with self.assertRaises(EconomicsRefused):
            token_usage_sql([{"agent_id": "x'; DROP TABLE t; --"}])

    def test_record_economics_appends_to_store(self):
        eng, contract = Engine(), make_contract()
        records = build_economics_records(MAPPING, self.ROWS, "t")
        appended = record_economics(eng, contract, records)
        self.assertEqual(len(appended), 3)
        stored = eng.store.find(contract.contract_id,
                                "economics_token_usage")
        self.assertEqual(stored[-1].payload["role"], "run_total")
        self.assertEqual(stored[-1].payload["input_tokens"], 350)
        self.assertTrue(eng.store.verify_chain())


if __name__ == "__main__":
    unittest.main()
