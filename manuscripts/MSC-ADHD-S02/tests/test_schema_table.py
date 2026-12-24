"""Check the manuscript's descriptive table against its pinned schema."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROW = re.compile(r"^\\nolinkurl\{([^}]+)\} & (.*?) & (yes|no) & (.*?) \\\\$")


def selected_constraint(spec):
    """Match the table's selected (not exhaustive) constraint summary."""
    if "const" in spec:
        return f"const: {spec['const']}"
    if "enum" in spec:
        return f"enum ({len(spec['enum'])})"
    if "minLength" in spec:
        return f"min. length {spec['minLength']}"
    if "minimum" in spec:
        return f"min. {spec['minimum']}"
    if "maximum" in spec:
        return f"max. {spec['maximum']}"
    if spec.get("uniqueItems"):
        return "unique items"
    if "properties" in spec:
        return "nested object"
    return "---"


def expected_rows(schema):
    required = set(schema["required"])
    result = []
    for field, spec in schema["properties"].items():
        typ = spec["type"]
        label = " / ".join(typ) if isinstance(typ, list) else typ
        result.append((field, label, "yes" if field in required else "no",
                       selected_constraint(spec)))
    return result


def read_rows(table):
    rows = []
    for line in table.splitlines():
        if line.startswith(r"\nolinkurl"):
            match = ROW.fullmatch(line)
            if match is None:
                raise ValueError(f"Unrecognized schema-table row: {line}")
            rows.append(match.groups())
    return rows


class SchemaTableTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads((ROOT / "contracts/schemas/recovery_event.schema.json").read_text(encoding="utf-8"))
        cls.table = (ROOT / "tables/schema_fields.tex").read_text(encoding="utf-8")

    def test_inventory(self):
        actual = read_rows(self.table)
        self.assertEqual(len(actual), 41)
        self.assertEqual(sum(row[2] == "yes" for row in actual), 32)
        self.assertEqual(actual, expected_rows(self.schema))

    def test_schema_version(self):
        version = self.schema["properties"]["schema_version"]["const"]
        self.assertEqual(version, "0.6.0")
        self.assertIn(f"(v{version})", self.table)

    def test_detect_changed_requirement_and_constraint(self):
        expected = expected_rows(self.schema)
        wrong_req = self.table.replace("string & yes & const: 0.6.0", "string & no & const: 0.6.0", 1)
        wrong_bound = self.table.replace("integer & yes & min. 1", "integer & yes & min. 0", 1)
        self.assertNotEqual(read_rows(wrong_req), expected)
        self.assertNotEqual(read_rows(wrong_bound), expected)


if __name__ == "__main__":
    unittest.main()
