"""Shared utilities for testing the morphological analyzer."""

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


def extract_analysis_fields(analysis, word):
    """Extract relevant fields from an analysis object."""
    return {
        'wf': word,
        'lemma': getattr(analysis, 'lemma', ''),
        'gramm': getattr(analysis, 'gramm', ''),
        'gloss': getattr(analysis, 'gloss', ''),
        'wfGlossed': getattr(analysis, 'wfGlossed', '')
    }
