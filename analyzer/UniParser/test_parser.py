"""Tests for the morphological analyzer."""

import sys
from test_utils import init_parser


def has_lemma(parser, word, lemma):
    """Check if word has at least one analysis with the specified lemma."""
    analyses = parser.parse(word)
    for ana in analyses:
        if getattr(ana, 'lemma', None) == lemma:
            return True
    return False


def has_gloss(parser, word, gloss):
    """Check if word has at least one analysis with the specified gloss."""
    analyses = parser.parse(word)
    for ana in analyses:
        if getattr(ana, 'gloss', None) == gloss:
            return True
    return False


def lacks_analysis(parser, word, excluded):
    """Check that word does NOT have any analysis matching excluded criteria.

    Args:
        parser: The morphological parser
        word: The word form to analyze
        excluded: Dictionary with fields that should NOT appear together in any analysis
                 (e.g., {'lemma': 'xyz'} or {'gloss': 'STEM-PST'})

    Returns:
        True if no analysis matches the excluded criteria, False otherwise
    """
    analyses = parser.parse(word)
    for ana in analyses:
        if all(getattr(ana, field, None) == value for field, value in excluded.items()):
            return False
    return True


def run_simple_tests(parser, test_cases, test_func, test_name):
    """Run simple tests with a given test function."""
    print(f"\n{test_name}")
    print("=" * 60)

    passed = 0
    for test_case in test_cases:
        if test_func(parser, *test_case[:-1]):
            passed += 1
            print(f"  ✓ {test_case[-1]}")
        else:
            print(f"  ✗ {test_case[-1]}")

    print(f"\n{passed}/{len(test_cases)} passed")
    print("=" * 60)
    return passed == len(test_cases)


def test_lemmas():
    """Test that specific lemmas exist for word forms."""
    parser = init_parser()

    test_cases = [
        ("марие", "Марие", "'марие' has lemma 'Марие'"),
        ("зэфэгубжыгъэ", "губжын", "'зэфэгубжыгъэ' has lemma 'губжын'"),
        ("мэкIыжьы", "кIын", "'мэкIыжьы' has lemma 'кIын'"),
        ("сыриш", "шын", "'сыриш' has lemma 'шын'"),
        ("арых", "хын", "'арых' has lemma 'хын'"),
    ]

    return run_simple_tests(parser, test_cases, has_lemma, "LEMMA TESTS")


def test_glosses():
    """Test that specific glosses exist for word forms."""
    parser = init_parser()

    test_cases = [
        ("арых", "STEM-PRED-PL", "'арых' has gloss 'STEM-PRED-PL'"),
        ("зэфэгубжыгъэ", "REC.IO-BEN-STEM-PST", "'зэфэгубжыгъэ' has gloss 'REC.IO-BEN-STEM-PST'"),
        ("мэкIыжьы", "DYN-STEM-RE", "'мэкIыжьы' has gloss 'DYN-STEM-RE'"),
        ("марие", "STEM", "'марие' has gloss 'STEM'"),
        ("сыриш", "1SG.ABS-POSS-STEM", "'сыриш' has gloss '1SG.ABS-POSS-STEM'"),
    ]

    return run_simple_tests(parser, test_cases, has_gloss, "GLOSS TESTS")


def test_excluded_analyses():
    """Test that specific analyses do NOT exist for word forms."""
    parser = init_parser()

    test_cases = [
        ("марие", {"lemma": "кIын"}, "'марие' should not have lemma 'кIын'"),
        ("марие", {"gloss": "STEM-PST"}, "'марие' should not have gloss 'STEM-PST'"),
        ("зэфэгубжыгъэ", {"lemma": "хын"}, "'зэфэгубжыгъэ' should not have lemma 'хын'"),
        ("арых", {"lemma": "губжын"}, "'арых' should not have lemma 'губжын'"),
    ]

    return run_simple_tests(parser, test_cases, lacks_analysis, "EXCLUSION TESTS")


def main():
    results = [
        test_lemmas(),
        test_glosses(),
        test_excluded_analyses()
    ]

    all_passed = all(results)
    print("\n" + "=" * 60)
    print(f"OVERALL: {'ALL TESTS PASSED' if all_passed else 'SOME TESTS FAILED'}")
    print("=" * 60)

    sys.exit(0 if all_passed else 1)


if __name__ == '__main__':
    main()
