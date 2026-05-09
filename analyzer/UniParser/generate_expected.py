"""Generate expected_analyses.json from test words."""

import json
from test_utils import init_parser, extract_analysis_fields


def generate_expected_analyses(words):
    """Generate expected analyses for given words."""
    print("Initializing parser...")
    parser = init_parser()

    results = {}
    for word in words:
        print(f"Analyzing: {word}")
        analyses = parser.parse(word)
        results[word] = [extract_analysis_fields(ana, word) for ana in analyses]
        print(f"  Found {len(results[word])} analyses")

    return results


def main():
    # Add your test words here
    test_words = [
        'арых',
        'зэфэгубжыгъэ',
        'мэкIыжьы',
        'марие',
        'сыриш',
        'пае'
    ]

    results = generate_expected_analyses(test_words)

    with open('expected_analyses.json', 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    print(f"\nGenerated expected_analyses.json with {len(test_words)} words")


if __name__ == '__main__':
    main()
