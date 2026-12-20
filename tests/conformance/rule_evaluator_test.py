import unittest

from app.conformance.evaluator import evaluate_rule
from app.conformance.parser import parse_rule
from app.conformance.rules import StartsWith, EndsWith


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
