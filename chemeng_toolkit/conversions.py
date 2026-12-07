"""Handy unit conversions and typical values engineers actually use.

Kept simple on purpose – most of us still mix SI and the odd traditional unit on site.
"""

def barg_to_bara(p_barg):
    """Add atmospheric pressure. Close enough for most process work."""
    return p_barg + 1.01325

def bara_to_barg(p_bara):
    return p_bara - 1.01325

def kgh_to_kgs(mass_flow_kg_h):
    return mass_flow_kg_h / 3600.0

def kgs_to_kgh(mass_flow_kg_s):
    return mass_flow_kg_s * 3600.0

def ideal_gas_density(p_bara, t_c, mw):
    """
    Rough gas density from ideal gas law.
    p in bara, T in °C, MW in g/mol → density in kg/m³.
    Good enough for order-of-magnitude; use real EOS for anything important.
    """
    t_k = t_c + 273.15
    p_pa = p_bara * 1e5
    r = 8.314  # J/mol·K
    return (p_pa * mw / 1000) / (r * t_k)

# Typical recommended liquid velocities in process piping (m/s)
# From various rules of thumb – use as a starting point only
TYPICAL_VELOCITIES = {
    "pump suction": "0.6 – 1.5",
    "pump discharge": "1.5 – 3.0",
    "general process liquid": "1.0 – 3.0",
    "cooling water": "1.5 – 3.0",
    "steam (low pressure)": "15 – 30",
    "gas / vapour": "10 – 30",
}

def recommended_velocity_note(service="general process liquid"):
    return TYPICAL_VELOCITIES.get(service, "Check project piping specification or rules of thumb book")
