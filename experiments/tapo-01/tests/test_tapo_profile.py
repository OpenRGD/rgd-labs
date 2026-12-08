"""Static guards for the partial Tapo nominal model; no Core import or I/O to hardware."""
import json
from pathlib import Path
import unittest

SPEC = Path(__file__).resolve().parents[1] / "profiles" / "tapo-c220" / "spec"


def load(name):
    return json.loads((SPEC / name).read_text(encoding="utf-8"))


class TapoModelTests(unittest.TestCase):
    def test_partial_topology(self):
        d = load("01_foundation/description.jsonc")
        self.assertEqual(d["meta_group"]["model_id_str"], "tapo_c220")
        self.assertEqual(d["meta_group"]["evidence_status_enum"], "PROPOSED_PARTIAL")
        self.assertEqual({x["link_id_str"] for x in d["kinematic_chain_list"]},
                         {"base_link", "pan_link", "camera_head_link"})
        expected = {"pan_joint": ("base_link", "pan_link"),
                    "tilt_joint": ("pan_link", "camera_head_link")}
        self.assertEqual(set(d["joint_topology_map"]), set(expected))
        for name, (parent, child) in expected.items():
            joint = d["joint_topology_map"][name]
            self.assertEqual(joint["type_enum"], "REVOLUTE")
            self.assertEqual(joint["connectivity"], {
                "parent_link_ref_str": parent, "child_link_ref_str": child})

    def test_unknown_physical_fields_stay_absent(self):
        d = load("01_foundation/description.jsonc")
        for joint in d["joint_topology_map"].values():
            self.assertNotIn("geometry_ideal", joint)
            self.assertNotIn("limits_ideal", joint)
        self.assertNotIn("actuators_topology_map", d)
        self.assertNotIn("total_mass_ideal_kg_float", d["meta_group"])
        for link in d["kinematic_chain_list"]:
            self.assertEqual(set(link), {"link_id_str"})
        self.assertEqual(d["sensors_mounting_map"], {"camera_main": {
            "device_type_enum": "CAMERA", "parent_frame_ref_str": "camera_head_link"}})

    def test_dynamics_and_safety_unknown(self):
        d = load("01_foundation/actuation_dynamics.jsonc")
        for key in ("actuator_model_dynamics_map", "joint_dynamics_map", "safety_envelopes_map"):
            self.assertEqual(d[key], {})

    def test_partial_manifest_and_module_selection(self):
        m = load("manifest.jsonc")
        k = load("00_core/kernel.jsonc")
        self.assertEqual(m["meta_group"]["integrity_hash_str"], "sha256:SELF")
        self.assertEqual(set(m["domains_map"]), {"01_foundation"})
        self.assertEqual(k["module_loading_order_list"],
                         ["01_foundation/description.jsonc", "01_foundation/actuation_dynamics.jsonc"])
        self.assertEqual(k["meta_group"]["id"], "did:rgd:tapo_c220_model_candidate")
        self.assertFalse((SPEC / "rgd_schema.jsonc").exists())


if __name__ == "__main__":
    unittest.main()
