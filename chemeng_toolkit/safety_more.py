"""A few more process safety items that come up regularly.

All of these are screening tools only. Real work needs the full standards and a proper study.
"""

def fire_heat_input_api521(wetted_area_m2, environment_factor=1.0, adequate_drainage=True):
    """
    Approximate external fire heat input to a liquid-wetted vessel (API 521 style).

    Q = 43 200 * F * A^0.82   (W)   when drainage and firefighting are adequate
    Q = 70 900 * F * A^0.82   otherwise

    A is wetted surface area up to 7.6 m above the fire base.
    """
    base = 43200 if adequate_drainage else 70900
    q_w = base * environment_factor * (wetted_area_m2 ** 0.82)
    return {
        "heat_input_kw": round(q_w / 1000, 1),
        "heat_input_w": round(q_w, 0),
        "notes": "Screening only. Confirm wetted area definition, F factor, and latent heat at relieving conditions before using for relief rate.",
    }


def relief_rate_from_fire(heat_input_kw, latent_heat_kj_kg):
    """Vapour generation rate from fire heat input. Latent heat at relieving conditions."""
    if latent_heat_kj_kg <= 0:
        raise ValueError("Latent heat must be positive")
    rate_kg_s = heat_input_kw / latent_heat_kj_kg
    return {
        "vapour_rate_kg_s": round(rate_kg_s, 3),
        "vapour_rate_kg_h": round(rate_kg_s * 3600, 0),
    }


def npsh_available_rough(static_head_m, vapour_pressure_bara, surface_pressure_bara, density_kg_m3, friction_losses_m=0.0):
    """
    Very rough NPSHa estimate (metres of fluid).

    NPSHa ≈ static head + (P_surface – P_vapour)/ρg – friction losses in suction line.
    Always check the pump curve and site elevations properly.
    """
    pressure_head = ((surface_pressure_bara - vapour_pressure_bara) * 1e5) / (density_kg_m3 * 9.81)
    npsha = static_head_m + pressure_head - friction_losses_m
    return {
        "npsha_m": round(npsha, 2),
        "pressure_head_m": round(pressure_head, 2),
        "notes": "Screening calculation. Real NPSHa needs accurate elevations, line losses, and vapour pressure at the actual temperature.",
    }
