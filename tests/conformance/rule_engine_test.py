import unittest
from importlib.resources import files
from lark import Lark
from lark.exceptions import UnexpectedInput


class TestRuleGrammar(unittest.TestCase):

    def setUp(self):
        # load the grammar und initialize the parser
        grammar_file = files("app.conformance").joinpath("grammar.lark")
        rule_grammar = grammar_file.read_text(encoding="utf-8")
        self.parser = Lark(rule_grammar, parser="lalr")

    def test_parse_valid_starts_with_rule(self):
        parse_tree = self.parser.parse('STARTS_WITH("Register")')
        self.assertEqual(parse_tree.data, "starts_with")

    def test_parse_rule_with_whitespace(self):
        parse_tree = self.parser.parse('STARTS_WITH ( "Register" )')
        self.assertEqual(parse_tree.data, "starts_with")

    def test_parse_rule_without_quotes_raises_exception(self):
        with self.assertRaises(UnexpectedInput):
            self.parser.parse("STARTS_WITH(Register)")

    def test_parse_valid_ends_with_rule(self):
        parse_tree = self.parser.parse('ENDS_WITH("Archive")')
        self.assertEqual(parse_tree.data, "ends_with")

    def test_parse_end_without_quotes_raises_exception(self):
        with self.assertRaises(UnexpectedInput):
            self.parser.parse("ENDS_WITH(Archive)")

    def test_parse_valid_eventually_follows_rule(self):
        parse_tree = self.parser.parse('EVENTUALLY_FOLLOWS("Repair", "Test")')
        self.assertEqual(parse_tree.data, "eventually_follows")

    def test_parse_eventualy_follow_rule_with_missing_argument(self):
        with self.assertRaises(UnexpectedInput):
            self.parser.parse('EVENTUALLY_FOLLOWS("Repair")')

    def test_parse_valid_directly_follows_rule(self):
        parse_tree = self.parser.parse('DIRECTLY_FOLLOWS("Repair", "Test")')
        self.assertEqual(parse_tree.data, "directly_follows")

    def test_parse_dirly_follows_rule_with_missing_argument(self):
        with self.assertRaises(UnexpectedInput):
            self.parser.parse('DIRECTLY_FOLLOWS("Repair")')
