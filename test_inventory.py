import io
import json
import unittest
from collections import namedtuple
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from inventory import collect_inventory, main


class InventoryTests(unittest.TestCase):
    def test_inventory_uses_only_expected_fields(self):
        usage = namedtuple("Usage", "total used free")(100, 25, 75)
        with (
            patch("inventory.shutil.disk_usage", return_value=usage) as disk,
            patch("inventory.platform.system", return_value="Linux"),
            patch("inventory.platform.machine", return_value="x86_64"),
            patch("inventory.platform.python_version", return_value="3.12.0"),
            patch("inventory.os.cpu_count", return_value=None),
        ):
            actual = collect_inventory(Path("private-path"))
        disk.assert_called_once_with(Path("private-path"))
        self.assertEqual(
            actual,
            {
                "schema_version": 1,
                "system": {
                    "os": "Linux",
                    "architecture": "x86_64",
                    "python": "3.12.0",
                },
                "cpu": {"logical_count": None},
                "disk": {"total_bytes": 100, "used_bytes": 25, "free_bytes": 75},
            },
        )

    def test_cli_prints_json_to_stdout(self):
        with patch("inventory.collect_inventory", return_value={"schema_version": 1}):
            output = io.StringIO()
            with redirect_stdout(output):
                self.assertEqual(main(["--disk-path", "."]), 0)
        self.assertEqual(json.loads(output.getvalue()), {"schema_version": 1})

    def test_inaccessible_disk_does_not_expose_path(self):
        with patch(
            "inventory.shutil.disk_usage", side_effect=OSError("private-path")
        ):
            error, output = io.StringIO(), io.StringIO()
            with redirect_stderr(error), redirect_stdout(output):
                self.assertEqual(main(["--disk-path", "private-path"]), 1)
        self.assertIn("Cannot read disk usage", error.getvalue())
        self.assertNotIn("private-path", error.getvalue())
        self.assertEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
