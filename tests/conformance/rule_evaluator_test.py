import unittest
from app.conformance.evaluator import evaluate_rule
from app.conformance.parser import StartsWith, parse_rule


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
