"""Basic safety-related calculations and checks."""


def relief_area_api520_approx(
    mass_flow_kg_s: float,
    density_kg_m3: float,
    pressure_bar: float,
    discharge_coeff: float = 0.62,
) -> dict:
    """
    Very approximate required relief area for liquid service (API 520 style simplified).

    This is for illustration only — real relief sizing requires the full standard,
    two-phase considerations, and qualified engineer review.
    """
    if pressure_bar <= 0 or density_kg_m3 <= 0:
        raise ValueError("Pressure and density must be positive")

    # This is deliberately simplified. Real liquid relief sizing needs the full 
    # API 520 equation with viscosity correction, back-pressure factors, etc.
    # W = Kd * A * sqrt(2 * dp * rho)   (SI adapted)
    dp_pa = pressure_bar * 1e5
    area_m2 = mass_flow_kg_s / (discharge_coeff * (2 * dp_pa * density_kg_m3) ** 0.5)
    area_mm2 = area_m2 * 1e6

    return {
        "required_area_mm2": round(area_mm2, 1),
        "required_area_cm2": round(area_m2 * 1e4, 2),
        "warning": "Approximate liquid-only calculation. Use full API 520 / ISO 4126 and qualified review for real designs.",
    }


def lel_uel_note(component: str = "hydrocarbon") -> dict:
    """Placeholder reminder — actual LEL/UEL must come from measured data or SDS."""
    return {
        "component": component,
        "note": "LEL and UEL values must be taken from the material safety data sheet or measured data. Do not estimate for safety-critical work.",
        "typical_action": "Design ventilation and detection to keep concentrations well below 25% of LEL.",
    }
