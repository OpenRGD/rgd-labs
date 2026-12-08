"""Offline projection checks for the experimental ONVIF discovery probe."""
import sys
import unittest
from pathlib import Path
from unittest.mock import Mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from onvif_probe import bounds, discover, space_summary


class DiscoveryTests(unittest.TestCase):
    def test_numeric_bounds_and_missing_values(self):
        self.assertEqual(bounds({"Min": -1, "Max": 1}), {"min": -1, "max": 1})
        for v in (None, {"Min": True, "Max": 1}, {"Min": 2, "Max": 1},
                  {"Min": float("nan"), "Max": 1}):
            self.assertIsNone(bounds(v))

    def test_nonstandard_uri_is_redacted(self):
        node = {"SupportedPTZSpaces": {"ContinuousPanTiltVelocitySpace": [
            {"URI": "http://private.invalid/endpoint", "XRange": {"Min": -1, "Max": 1}}
        ]}}
        spaces = space_summary(node)["ContinuousPanTiltVelocitySpace"]
        self.assertIsNone(spaces[0]["standard_space_uri"])

    def test_allowlisted_operations_and_serial_exclusion(self):
        client = Mock()
        client.devicemgmt.return_value.GetDeviceInformation.return_value = {
            "Model": "synthetic", "SerialNumber": "never-report"
        }
        client.media.return_value.GetProfiles.return_value = []
        client.ptz.return_value.GetNodes.return_value = []
        client.ptz.return_value.GetConfigurations.return_value = []
        report = {"steps": {}}
        discover(client, report)
        self.assertNotIn("never-report", str(report))
        calls = [str(c) for c in client.mock_calls]
        for c in calls:
            self.assertTrue(any(op in c for op in (
                "devicemgmt()", "media()", "ptz()")), c)
        self.assertEqual(len(client.mock_calls), 8)
        client.ptz.return_value.GetNodes.assert_called_once_with()


if __name__ == "__main__":
    unittest.main()
