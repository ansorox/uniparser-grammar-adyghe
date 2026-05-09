"""Tests for the morphological analyzer."""

import json
import sys
from test_utils import init_parser


def has_expected_analysis(parser, word, expected):
    """Check if word has at least one analysis matching expected criteria."""
    analyses = parser.parse(word)
    for ana in analyses:
        if all(getattr(ana, field, None) == value for field, value in expected.items()):
            return True
    return False


def run_tests(test_data):
    """Run all tests from test data dictionary."""
    print("Initializing parser...")
    parser = init_parser()

    print("\nRUNNING TESTS")
    print("=" * 60)

    passed = total = 0

    for word, expected_analyses in test_data.items():
        print(f"\nTesting: {word}")

        for expected in expected_analyses:
            criteria = {k: v for k, v in expected.items() if k != 'wf'}

            total += 1
            if has_expected_analysis(parser, word, criteria):
                passed += 1
                print(f"  ✓ {expected.get('lemma', '?')} ({expected.get('gramm', '?')})")
            else:
                print(f"  ✗ {expected.get('lemma', '?')} ({expected.get('gramm', '?')})")

    print("\n" + "=" * 60)
    print(f"RESULTS: {passed}/{total} passed")
    print("=" * 60)

    return passed == total


def main():
    with open('expected_analyses.json', encoding='utf-8') as f:
        test_data = json.load(f)

    all_passed = run_tests(test_data)
    sys.exit(0 if all_passed else 1)


if __name__ == '__main__':
    main()
