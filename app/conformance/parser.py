import json
from dataclasses import dataclass
from importlib.resources import files

from lark import Lark


@dataclass(frozen=True)
class StartsWith:
    """Represents a constraint on the first activity of a trace.

    Attributes
    ----------
    activity : str
        The required first activity.
    """

    activity: str


# Load the grammar and initialize the rule parser.
grammar_file = files("app.conformance").joinpath("grammar.lark")
rule_grammar = grammar_file.read_text(encoding="utf-8")
_rule_parser = Lark(rule_grammar, parser="lalr")


def parse_rule(rule_text: str) -> StartsWith:
    """Parse a textual conformance rule.

    Parameters
    ----------
    rule_text : str
        The textual rule expression.

    Returns
    -------
    StartsWith
        The parsed start activity constraint.

    Raises
    ------
    lark.exceptions.UnexpectedInput
        If the rule does not follow the grammar.
    json.JSONDecodeError
        If the quoted activity name contains invalid JSON syntax.
    """
    parse_tree = _rule_parser.parse(rule_text)
    activity_token = parse_tree.children[0]
    activity = json.loads(str(activity_token))
    return StartsWith(activity)
