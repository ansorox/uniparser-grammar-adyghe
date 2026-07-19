"""Tests for the morphological analyzer."""

import sys
import grammar
import morph_parser


def init_parser():
    """Initialize and configure the morphological parser."""
    g = grammar.Grammar(verbose=False)
    g.load_stem_conversions(['../stem_conversions.txt'])
    g.load_paradigms(['../paradigms.txt'], compileParadigms=False)
    g.load_lexemes(['../lexemes.txt'])
    g.load_lex_rules(['../lex_rules.txt'])
    g.load_derivations(['../derivations.txt'])
    g.load_clitics(['../clitics.txt'])
    g.load_bad_analyses(['../bad_analyses.txt'])
    g.compile_all()

    parser = morph_parser.Parser(verbose=0, parsingMethod='fst')
    parser.fill_stems()
    parser.fill_affixes()
    return parser


def has_lemma(parser, word, lemma):
    """Check if word has at least one analysis with the specified lemma."""
    return any(getattr(ana, 'lemma', None) == lemma for ana in parser.parse(word))


def has_gloss(parser, word, gloss):
    """Check if word has at least one analysis with the specified gloss."""
    return any(getattr(ana, 'gloss', None) == gloss for ana in parser.parse(word))


def lacks_analysis(parser, word, excluded):
    """Check that word does NOT have any analysis matching excluded criteria.    """
    return not any(
        all(getattr(ana, field, None) == value for field, value in excluded.items())
        for ana in parser.parse(word)
    )


def run_tests(parser, test_cases, test_func, test_name):
    """Run tests with a given test function and print results."""
    passed = 0
    for test_case in test_cases:
        if test_func(parser, *test_case):
            passed += 1
        else:
            print(f"✗ {test_name}: {test_case}")

    if passed == len(test_cases):
        print(f"✓ {test_name}: {passed}/{len(test_cases)}")
    return passed == len(test_cases)


def test_lemmas():
    """Test that specific lemmas exist for word forms."""
    parser = init_parser()
    test_cases = [
        ("марие", "Марие"),
        ("мэкIыжьы", "кIын"),
        ("сыриш", "шын"),
        ("арых", "хын"),
    ]
    return run_tests(parser, test_cases, has_lemma, "LEMMA TESTS")


def test_glosses():
    """Test that specific glosses exist for word forms."""
    parser = init_parser()
    test_cases = [
        ("арых", "STEM-PRED-PL"),
        ("зэфэгубжыгъэ", "REC.IO-BEN-STEM-PST"),
        ("мэкIыжьы", "DYN-STEM-RE"),
        ("дахэрэкIэ", "STEM-COORD-INS"),
        ("амылъэгъугъакъомэ", "3PL.ERG-NEG-STEM-PST-APPR-COND"),
        # ("тыри", "LOC-3SG.ERG"),
        # ("тыри", "1PL.ABS-DAT/LOC"),
        # ("тыри", "1PL.ABS-DAT"),
        # ("тыри", "1PL.ABS-LOC"),
        # ("хигъэкIыгъакъомэ", "APPR-COND"),
        # ("пшIыкъон", "APPR-MOD"),
    ]
    return run_tests(parser, test_cases, has_gloss, "GLOSS TESTS")


def test_excluded_analyses():
    """Test that specific analyses do NOT exist for word forms."""
    parser = init_parser()
    test_cases = [
        ("марие", {"lemma": "кIын"}),
        ("зэфэгубжыгъэ", {"gloss": "RFL.IO"}),
        ("зэфэгубжыгъэ", {"gloss": "REL.IO"}),
        ("мэкIыжьы", {"lemma": "[кIын]"}),
        ("тыри", {"gloss": "LOC-LOC"}),
    ]
    return run_tests(parser, test_cases, lacks_analysis, "EXCLUSION TESTS")


def main():
    """Run all tests and report overall results."""
    all_passed = all([
        test_lemmas(),
        test_glosses(),
        test_excluded_analyses()
    ])
    sys.exit(0 if all_passed else 1)

if __name__ == '__main__':
    main()
