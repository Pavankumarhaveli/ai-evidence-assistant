"""Deterministic evidence rules. All patterns apply by control, never by case."""
import re

# Supporting and contradicting phrases for the positive question in each topic.
PATTERNS = {
    "erasure": (
        r"no (?:remaining )?(?:copies|versions)|all (?:copies|versions).{0,25}(?:removed|deleted|purged)|zero (?:copies|versions)",
        r"(?:retained|remaining|recoverable) (?:copy|version) (?:exists|found|remains)|not (?:removed|deleted|purged)|(?:still|remains) (?:present|recoverable)",
    ),
    "edit": (
        r"can (?:edit|modify|write)|(?:write|edit) (?:permission|access) (?:is )?(?:allowed|granted)|read.write access",
        r"cannot (?:edit|modify|write)|read.only|(?:write|edit) (?:permission|access) (?:is )?(?:denied|blocked)|editing disabled",
    ),
    "patch": (
        r"(?:installed|applied|patched) (?:on |across )?(?:all|every)|(?:every|all) .{0,40}(?:patched|installed|updated)",
        r"not installed|(?:patch|\w+-\d+) (?:is )?(?:missing|absent)|unpatched|still vulnerable|failed installation",
    ),
    "coverage": (
        r"(?:reporting|heartbeat\w* received) (?:from |on )?(?:all|every)|(?:all|every) .{0,50}(?:reporting|sending heartbeats)",
        r"missing (?:agent )?heartbeat|(?:not|stopped) reporting|no (?:agent )?heartbeat|offline agent",
    ),
    "signer": (
        r"only (?:the )?(?:new|replacement) key|(?:new|replacement) key.{0,30}(?:sole|only) (?:active )?signer",
        r"(?:old|previous|retired) key (?:is |still )?(?:used|active|signing|signs)|signed (?:with|by) (?:the )?(?:previous|old) key|both keys are active",
    ),
    "read": (
        r"guest.{0,35}(?:can read|read access|granted read|can view)",
        r"no guest.{0,40}(?:read|view)|guest.{0,30}(?:cannot read|denied|cannot view)|zero guest readers",
    ),
}
UNCERTAIN = r"\b(?:planned|scheduled|pending|proposed|unconfirmed|not verified|unable to verify|requested|not yet checked)\b"


def classify(topic, record):
    text = record["text"].casefold()
    if re.search(UNCERTAIN, text):
        return "unknown"
    positive, negative = PATTERNS[topic]
    if re.search(negative, text):
        return "no"
    if re.search(positive, text):
        return "yes"
    return "unknown"
