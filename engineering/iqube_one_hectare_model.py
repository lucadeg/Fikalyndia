#!/usr/bin/env python3
"""Modello parametrico di prefattibilita IQube/Fikalyndia, NON progetto esecutivo.

Input ipotetici e sostituibili. Nessuna previsione di resa, prezzo, risparmio o
autorizzazione viene presentata come dato del sito. Non calcola NPV, IRR,
stabilita dei terreni, strutture o adeguatezza normativa.
"""
from __future__ import annotations

import argparse
import json
import math
from dataclasses import asdict, dataclass, fields
from pathlib import Path


@dataclass
class Inputs:
    plot_m2: float = 10000
    productive_orchard_m2: float = 8700
    accessible_paths_m2: float = 650
    service_surface_m2: float = 250
    loading_surface_m2: float = 250
    drainage_buffer_m2: float = 150
    row_spacing_m: float = 5
    plant_spacing_m: float = 3
    yields_t_per_ha: tuple[float, ...] = (5, 10, 20)
    peak_harvest_share: float = 0.75
    peak_harvest_days: int = 40
    process_yield_kg_output_per_kg_input: float = 0.70
    hourly_processing_nameplate_kg: float = 100
    available_process_hours_day: float = 6
    effective_oee: float = 0.65
    selling_price_eur_kg_output: float = 5
    cost_fruit_eur_kg_input: float = 0.8
    variable_cost_eur_kg_output: float = 1.4
    annual_fixed_cost_eur: float = 24000
    peak_water_l_per_kg_input: float = 5
    annual_rainfall_mm: float = 600
    harvestable_roof_m2: float = 250
    rain_collection_efficiency: float = 0.7
    solar_roof_m2: float = 250
    pv_power_density_wp_m2: float = 210
    pv_usable_fraction: float = 0.75
    excavation_pilot_area_m2: float = 300
    excavation_height_m: float = 4
    excavated_material_bulking: float = 1.3
    truck_usable_volume_m3: float = 15
    assumed_saturated_soil_depth_m: float = 1.5
    assumed_soil_unit_weight_kn_m3: float = 20
    incremental_underground_capex_eur: float = 400000
    underground_gross_annual_benefit_eur: float = 20000
    underground_incremental_annual_cost_eur: float = 8000
    investor_max_simple_payback_years: float = 12

    @classmethod
    def from_mapping(cls, data: dict) -> "Inputs":
        allowed = {f.name for f in fields(cls)}
        unknown = sorted(set(data).difference(allowed))
        if unknown:
            raise ValueError(f"Campi non riconosciuti: {unknown}")
        item = cls(**data)
        item.yields_t_per_ha = tuple(item.yields_t_per_ha)
        item.validate()
        return item

    def validate(self) -> None:
        for key, value in asdict(self).items():
            values = value if isinstance(value, tuple) else (value,)
            for v in values:
                if not isinstance(v, (int, float)) or not math.isfinite(v):
                    raise ValueError(f"{key}: servono numeri finiti")
                if v < 0:
                    raise ValueError(f"{key}: valori negativi vietati")
        land_sum = (self.productive_orchard_m2 + self.accessible_paths_m2
                    + self.service_surface_m2 + self.loading_surface_m2
                    + self.drainage_buffer_m2)
        if not math.isclose(land_sum, self.plot_m2, rel_tol=0, abs_tol=0.01):
            raise ValueError(f"Superfici incongruenti: {land_sum} != {self.plot_m2}")
        for name in ("peak_harvest_share", "process_yield_kg_output_per_kg_input",
                     "effective_oee", "rain_collection_efficiency",
                     "pv_usable_fraction"):
            if getattr(self, name) > 1:
                raise ValueError(f"{name} deve essere <= 1")
        positive = ("peak_harvest_days", "row_spacing_m", "plant_spacing_m",
                    "truck_usable_volume_m3", "investor_max_simple_payback_years")
        for name in positive:
            if getattr(self, name) <= 0:
                raise ValueError(f"{name} deve essere > 0")
        if self.excavated_material_bulking < 1:
            raise ValueError("Il coefficiente di rigonfiamento deve essere >= 1")


