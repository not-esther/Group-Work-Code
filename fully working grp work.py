
# Start of the Budget Analyzer
income_list = []

expenses = {
    "Food": [],
    "Transport": [],
    "Bills": [],
    "Entertainment": [],
    "Savings": []
}

budget_percentages = {
    "Food": 0.15,
    "Transport": 0.10,
    "Bills": 0.35,
    "Entertainment": 0.20,
    "Savings": 0.20
}

# Data Collection
def collect_financial_data():
    print("--- Income Entry ---")
    while True:
        try:
            income = float(input("Enter total income amount: "))
            if income >= 0:
                income_list.append(income)
                break
            else:
                print("Invalid input. Income cannot be negative.")
        except ValueError:
            print("Invalid input. Please enter a number.")

    print("\n--- Expense Entry (One by One) ---")
    for category in expenses:
        while True:
            try:
                amt = float(input(f"Enter total spent on {category}: "))
                if amt >= 0:
                    expenses[category].append(amt)
                    break
                else:
                    print("Expense cannot be negative.")
            except ValueError:
                print(f"Invalid input for {category}. Please enter a numeric value.")

# --- 2. REQUIRED STATISTICAL FUNCTIONS (Person 3) ---
def calculate_count(data):
    count = 0
    for _ in data:
        count += 1
    return count

def calculate_total(data):
    total = 0
    for num in data:
        total += num
    return total

def calculate_mean(data):
    total = calculate_total(data)
    count = calculate_count(data)
    if count == 0:
        return 0
    return total / count

def calculate_max(data):
    if not data:
        return 0
    maximum = data[0]
    for num in data:
        if num > maximum:
            maximum = num
    return maximum

def calculate_min(data):
    if not data:
        return 0
    minimum = data[0]
    for num in data:
        if num < minimum:
            minimum = num
    return minimum

# --- 3. ANALYSIS LOGIC ---
def analyze_against_income(total_income):
    print("\n" + "="*60)
    # Added a 'GOAL' column to the header
    print(f"{'CATEGORY':<15} | {'GOAL':<10} | {'ACTUAL':<10} | {'STATUS'}")
    print("-" * 60)
    
    for category, percent_goal in budget_percentages.items():
        actual_spent = calculate_total(expenses[category])
        
        # This is the "Target" dollar amount based on your income
        dollar_goal = total_income * percent_goal
        
        diff = dollar_goal - actual_spent
        
        if category == "Savings":
            # For savings, being HIGHER than the goal is a win
            status = " MET" if actual_spent >= dollar_goal else f" SHORT BY ${abs(diff):.2f}"
        else:
            # For spending, being LOWER than the goal is a win
            status = " OK" if diff >= 0 else f"OVER BY ${abs(diff):.2f}"

        # Now printing the dollar_goal so you can see what you aimed for
        print(f"{category:<15} | ${dollar_goal:<9,.2f} | ${actual_spent:<9,.2f} | {status}")

def expense_stats_analysis(expenses):
    wants_data = expenses["Entertainment"]
    all_data = []
    for cat in expenses:
        all_data.extend(expenses[cat])

    if calculate_count(all_data) == 0:
        print("\nNo expenses to analyze.")
        return

    print("\n" + "="*40)
    print("      DETAILED STATISTICAL ANALYSIS")
    print("="*40)
    print(f"Total Transactions:  {calculate_count(all_data)}")
    print(f"Largest Purchase:    ${calculate_max(all_data):,.2f}")
    print(f"Smallest Purchase:   ${calculate_min(all_data):,.2f}")
    
    if calculate_count(wants_data) > 0:
        print(f"Average 'Want' Cost: ${calculate_mean(wants_data):,.2f}")
        print(f"Total 'Wants' Count: {calculate_count(wants_data)} items")

# currency exchange
import random

class currencyConverter:
    rates = {
        "JMD": 155.0,
        "CAD": 1.38,
        "EUR": 0.92,
        "GBP": 0.75,
        "USD": 1.0
    }
    
    def __init__(self, orig_currency, final_currency, amount):
        self.orig_currency = orig_currency
        self.final_currency = final_currency
        self.amount = amount
        
        if self.orig_currency not in self.rates or self.final_currency not in self.rates:
            raise KeyError("One or both currency codes are invalid.")
        
        self.orig_rate = self.rates.get(orig_currency, 1.0)
        self.final_rate = self.rates.get(final_currency, 1.0)

    def convert(self):
        if self.orig_rate > self.final_rate:
            result = self.amount / (self.orig_rate / self.final_rate)
        else:
            result = self.amount * (self.final_rate / self.orig_rate)
    
        print("\n" + "="*40)
        print("      CURRENCY CONVERSION RESULT")
        print("="*40)
        print(f"{'Original:':<15} {self.amount:,.2f} {self.orig_currency}")
        print(f"{'Converted:':<15} {result:,.2f} {self.final_currency}")
        print("-" * 40)

    def simulate_trend(self):
        currency = input("Enter currency to simulate (USD/JMD/EUR/CAD/GBP): ").upper()

        try:
            rate = self.rates[currency]
            print("\n" + "="*40)
            print(f"   TREND SIMULATION: {currency}")
            print("="*40)
            print(f"{'TIMELINE':<15} | {'ESTIMATED RATE':<15}")
            print("-" * 40)

            for i in range(5):
                change = random.uniform(-2, 2)
                rate = rate + change
                print(f"Day {i+1:<11} | {rate:<15.2f}")
                
            print("-" * 40)
            print("Trend simulation complete.\n")
        except KeyError:
            print(f"Error: '{currency}' is not a supported currency.")
            
while True:
    print('\n1. Budget Planner/Monthly Expense Analyzer')
    print('2. Currency exchange simulator with historical rate trends')
    print('3. Exit')
    
    choice = input('Choose option: ')
    
    if choice == '1':
        collect_financial_data()
        
        total_inc = calculate_total(income_list)
        total_exp = 0
        for cat_list in expenses.values():
            total_exp += calculate_total(cat_list)
        balance = total_inc - total_exp
        
        # Summary Output
        print("\n" + "="*40)
        print("        FINANCIAL SUMMARY")
        print("="*40)
        print(f"Total Income:    ${total_inc:,.2f}")
        print(f"Total Expenses:  ${total_exp:,.2f}")
        print(f"Current Balance: ${balance:,.2f}")

        if balance < 0:
            print("!!! WARNING: You are spending more than you earn !!!")
        analyze_against_income(total_inc)
        expense_stats_analysis(expenses)
    
    elif choice == '2':
        print("\n--- Currency Converter ---")
        try:
            orig = str(input(f"Enter the original currency (USD/JMD/EUR/CAD/GBP): ")).upper()
            final = str(input(f"Enter the final currency (USD/JMD/EUR/CAD/GBP): ")).upper()
            amt = float(input(f"Enter the amount you want to be convert: "))
            
            c2 = currencyConverter(orig, final, amt)
            c2.convert()
            
            sim_trend = str(input(f"Do you want to simulate trend rates? (y/n): "))
            if sim_trend == "y":
                c2.simulate_trend()
            elif sim_trend == "n":
                print("Exiting Currency Converter...")
                continue
            else:
                print("Please enter y/n.")
                continue
        except ValueError:
            print("Invalid Input: Please enter a numeric value for the amount.")
        except KeyError as e:
            print(f"Invalid Currency: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            
    elif choice == '3':
        print("Exiting the program...")
        break
    
    else:
        print('Invalid option. Please try again and enter 1, 2 or 3.')

