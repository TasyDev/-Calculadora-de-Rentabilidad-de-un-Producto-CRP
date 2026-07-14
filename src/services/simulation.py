def calculate_gross_margin(price: float, cost: float) -> float:
    return ((price - cost) / price) * 100


def calculate_break_even_point(fixed_costs: float, price: float, variable_cost: float) -> float:
    return fixed_costs / (price - variable_cost)


def calculate_roi(net_profit: float, investment: float) -> float:
    return (net_profit / investment) * 100


def calculate_net_profit(revenue: float, total_costs: float) -> float:
    return revenue - total_costs


def calculate_net_margin(net_profit: float, revenue: float) -> float:
    return (net_profit / revenue) * 100


def calculate_profitability(total_profit: float, total_cost: float) -> float:
    if total_cost <= 0:
        return 0.0
    return (total_profit / total_cost) * 100