def report(p: Inputs) -> dict:
    p.validate()
    orchard_ha = p.productive_orchard_m2 / 10000
    trees_theoretical = math.floor(p.productive_orchard_m2 /
                                   (p.row_spacing_m * p.plant_spacing_m))
    capacity_day_kg = (p.hourly_processing_nameplate_kg *
                       p.available_process_hours_day * p.effective_oee)
    gross_contribution_kg_input = (
        p.process_yield_kg_output_per_kg_input *
        (p.selling_price_eur_kg_output - p.variable_cost_eur_kg_output)
        - p.cost_fruit_eur_kg_input
    )
    break_even_kg = (p.annual_fixed_cost_eur / gross_contribution_kg_input
                     if gross_contribution_kg_input > 0 else None)
    scenarios = []
    for yield_t_ha in p.yields_t_per_ha:
        input_kg = orchard_ha * yield_t_ha * 1000
        output_kg = input_kg * p.process_yield_kg_output_per_kg_input
        peak_day_kg = (input_kg * p.peak_harvest_share /
                       p.peak_harvest_days)
        revenue = output_kg * p.selling_price_eur_kg_output
        variable = input_kg * p.cost_fruit_eur_kg_input + (
            output_kg * p.variable_cost_eur_kg_output)
        scenarios.append({
            "yield_t_ha_hypothesis": yield_t_ha,
            "farm_raw_kg_annual": round(input_kg, 2),
            "finished_kg_annual": round(output_kg, 2),
            "peak_raw_kg_day": round(peak_day_kg, 2),
            "line_daily_capacity_kg": round(capacity_day_kg, 2),
            "peak_covered_by_nominal_line": peak_day_kg <= capacity_day_kg,
            "water_m3_annual_variable": round(
                input_kg * p.peak_water_l_per_kg_input / 1000, 2),
            "water_m3_peak_day_variable": round(
                peak_day_kg * p.peak_water_l_per_kg_input / 1000, 2),
            "finished_revenue_eur": round(revenue, 2),
            "fruit_plus_conversion_variable_eur": round(variable, 2),
            "illustrative_operating_result_before_depr_tax_fin_eur":
                round(revenue - variable - p.annual_fixed_cost_eur, 2),
        })
    excursion_volume = (p.excavation_pilot_area_m2 *
                        p.excavation_height_m)
    net_underground_annual_benefit = (p.underground_gross_annual_benefit_eur
                                      - p.underground_incremental_annual_cost_eur)
    simple_payback = (p.incremental_underground_capex_eur /
                      net_underground_annual_benefit
                      if net_underground_annual_benefit > 0 else None)
    threshold_gross_saving = (
        p.underground_incremental_annual_cost_eur +
        p.incremental_underground_capex_eur /
        p.investor_max_simple_payback_years)
    return {
        "status": "PREFATTIBILITA_ILLUSTRATIVA_NON_AUTORIZZATIVA",
        "warnings": [
            "Rese e prezzi sono SCENARI, non rilievi del terreno.",
            "Non include anni improduttivi, IVA, ammortamenti, finanziamento o CAPEX.",
            "Il valore economico del frutto include un costo/opportunita di trasferimento.",
            "Le quote ipogee non definiscono l'effettiva area autorizzabile.",
            "Il carico di terreno NON e' un dimensionamento strutturale.",
            "Recuperi idrici e potenza FV sono solo prove di ordine di grandezza."
        ],
        "land_m2": {
            "plot": p.plot_m2,
            "orchard": p.productive_orchard_m2,
            "orchard_fraction": round(orchard_ha, 4),
            "surface_budget_verified": True,
            "theoretical_tree_places": trees_theoretical
        },
        "processing": {
            "line_nominal_kg_hour": p.hourly_processing_nameplate_kg,
            "line_effective_kg_day": round(capacity_day_kg, 2),
            "contribution_eur_per_kg_raw": round(gross_contribution_kg_input, 4),
            "raw_kg_needed_to_cover_annual_fixed_cost": round(break_even_kg, 2)
                if break_even_kg is not None else None,
            "scenarios": scenarios
        },
        "water": {
            "potential_roof_rainwater_m3_year": round(
                p.harvestable_roof_m2 * p.annual_rainfall_mm / 1000 *
                p.rain_collection_efficiency, 2),
            "not_a_seasonal_water_balance": True
        },
        "solar": {
            "maximum_stc_kwp_from_assumed_roof_area": round(
                p.solar_roof_m2 * p.pv_power_density_wp_m2 / 1000 *
                p.pv_usable_fraction, 3),
            "not_an_energy_yield_simulation": True
        },
        "underground": {
            "pilot_area_m2": p.excavation_pilot_area_m2,
            "in_situ_excavation_m3": round(excursion_volume, 2),
            "bulked_excavation_m3": round(
                excursion_volume * p.excavated_material_bulking, 2),
            "outbound_truck_trips_approx": math.ceil(
                excursion_volume * p.excavated_material_bulking /
                p.truck_usable_volume_m3),
            "soil_cover_static_kn_m2_not_design_load": round(
                p.assumed_saturated_soil_depth_m *
                p.assumed_soil_unit_weight_kn_m3, 2),
            "incremental_net_annual_benefit_eur":
                round(net_underground_annual_benefit, 2),
            "incremental_simple_payback_years": round(simple_payback, 2)
                if simple_payback is not None else None,
            "gross_annual_benefit_required_for_target_eur":
                round(threshold_gross_saving, 2),
            "economic_gate": ("PASS_ON_HYPOTHESES"
                              if simple_payback is not None and
                              simple_payback <= p.investor_max_simple_payback_years
                              else "FAIL_ON_HYPOTHESES"),
            "all_regulatory_geological_structural_gates": "NOT_VERIFIED"
        }
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, help="JSON con parametri modificati")
    parser.add_argument("--output", type=Path, help="JSON output, solo dentro .hermes")
    args = parser.parse_args()
    config = json.loads(args.config.read_text(encoding="utf-8")) if args.config else {}
    data = report(Inputs.from_mapping(config))
    result = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        if ".hermes" not in args.output.resolve().parts:
            raise ValueError("Output consentito soltanto all'interno di .hermes")
        args.output.write_text(result, encoding="utf-8")
    else:
        print(result, end="")


if __name__ == "__main__":
    main()
