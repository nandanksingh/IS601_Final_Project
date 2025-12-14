# ----------------------------------------------------------
# Author: Nandan Kumar
# Final Project: Report Logic Unit Tests
# File: tests/unit/test_reports_logic.py
# ----------------------------------------------------------
# Description:
# Tests pure aggregation logic for reporting features.
# These tests validate expected behavior for:
#   • Total calculation count
#   • Count per operation type
#   • Average operand values
# ----------------------------------------------------------

def summarize(calcs):
    """
    Helper used only for unit testing.
    Accepts a list of dicts: {type, a, b}
    Returns an analytics summary dict.
    """
    if not calcs:
        return {
            "total": 0,
            "by_type": {},
            "avg_a": 0.0,
            "avg_b": 0.0,
        }

    total = len(calcs)

    by_type = {}
    sum_a = sum(c["a"] for c in calcs)
    sum_b = sum(c["b"] for c in calcs)

    for c in calcs:
        op = c["type"]
        by_type[op] = by_type.get(op, 0) + 1

    avg_a = sum_a / total
    avg_b = sum_b / total

    return {
        "total": total,
        "by_type": by_type,
        "avg_a": round(avg_a, 2),
        "avg_b": round(avg_b, 2),
    }


# ----------------------------------------------------------
# Unit Test Cases
# ----------------------------------------------------------

def test_summary_empty_list():
    result = summarize([])
    assert result["total"] == 0
    assert result["avg_a"] == 0.0
    assert result["avg_b"] == 0.0
    assert result["by_type"] == {}


def test_summary_basic_values():
    data = [
        {"type": "add", "a": 5, "b": 2},
        {"type": "multiply", "a": 10, "b": 3},
        {"type": "add", "a": 1, "b": 1},
    ]

    result = summarize(data)

    assert result["total"] == 3
    assert result["avg_a"] == round((5 + 10 + 1) / 3, 2)
    assert result["avg_b"] == round((2 + 3 + 1) / 3, 2)
    assert result["by_type"]["add"] == 2
    assert result["by_type"]["multiply"] == 1
