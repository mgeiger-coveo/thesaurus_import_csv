#!/usr/bin/env python3
"""
transform_csv.py
Converts a headerless synonym CSV (one row = comma-separated terms)
into a Coveo thesaurus import CSV with the schema:
  definition, condition, description, feature, group, group_definition

Input format (no header row):
  POS, point of sale, retail sales data, scanner data, store sales

Output format:
  definition,condition,description,feature,group,group_definition
  "alias ""POS"", ""point of sale"", ""retail sales data"", ...",,,thesaurus,,
"""

import csv
import sys

# =============================================================================
# CONFIGURATION — edit these defaults to customise every output row
# =============================================================================
DEFAULT_CONDITION       = ""
DEFAULT_DESCRIPTION     = ""
DEFAULT_FEATURE         = "thesaurus"
DEFAULT_GROUP           = ""
DEFAULT_GROUP_DEFINITION = ""
# =============================================================================

TARGET_FIELDS = ["definition", "condition", "description", "feature", "group", "group_definition"]


# =============================================================================
# TRANSFORMATION — edit this function to change how the definition is built
#   `terms` is a list of stripped strings from one input row, e.g.:
#   ["POS", "point of sale", "retail sales data", "scanner data", "store sales"]
# =============================================================================
def quote_term(term: str) -> str:
    """
    Single-word terms  → "word"
    Multi-word terms   → "\"word word\""   (backslash-escaped inner quotes)
    This matches the Coveo thesaurus definition syntax used in Generative.csv.
    """
    if " " in term:
        return '"\\\"' + term + '\\\""'
    return f'"{term}"'


def transform_row(terms: list) -> dict:
    """
    Build one output row dict from a list of synonym terms.
    The first term becomes the alias; all terms appear in the definition.
    """
    if not terms:
        return None

    # Build: alias "TERM1", "\"multi word term\"", "TERM3", ...
    quoted = ", ".join(quote_term(t) for t in terms)
    definition = f"alias {quoted}"

    description = terms[0] + " synonyms and meaning"

    return {
        "definition":       definition,
        "condition":        DEFAULT_CONDITION,
        "description":      description,
        "feature":          DEFAULT_FEATURE,
        "group":            DEFAULT_GROUP,
        "group_definition": DEFAULT_GROUP_DEFINITION,
    }
# =============================================================================


def main():
    if len(sys.argv) != 3:
        print("Usage: python3 transform_csv.py input.csv output.csv")
        sys.exit(1)

    input_path  = sys.argv[1]
    output_path = sys.argv[2]

    rows_written = 0

    try:
        with (
            open(input_path,  encoding="utf-8", newline="") as infile,
            open(output_path, "w", encoding="utf-8", newline="") as outfile,
        ):
            reader = csv.reader(infile)
            writer = csv.DictWriter(
                outfile,
                fieldnames=TARGET_FIELDS,
                quoting=csv.QUOTE_MINIMAL,
                lineterminator="\n",
            )
            writer.writeheader()

            for source_row in reader:
                # Strip whitespace from each term; skip blank rows
                terms = [t.strip() for t in source_row if t.strip()]
                if not terms:
                    continue

                target_row = transform_row(terms)
                if target_row is None:
                    continue

                writer.writerow(target_row)
                rows_written += 1

    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except csv.Error as e:
        print(f"CSV error: {e}")
        sys.exit(1)

    print(f"Done — {rows_written} row(s) written to {output_path}")


if __name__ == "__main__":
    main()
