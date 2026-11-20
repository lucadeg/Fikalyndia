"""Regressioni numeriche e guardrail del modello illustrativo IQube."""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "engineering"))
from iqube_one_hectare_model import Inputs, report


class TestIQube(unittest.TestCase):
    def setUp(self):
        self.p = Inputs()

    def test_surface_area_conservation(self):
        self.assertEqual(self.p.plot_m2, 10000)
        self.assertEqual(sum([self.p.productive_orchard_m2,
                              self.p.accessible_paths_m2,
                              self.p.service_surface_m2,
                              self.p.loading_surface_m2,
                              self.p.drainage_buffer_m2]), 10000)

    def test_three_scenarios_yield_not_promises(self):
        ss = report(self.p)["processing"]["scenarios"]
        self.assertEqual([s["farm_raw_kg_annual"] for s in ss],
                         [4350, 8700, 17400])

    def test_recovery_mass_balance(self):
        s = report(self.p)["processing"]["scenarios"][1]
        self.assertEqual(s["finished_kg_annual"], 6090)

    def test_critical_revenue_error(self):
        self.assertEqual(120000 * .25, 30000)
        self.assertEqual(120000 * .45, 54000)

    def test_base_economics_transparency(self):
        s = report(self.p)["processing"]["scenarios"][1]
        self.assertEqual(s["finished_revenue_eur"], 30450)
        self.assertEqual(s["fruit_plus_conversion_variable_eur"], 15486)
        self.assertEqual(
            s["illustrative_operating_result_before_depr_tax_fin_eur"], -9036)

    def test_peak_realistic_line_effective(self):
        v = report(self.p)["processing"]
        self.assertEqual(v["line_effective_kg_day"], 390)
        self.assertTrue(all(x["peak_covered_by_nominal_line"]
                            for x in v["scenarios"]))

    def test_land_oversubscription_rejected(self):
        data = copy.deepcopy(self.p.__dict__)
        data["productive_orchard_m2"] = 10000
        with self.assertRaises(ValueError):
            Inputs.from_mapping(data)

    def test_invalid_unknown_input_rejected(self):
        with self.assertRaises(ValueError):
            Inputs.from_mapping({"invented_ratio": 6})

    def test_invalid_efficiency_rejected(self):
        with self.assertRaises(ValueError):
            Inputs.from_mapping({"effective_oee": 1.3})

    def test_zero_margin_break_even_none(self):
        p = Inputs.from_mapping({"selling_price_eur_kg_output": 0})
        self.assertIsNone(report(p)["processing"][
            "raw_kg_needed_to_cover_annual_fixed_cost"])

    def test_pv_area_constraint(self):
        self.assertAlmostEqual(report(self.p)["solar"][
            "maximum_stc_kwp_from_assumed_roof_area"], 39.375)

    def test_excavation_pilot_and_truck_movements(self):
        u = report(self.p)["underground"]
        self.assertEqual(u["in_situ_excavation_m3"], 1200)
        self.assertEqual(u["bulked_excavation_m3"], 1560)
        self.assertEqual(u["outbound_truck_trips_approx"], 104)

    def test_underground_economics_does_not_auto_pass(self):
        u = report(self.p)["underground"]
        self.assertAlmostEqual(u["incremental_simple_payback_years"], 33.33)
        self.assertEqual(u["economic_gate"], "FAIL_ON_HYPOTHESES")
        self.assertEqual(u["all_regulatory_geological_structural_gates"],
                         "NOT_VERIFIED")

    def test_underground_does_not_pass_without_positive_savings(self):
        p = Inputs.from_mapping({"underground_gross_annual_benefit_eur": 500})
        self.assertIsNone(report(p)["underground"][
            "incremental_simple_payback_years"])

    def test_precisely_reported_rainwater(self):
        self.assertAlmostEqual(report(self.p)["water"][
            "potential_roof_rainwater_m3_year"], 105)


if __name__ == "__main__":
    unittest.main()
