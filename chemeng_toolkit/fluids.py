"""Fluid flow and heat transfer calculations common in petrochemical plants."""

import math


def darcy_pressure_drop(
    flow_m3_s: float,
    diameter_m: float,
    length_m: float,
    density_kg_m3: float,
    viscosity_pas: float,
    roughness_m: float = 4.5e-5,  # commercial steel
) -> dict:
    """
    Darcy-Weisbach pressure drop for incompressible single-phase flow.

    Returns pressure drop in bar and friction factor.
    """
    if diameter_m <= 0 or flow_m3_s <= 0:
        raise ValueError("Diameter and flow must be positive")

    area = math.pi * (diameter_m / 2) ** 2
    velocity = flow_m3_s / area
    re = density_kg_m3 * velocity * diameter_m / viscosity_pas

    # Swamee-Jain is quick and usually fine for commercial steel; 
    # for critical lines I still check against a more detailed correlation or software.
    if re < 2300:
        f = 64 / re
        regime = "laminar"
    else:
        f = 0.25 / (math.log10(roughness_m / (3.7 * diameter_m) + 5.74 / re**0.9)) ** 2
        regime = "turbulent"

    dp_pa = f * (length_m / diameter_m) * (density_kg_m3 * velocity**2 / 2)
    dp_bar = dp_pa / 1e5

    return {
        "velocity_m_s": round(velocity, 3),
        "reynolds": round(re, 0),
        "friction_factor": round(f, 5),
        "regime": regime,
        "pressure_drop_bar": round(dp_bar, 4),
        "pressure_drop_kpa": round(dp_pa / 1000, 2),
    }


def pump_head_required(
    static_head_m: float,
    pressure_rise_bar: float,
    density_kg_m3: float,
    friction_losses_m: float = 0.0,
) -> float:
    """
    Total dynamic head required (metres of fluid).

    pressure_rise_bar is the required pressure increase across the pump.
    """
    pressure_head_m = (pressure_rise_bar * 1e5) / (density_kg_m3 * 9.81)
    return round(static_head_m + pressure_head_m + friction_losses_m, 2)


def heat_duty_kw(
    mass_flow_kg_s: float,
    cp_kj_kgk: float,
    delta_t_k: float,
) -> float:
    """Sensible heat duty in kW. cp in kJ/kg·K."""
    return round(mass_flow_kg_s * cp_kj_kgk * delta_t_k, 2)
