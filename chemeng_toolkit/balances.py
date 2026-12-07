"""Material and energy balance helpers."""

from typing import Dict


def material_balance(inflows: Dict[str, float], outflows: Dict[str, float]) -> dict:
    """
    Steady-state material balance.

    Parameters
    ----------
    inflows, outflows : dict
        Stream name -> mass flow (kg/h or any consistent mass/time unit)

    Returns
    -------
    dict with totals, difference, and percentage closure.
    """
    total_in = sum(inflows.values())
    total_out = sum(outflows.values())
    difference = total_in - total_out
    closure = (total_out / total_in * 100) if total_in else 0.0
    return {
        "total_in": round(total_in, 3),
        "total_out": round(total_out, 3),
        "difference": round(difference, 3),
        "closure_percent": round(closure, 2),
        "balanced": abs(difference) < 0.01 * max(total_in, 1),
    }


def energy_balance(qin_kw: float, qout_kw: float, work_kw: float = 0.0) -> dict:
    """
    Simple steady-state energy balance (neglecting kinetic/potential).

    All values in kW. Positive work is work done by the system.
    """
    residual = qin_kw - qout_kw - work_kw
    return {
        "qin_kw": qin_kw,
        "qout_kw": qout_kw,
        "work_kw": work_kw,
        "residual_kw": round(residual, 3),
        "closed": abs(residual) < 0.05 * max(abs(qin_kw), 1),
    }


def component_balance(
    feed_flow: float,
    feed_mass_fraction: float,
    product_flow: float,
    product_mass_fraction: float,
) -> dict:
    """Single-component material balance. Flows in consistent units."""
    feed_component = feed_flow * feed_mass_fraction
    product_component = product_flow * product_mass_fraction
    recovery = (product_component / feed_component * 100) if feed_component else 0.0
    return {
        "feed_component": round(feed_component, 3),
        "product_component": round(product_component, 3),
        "recovery_percent": round(recovery, 2),
    }
