import unittest

from pydantic import ValidationError

from agrat.application import RuntimeStatus, get_runtime_status


class RuntimeStatusTests(unittest.TestCase):
    def test_status_is_explicitly_non_production(self) -> None:
        status = get_runtime_status()

        self.assertEqual(status.phase, "FOUNDATION")
        self.assertFalse(status.implementation_ready)
        self.assertFalse(status.case_storage_available)
        self.assertFalse(status.evidence_acquisition_available)

    def test_status_model_is_immutable(self) -> None:
        status = RuntimeStatus()

        with self.assertRaises(ValidationError):
            status.phase = "PRODUCTION"  # type: ignore[misc]


if __name__ == "__main__":
    unittest.main()
