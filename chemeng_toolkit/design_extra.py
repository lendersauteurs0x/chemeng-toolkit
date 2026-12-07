"""A couple of extra design and economics bits that come up in early studies."""

def simple_npv(initial_investment, annual_cash_flow, years, discount_rate=0.1):
    """
    Very simple NPV. Cash flows assumed constant and end-of-year.
    Negative NPV means the project doesn't clear the hurdle at that discount rate.
    """
    npv = -initial_investment
    for t in range(1, years + 1):
        npv += annual_cash_flow / ((1 + discount_rate) ** t)
    return round(npv, 0)


def minimum_reflux_binary_approx(alpha, x_d=0.95, x_f=0.5, x_b=0.05):
    """
    Rough Underwood-style minimum reflux for a binary mixture (saturated liquid feed).

    R_min ≈ (1/(α-1)) * (x_d/x_f - α*(1-x_d)/(1-x_f))
    This is a common shortcut; real columns need proper VLE and feed condition.
    """
    if alpha <= 1:
        return None
    term1 = x_d / x_f
    term2 = alpha * (1 - x_d) / (1 - x_f)
    r_min = (1 / (alpha - 1)) * (term1 - term2)
    return {
        "r_min_approx": round(max(r_min, 0.1), 2),
        "notes": "Binary shortcut for saturated liquid feed. Always cross-check with simulation or McCabe-Thiele for real design.",
    }


# Typical overall heat transfer coefficients (W/m²K) – order of magnitude only
TYPICAL_U_VALUES = {
    "water / water": "800 – 1500",
    "light organics / water": "400 – 800",
    "heavy organics / water": "200 – 500",
    "gas / gas": "20 – 100",
    "steam condensing / organics": "500 – 1200",
    "reboiler (steam / process)": "500 – 1500",
}
