import json
from importlib.resources import files

from lark import Lark, UnexpectedInput
from app.conformance.rules import (
    StartsWith,
    EndsWith,
    EventuallyFollows,
    DirectlyFollows,
)

# Load the grammar and initialize the rule parser.
grammar_file = files("app.conformance").joinpath("grammar.lark")
rule_grammar = grammar_file.read_text(encoding="utf-8")
_rule_parser = Lark(rule_grammar, parser="lalr")


def parse_rule(
    rule_text: str,
) -> StartsWith | EndsWith | EventuallyFollows | DirectlyFollows:
    """Parse a textual conformance rule.

    Parameters
    ----------
    rule_text : str
        The textual rule expression.

    Returns
    -------
    StartsWith | EndsWith | EventuallyFollows | DirectlyFollows
        The parsed conformance rule.

    Raises
    ------
    lark.exceptions.UnexpectedInput
        If the rule does not follow the grammar.
    json.JSONDecodeError
        If the quoted activity name contains invalid JSON syntax.
    value error
        If the parsed tule is not supported.
    """
    parse_tree = _rule_parser.parse(rule_text)
    activity_token = parse_tree.children[0]
    activity = json.loads(str(activity_token))

    if parse_tree.data == "starts_with":
        return StartsWith(activity)
    if parse_tree.data == "ends_with":
        return EndsWith(activity)
    if parse_tree.data == "eventually_follows":
        second_activity = json.loads(str(parse_tree.children[1]))
        return EventuallyFollows(activity, second_activity)
    if parse_tree.data == "directly_follows":
        second_activity = json.loads(str(parse_tree.children[1]))
        return DirectlyFollows(activity, second_activity)

    raise ValueError(f"Unexpected input in rule {parse_tree.data}")
