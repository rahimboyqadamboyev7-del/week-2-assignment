print("=== Family Budget Analyzer ===")

family_name = input("Enter family name: ")

combined_monthly_income = float(input("Enter combined monthly income ($): "))

print("\n--- Fixed Monthly Expenses ---")
mortgage_or_rent = float(input("Mortgage/rent ($): "))
insurance = float(input("Insurance ($): "))
car_payment = float(input("Car Payment ($): "))
utilities = float(input("Utilities ($): "))

print("\n--- Variable Monthly Expenses ---")
groceries = float(input("Groceries ($): "))
childcare = float(input("Childcare ($): "))
family_activities = float(input("Family Activities ($): "))

print("\n--- Vacation Goal Details ---")
current_vacation_fund = float(input("Current vacation fund balance ($): "))
vacation_cost_target = float(input("Vacation cost target ($): "))
months_until_vacation = int(input("Months until vacation date: "))


total_fixed_expenses = mortgage_or_rent + insurance + car_payment + utilities
total_variable_expenses = groceries + childcare + family_activities
total_monthly_expenses = total_fixed_expenses + total_variable_expenses

monthly_savings = combined_monthly_income - total_monthly_expenses

savings_rate = (monthly_savings / combined_monthly_income) * 100

projected_fund = current_vacation_fund + monthly_savings * months_until_vacation

total_needed = vacation_cost_target - current_vacation_fund

monthly_needed = total_needed / months_until_vacation

monthly_shortfall = monthly_savings - monthly_needed

total_shortfall = projected_fund - vacation_cost_target

emergency_status = False
needs_improvement = False
stable = False
strong = False

vacation_affordable = projected_fund >= vacation_cost_target

print("\n\n=== Financial Report ===")
print(f"Family name: {family_name}")

print("\n--- Income and Expenses (itemized) ---")
print(f"Combined monthly income: {combined_monthly_income}")

print(" Fixed expenses:")
print(f" Mortgage/rent: {mortgage_or_rent}")
print(f" Insurance: {insurance}")
print(f" Car payment: {car_payment}")
print(f" Utilities: {utilities}")
print(f" Total fixed expenses: {total_fixed_expenses}")

print(" Variable expenses:")
print(f" Groceries: {groceries}")
print(f" Childcare: {childcare}")
print(f" Family activities: {family_activities}")
print(f" Total variable expenses: {total_variable_expenses}")

print(f"Total monthly expenses: {total_monthly_expenses}")

print("\n--- Savings metrics ---")
print(f"Monthly savings potential (combined_monthly_income - total_monthly_expenses): {monthly_savings}")

print(f"Current vacation fund: {current_vacation_fund}")
print(f"Projected fund at vacation date (current_vacation_fund + monthly_savings * months_until_vacation): {projected_fund}")

print("\n--- Vacation goal analysis ---")
print(f"Target vacation cost: {vacation_cost_target}")
print(f"Total amount needed (vacation_cost_target - current_vacation_fund): {total_needed}")
print(f"Monthly savings needed to reach goal: {monthly_needed}")
print(f"Monthly shortfall/surplus (monthly_savings - monthly_needed): {monthly_shortfall}")
print(f"Total shortfall/surplus at vacation date (projected_fund - vacation_cost_target): {total_shortfall}")

print("\n--- Financial Health Status Indicators (True/False) ---")
print(f"Emergency status (savings_rate < 10): {emergency_status}")
print(f"Needs improvement (10 <= savings_rate < 15): {needs_improvement}")
print(f"Stable (15 <= savings_rate < 25): {stable}")
print(f"Strong (savings_rate >= 25): {strong}")

print(f"Vacation affordable (projected_fund >= vacation_cost_target): {vacation_affordable}")

print("\n=== End of Report ===")
