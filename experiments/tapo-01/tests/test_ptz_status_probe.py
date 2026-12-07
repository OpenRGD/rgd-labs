"""Offline guards for the finite TAPO PTZ status probe."""
import sys
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from ptz_status_probe import POSITION_SPACE, collect, project_status, select_profile


class StatusTests(unittest.TestCase):
    def test_explicit_coordinates(self):
        p = project_status({"Position":{"PanTilt":{"x":0.0,"y":0.25,"space":POSITION_SPACE}},
                            "MoveStatus":{"PanTilt":"IDLE"},
                            "UtcTime":"2026-12-07T18:00:00Z"}, None)
        self.assertTrue(p["pan_tilt"]["normalized_position_valid"])
        self.assertEqual(p["move_status"], "IDLE")
        self.assertEqual(p["device_utc"], "2026-12-07T18:00:00+00:00")

    def test_missing_is_not_zero_or_idle(self):
        p = project_status({}, None)
        self.assertIsNone(p["pan_tilt"]["x"])
        self.assertIsNone(p["move_status"])
        self.assertIsNone(p["device_utc"])
        self.assertFalse(p["pan_tilt"]["normalized_position_valid"])

    def test_unknown_space_or_out_of_range(self):
        for v in ({"x":0,"y":0,"space":"http://private.invalid/a"},
                  {"x":2,"y":0,"space":POSITION_SPACE},
                  {"x":True,"y":0,"space":POSITION_SPACE},
                  {"x":float("inf"),"y":0,"space":POSITION_SPACE}):
            p = project_status({"Position":{"PanTilt":v}}, POSITION_SPACE)
            self.assertFalse(p["pan_tilt"]["normalized_position_valid"])
            self.assertNotIn("private.invalid", str(p))

    def test_default_space_and_profile_filter(self):
        profiles = [{"token":"not-ptz"}, {"token":"secret-local-token",
                     "PTZConfiguration":{"DefaultAbsolutePantTiltPositionSpace":POSITION_SPACE}}]
        self.assertEqual(select_profile(profiles,0), (1,1,"secret-local-token",POSITION_SPACE))
        with self.assertRaises(ValueError):
            select_profile(profiles,1)
        p = project_status({"Position":{"PanTilt":{"x":0,"y":0}}}, POSITION_SPACE)
        self.assertTrue(p["pan_tilt"]["normalized_position_valid"])
        self.assertEqual(p["pan_tilt"]["space_origin"], "profile_default")

    def test_bounded_getstatus_calls_only(self):
        c = Mock()
        c.media.return_value.GetProfiles.return_value = [
            {"token":"secret-local-token","PTZConfiguration":{}}]
        c.ptz.return_value.GetStatus.return_value = {
            "Position":{"PanTilt":{"x":0,"y":0,"space":POSITION_SPACE}}}
        report={"samples":[],"status":"unverified"}
        with patch("ptz_status_probe.time.sleep") as sleep:
            collect(c,report,count=3)
        self.assertEqual(c.ptz.return_value.GetStatus.call_count,3)
        self.assertEqual(sleep.call_count,2)
        self.assertEqual(len(c.mock_calls),6)
        self.assertNotIn("secret-local-token",str(report))
        self.assertEqual(report["status"],"position_samples_received")
        self.assertFalse(report["summary"]["physical_motion_authority"])

    def test_failure_not_retried(self):
        c=Mock()
        c.media.return_value.GetProfiles.return_value=[
            {"token":"local","PTZConfiguration":{}}]
        c.ptz.return_value.GetStatus.side_effect=RuntimeError("private secret")
        report={"samples":[],"status":"unverified"}
        collect(c,report,count=5)
        self.assertEqual(c.ptz.return_value.GetStatus.call_count,1)
        self.assertEqual(report["summary"]["received"],0)
        self.assertNotIn("private secret",str(report))

    def test_sample_budget(self):
        c=Mock()
        for count,interval in ((0,1),(11,1),(5,0),(5,6)):
            with self.assertRaises(ValueError):
                collect(c,{"samples":[]},count=count,interval=interval)
        self.assertEqual(c.mock_calls,[])


if __name__ == "__main__":
    unittest.main()
