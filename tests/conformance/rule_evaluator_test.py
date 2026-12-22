import unittest

from app.conformance.evaluator import evaluate_rule
from app.conformance.parser import parse_rule
from app.conformance.rules import (
    StartsWith,
    EndsWith,
    EventuallyFollows,
    DirectlyFollows,
)


class TestRuleEvlauator(unittest.TestCase):

    def test_evaluate_start_with_rule_returns_true(self):
        rule = StartsWith("Register")
        trace = ["Register", "Repair", "Archive"]
        self.assertTrue(evaluate_rule(rule, trace))

    def test_evaluate_start_with_rule_with_wrong_first_activity(self):
        rule = StartsWith("Register")
        trace = ["Repair", "Register", "Archive"]
        self.assertFalse(evaluate_rule(rule, trace))

    def test_evaluate_start_with_rule_with_single_matching_activity(self):
        rule = StartsWith("Register")
        trace = ["Register"]
        self.assertTrue(evaluate_rule(rule, trace))

    def test_evaluate_start_with_rule_with_single_nonmatching_activity(self):
        rule = StartsWith("Register")
        trace = ["Repair"]
        self.assertFalse(evaluate_rule(rule, trace))

    def test_evaluate_start_with_rule_with_empty_trace(self):
        rule = StartsWith("Register")
        trace = []
        self.assertFalse(evaluate_rule(rule, trace))

    def test_evaluate_parsed_starts_with_rule(self):
        rule = parse_rule('STARTS_WITH("Register")')
        trace = ["Register", "Repair", "Archive"]
        self.assertTrue(evaluate_rule(rule, trace))

    def test_evaluate_ends_with_rule_returns_true(self):
        rule = EndsWith("Archive")
        trace = ["Register", "Repair", "Archive"]
        self.assertTrue(evaluate_rule(rule, trace))

    def test_evaluate_ends_with_rule_with_wrong_last_activity(self):
        rule = EndsWith("Archive")
        trace = ["Register", "Archive", "Repair"]
        self.assertFalse(evaluate_rule(rule, trace))

    def test_evaluate_ends_with_rule_with_single_matching_activity(self):
        rule = EndsWith("Archive")
        trace = ["Archive"]
        self.assertTrue(evaluate_rule(rule, trace))

    def test_evaluate_ends_with_rule_with_empty_trace(self):
        rule = EndsWith("Archive")
        trace = []
        self.assertFalse(evaluate_rule(rule, trace))

    def test_evaluate_parsed_ends_with_rule(self):
        rule = parse_rule('ENDS_WITH("Archive")')
        trace = ["Register", "Repair", "Archive"]
        self.assertTrue(evaluate_rule(rule, trace))

    def test_evaluate_unsupported_rule_raises_exception(self):
        with self.assertRaises(TypeError):
            evaluate_rule(object(), ["Archive"])

    def test_evaluate_eventually_follows_rule_return_ture(self):
        rule = EventuallyFollows("Repair", "Test")
        trace = ["Repair", "Invoice", "Test"]
        self.assertTrue(evaluate_rule(rule, trace))

    def test_evaluate_eventually_follows_rule_without_second_activity(self):
        rule = EventuallyFollows("Repair", "Test")
        trace = ["Repair", "Invoice", "Archive"]
        self.assertFalse(evaluate_rule(rule, trace))

    def test_evaluqte_eventually_follow_rule_with_second_activity_before_first(self):
        rule = EventuallyFollows("Repair", "Test")
        trace = ["Test", "Repair", "Archive"]
        self.assertFalse(evaluate_rule(rule, trace))

    def test_evaluate_eventually_follows_rule_with_repaeted_first_activity(self):
        rule = EventuallyFollows("Repair", "Test")
        trace = ["Repair", "Repair", "Test"]
        self.assertTrue(evaluate_rule(rule, trace))

    def test_evaluate_eventualy_follows_rule_with_unfulfiled_occurrence(self):
        rule = EventuallyFollows("Repair", "Test")
        trace = ["Repair", "Test", "Repair", "Archive"]
        self.assertFalse(evaluate_rule(rule, trace))

    def test_evaluate_eventually_follow_rule_without_first_activtiy(self):
        rule = EventuallyFollows("Repair", "Test")
        trace = ["Register", "Archive"]
        self.assertTrue(evaluate_rule(rule, trace))

    def test_evaluate_eventually_follow_rule_with_empty_trace(self):
        rule = EventuallyFollows("Repair", "Test")
        trace = []
        self.assertTrue(evaluate_rule(rule, trace))

    def test_evaluate_eventually_follows_rule_with_same_activities(self):
        rule = EventuallyFollows("Repair", "Repair")
        trace = ["Repair", "Repair"]
        self.assertFalse(evaluate_rule(rule, trace))

    def test_evaluate_parsed_eventually_follow_rule(self):
        rule = parse_rule('EVENTUALLY_FOLLOWS("Repair", "Test")')
        trace = ["Register", "Repair", "Invoice", "Test"]
        self.assertTrue(evaluate_rule(rule, trace))

    def test_evaluate_unsupported_rule_with_empty_trace_raises_exception(self):
        with self.assertRaises(TypeError):
            evaluate_rule(object(), [])

    def test_evaluate_follows_rule_returns_ture(self):
        rule = DirectlyFollows("Repair", "Test")
        trace = ["Repair", "Test", "Archive"]
        self.assertTrue(evaluate_rule(rule, trace))

    def test_evaluate_directly_follows_rule_with_intervening_activity(self):
        rule = DirectlyFollows("Repair", "Test")
        trace = ["Repair", "Invoice", "Test"]
        self.assertFalse(evaluate_rule(rule, trace))

    def test_evaluate_directly_follows_rule_with_first_activity_at_end(self):
        rule = DirectlyFollows("Repair", "Test")
        trace = ["Register", "Repair"]
        self.assertFalse(evaluate_rule(rule, trace))

    def test_evaluate_directly_follows_rule_with_repeated_matching_activities(self):
        rule = DirectlyFollows("Repair", "Test")
        trace = ["Repair", "Test", "Repair", "Test"]
        self.assertTrue(evaluate_rule(rule, trace))

    def test_evaluate_directly_follows_rule_with_unfulfilled_occurrence(self):
        rule = DirectlyFollows("Repair", "Test")
        trace = ["Repair", "Test", "Repair", "Archive"]
        self.assertFalse(evaluate_rule(rule, trace))

    def test_evaluate_directly_follows_rule_without_first_activity(self):
        rule = DirectlyFollows("Repair", "Test")
        trace = ["Register", "Archive"]
        self.assertTrue(evaluate_rule(rule, trace))

    def test_evaluate_directly_follows_rule_with_empty_trace(self):
        rule = DirectlyFollows("Repair", "Test")
        trace = []
        self.assertTrue(evaluate_rule(rule, trace))

    def test_evaluate_directly_follows_rule_with_same_activities(self):
        rule = DirectlyFollows("Repair", "Repair")
        trace = ["Repair", "Repair"]
        self.assertFalse(evaluate_rule(rule, trace))

    def test_evaluate_parsed_directly_follows_rule(self):
        rule = parse_rule('DIRECTLY_FOLLOWS("Repair", "Test")')
        trace = ["Register", "Repair", "Test", "Archive"]
        self.assertTrue(evaluate_rule(rule, trace))
