# Coveo Thesaurus CSV Import Tool

Converts a simple synonym CSV into the format required for Coveo thesaurus bulk import.

## Input format

A headerless CSV where each row is a comma-separated list of synonym terms. The first term is used as the alias label.

```
SKU, stock keeping unit, item, product variant, assortment item
UPC, universal product code, barcode, gtin, product code
Brand, brand name, manufacturer brand
```

## Output format

A CSV with the Coveo thesaurus import schema:

```
definition,condition,description,feature,group,group_definition
"alias ""SKU"", ""stock keeping unit"", ...",,,thesaurus,,
```

- Single-word terms are quoted as `"word"`
- Multi-word terms are quoted as `"\"word word\""`
- The `feature` column is set to `thesaurus` by default

## Usage

```bash
python3 transform_csv.py input.csv output.csv
```

**Example:**

```bash
python3 transform_csv.py sample_csv/niq.csv processed_niq.csv
```

## Configuration

Edit the constants at the top of `transform_csv.py` to customize default column values:

```python
DEFAULT_CONDITION        = ""
DEFAULT_DESCRIPTION      = ""
DEFAULT_FEATURE          = "thesaurus"
DEFAULT_GROUP            = ""
DEFAULT_GROUP_DEFINITION = ""
```

## Sample files

The `sample_csv/` directory contains example input files:

| File | Description |
|------|-------------|
| `niq.csv` | NIQ / retail data industry terms |
| `retail.csv` | General retail synonym terms |
| `Generative.csv` | Generative AI / LLM terminology |
