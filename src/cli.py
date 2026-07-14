from src.config import settings as config
from src.domain import product as new_product
from src.services import simulation

# List to save all created products in scope of the session
productos = []


def format_val(val: float, decimals: int = 2) -> str:
    if val == float('inf') or val == float('-inf'):
        return str(val)
    formatted = f"{val:,.{decimals}f}"
    return formatted.replace(",", "X").replace(".", ",").replace("X", ".")


def run_console():
    print("=" * 50)
    print("Welcome to the Product Simulation Console")
    print("=" * 50)
    
    # 1. Ask the user about the variable.py config once at start
    print("\n--- Step 1: Configuration Parameters ---")
    commissions = input(f"Enter Commissions (%) [{config.commissions}]: ").strip()
    config.commissions = float(commissions) if commissions else float(config.commissions)
    
    fixed_expenses = input(f"Enter Fixed Expenses ($) [{config.fixed_expenses}]: ").strip()
    config.fixed_expenses = float(fixed_expenses) if fixed_expenses else float(config.fixed_expenses)
    
    taxes = input(f"Enter Taxes (%) [{config.taxes}]: ").strip()
    config.taxes = float(taxes) if taxes else float(config.taxes)
    
    while True:
        print("\n" + "=" * 50)
        print("Main Menu:")
        print("1. Create a Product")
        print("2. View Categories and Profitability")
        print("3. Exit")
        print("=" * 50)
        
        choice = input("Select an option [1-3]: ").strip()
        
        if choice == "1":
            print("\n--- Create New Product ---")
            costo_unitario = float(input("Enter Product Unit Cost ($): "))
            cantidad = int(input("Enter Product Quantity: "))
            precio_fijo = float(input("Enter Fixed Price ($): "))
            categoria = input("Enter Product Category: ").strip()
            
            # Calculate total cost from unit cost and quantity
            costo_total = costo_unitario * cantidad
            
            # Save the product object in the list
            prod = new_product.Producto(
                costo_total=costo_total,
                cantidad=cantidad,
                precio_fijo=precio_fijo,
                categoria=categoria
            )
            productos.append(prod)
            print(f"\nProduct created and added to category: '{categoria}'")
            
            # Calculate and show simulation details for the created product
            revenue = prod.precio_fijo * prod.cantidad
            comm_amount = (config.commissions / 100.0) * revenue
            total_variable_costs = prod.costo_total + comm_amount
            total_costs = total_variable_costs + config.fixed_expenses
            
            net_profit_before_tax = simulation.calculate_net_profit(revenue, total_costs)
            tax_amount = (config.taxes / 100.0) * max(0.0, net_profit_before_tax)
            net_profit = net_profit_before_tax - tax_amount
            
            gross_margin = simulation.calculate_gross_margin(prod.precio_fijo, costo_unitario)
            net_margin = simulation.calculate_net_margin(net_profit, revenue) if revenue > 0 else 0
            roi = simulation.calculate_roi(net_profit, prod.costo_total) if prod.costo_total > 0 else 0
            
            # Break-even point calculation
            unit_commission = (config.commissions / 100.0) * prod.precio_fijo
            unit_variable_cost = costo_unitario + unit_commission
            try:
                break_even_qty = simulation.calculate_break_even_point(
                    config.fixed_expenses,
                    prod.precio_fijo,
                    unit_variable_cost
                )
            except ZeroDivisionError:
                break_even_qty = float('inf')
            
            print("-" * 50)
            print(f"Product: Category = {prod.categoria} | Unit Cost = ${format_val(costo_unitario)} | Quantity = {format_val(prod.cantidad, 0)}")
            print(f"Total Revenue:               ${format_val(revenue)}")
            print(f"Net Profit (After Tax):      ${format_val(net_profit)}")
            print(f"Gross Margin:                {format_val(gross_margin)}%")
            print(f"Net Margin:                  {format_val(net_margin)}%")
            print(f"ROI:                         {format_val(roi)}%")
            print(f"Break-Even Quantity:         {format_val(break_even_qty)} units")
            print("-" * 50)
            
        elif choice == "2":
            if not productos:
                print("\nNo products created yet. Please create a product first!")
                continue
                
            categories = list(set(p.categoria for p in productos))
            print("\n--- Categories ---")
            for i, cat in enumerate(categories, 1):
                print(f"{i}. {cat}")
                
            cat_choice = input(f"Select a category [1-{len(categories)}]: ").strip()
            try:
                cat_idx = int(cat_choice) - 1
                if cat_idx < 0 or cat_idx >= len(categories):
                    raise ValueError
                selected_cat = categories[cat_idx]
            except (ValueError, IndexError):
                print("Invalid choice.")
                continue
                
            # Filter products in the selected category
            cat_products = [p for p in productos if p.categoria == selected_cat]
            total_cost = sum(p.costo_total for p in cat_products)
            total_profit = 0.0
            
            for p in cat_products:
                revenue = p.precio_fijo * p.cantidad
                comm_amount = (config.commissions / 100.0) * revenue
                total_variable_costs = p.costo_total + comm_amount
                total_costs = total_variable_costs + config.fixed_expenses
                net_profit_before_tax = simulation.calculate_net_profit(revenue, total_costs)
                tax_amount = (config.taxes / 100.0) * max(0.0, net_profit_before_tax)
                net_profit = net_profit_before_tax - tax_amount
                total_profit += net_profit
                
            # Category Profitability: ((Ganancia Total / Costo Total) * 100)
            profitability = simulation.calculate_profitability(total_profit, total_cost)
            
            print(f"\n--- Profitability for '{selected_cat}' ---")
            print(f"Total Products:              {len(cat_products)}")
            print(f"Total Cost:                  ${format_val(total_cost)}")
            print(f"Total Profit:                ${format_val(total_profit)}")
            print(f"Profitability:               {format_val(profitability)}%")
            print("-" * 50)
            
        elif choice == "3":
            print("\nExiting. Goodbye!")
            break
        else:
            print("Invalid option. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    run_console()
