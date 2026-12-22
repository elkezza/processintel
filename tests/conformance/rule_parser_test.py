import json
import unittest

from lark.exceptions import UnexpectedInput

from app.conformance.parser import StartsWith, parse_rule
from app.conformance.rules import EndsWith, EventuallyFollows, DirectlyFollows


class TestRuleParser(unittest.TestCase):

    def test_parse_starts_with_rule_returns_rule_object(self):
        parsed_rule = parse_rule('STARTS_WITH("Register")')
        self.assertEqual(parsed_rule, StartsWith("Register"))

    def test_parse_rule_with_multiword_activity(self):
        parsed_rule = parse_rule('STARTS_WITH("Archive Repair")')
        self.assertEqual(parsed_rule.activity, "Archive Repair")

    def test_parse_rule_with_escaped_quotes(self):
        parsed_rule = parse_rule(r'STARTS_WITH("Repair \"Simple\"")')
        self.assertEqual(parsed_rule.activity, 'Repair "Simple"')

    def test_parse_rule_without_quotes_raises_exception(self):
        with self.assertRaises(UnexpectedInput):
            parse_rule("STARTS_WITH(Register)")

    def test_parse_rule_with_invalid_escape_raises_exception(self):
        with self.assertRaises(json.JSONDecodeError):
            parse_rule(r'STARTS_WITH("Repair\q")')

    def test_parse_ends_with_rule_returns_rule_object(self):
        parsed_rule = parse_rule('ENDS_WITH("Archive")')
        self.assertEqual(parsed_rule, EndsWith("Archive"))

    def test_parse_eventually_follows_rule_returns_rule_object(self):
        rule = parse_rule('EVENTUALLY_FOLLOWS("Repair", "Test")')
        self.assertEqual(rule, EventuallyFollows("Repair", "Test"))

    def test_parse_eventually_follows_rule_with_invalid_second_activity(self):
        with self.assertRaises(json.JSONDecodeError):
            parse_rule(r'EVENTUALLY_FOLLOWS("Repair", "Test\q")')

    def test_parse_dirly_follows_rule_returns_rule_object(self):
        parsed_rule = parse_rule('DIRECTLY_FOLLOWS("Repair", "Test")')
        self.assertEqual(parsed_rule, DirectlyFollows("Repair", "Test"))

    def test_parse_dirly_follows_rule_with_invalid_second_activity(self):
        with self.assertRaises(json.JSONDecodeError):
            parse_rule(r'DIRECTLY_FOLLOWS("Repair", "Test\q")')
