import csv
import random
from datetime import date, timedelta
import calendar
import os

def generate_data():
    base_dir = r"c:\Users\mrsjh\OneDrive\Desktop\startup power bi"
    
    # Dates
    start_date = date(2023, 1, 1)
    end_date = date(2024, 12, 31)
    
    dates = []
    curr = start_date
    while curr <= end_date:
        dates.append(curr)
        curr += timedelta(days=1)
        
    # DimDate
    with open(os.path.join(base_dir, 'DimDate.csv'), 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Date', 'Year', 'Quarter', 'Month', 'MonthNumber', 'YearMonth'])
        for d in dates:
            writer.writerow([
                d.strftime('%Y-%m-%d'),
                d.year,
                f"Q{(d.month - 1) // 3 + 1}",
                d.strftime('%B'),
                d.month,
                d.strftime('%Y-%m')
            ])
            
    # DimProduct
    products = [
        ('SaaS Basic', 'Software'),
        ('SaaS Pro', 'Software'),
        ('Enterprise Setup', 'Services'),
        ('Support SLA', 'Services')
    ]
    with open(os.path.join(base_dir, 'DimProduct.csv'), 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Product', 'ProductCategory'])
        for p in products:
            writer.writerow([p[0], p[1]])
            
    # DimChannel
    channels = ['Organic Search', 'Paid Ads', 'Direct Sales', 'Referral']
    with open(os.path.join(base_dir, 'DimChannel.csv'), 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Channel'])
        for c in channels:
            writer.writerow([c])
            
    # DimExpenseCategory
    expenses = ['COGS', 'Sales', 'Marketing', 'R&D', 'G&A']
    with open(os.path.join(base_dir, 'DimExpenseCategory.csv'), 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['ExpenseCategory'])
        for e in expenses:
            writer.writerow([e])
            
    # DimCustomer
    customers = []
    for i in range(1, 201):
        segment = random.choices(['SMB', 'Mid-Market', 'Enterprise'], weights=[60, 30, 10])[0]
        customers.append((f"CUST-{i:04d}", segment))
    with open(os.path.join(base_dir, 'DimCustomer.csv'), 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['CustomerID', 'Segment'])
        for c in customers:
            writer.writerow([c[0], c[1]])
            
    # FactRevenue
    with open(os.path.join(base_dir, 'FactRevenue.csv'), 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Date', 'CustomerID', 'Product', 'Channel', 'RevenueAmount'])
        for d in dates:
            # 2 to 10 sales a day
            num_sales = random.randint(2, 10)
            for _ in range(num_sales):
                c = random.choice(customers)[0]
                p = random.choice(products)[0]
                ch = random.choice(channels)
                amt = round(random.uniform(50, 1500), 2)
                writer.writerow([d.strftime('%Y-%m-%d'), c, p, ch, amt])
                
    # FactExpenses
    departments = ['Sales', 'Marketing', 'Engineering', 'Operations', 'Executive']
    with open(os.path.join(base_dir, 'FactExpenses.csv'), 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Date', 'ExpenseCategory', 'Department', 'ExpenseAmount', 'FixedOrVariable'])
        for d in dates:
            if d.day == 28: # Monthly payroll and major expenses
                for e in expenses:
                    for dept in departments:
                        if random.random() > 0.5:
                            amt = round(random.uniform(5000, 20000), 2)
                            fv = 'Fixed' if e in ['R&D', 'G&A'] else 'Variable'
                            writer.writerow([d.strftime('%Y-%m-%d'), e, dept, amt, fv])
            else:
                # Daily small expenses
                if random.random() > 0.8:
                    e = random.choice(expenses)
                    dept = random.choice(departments)
                    amt = round(random.uniform(100, 500), 2)
                    writer.writerow([d.strftime('%Y-%m-%d'), e, dept, amt, 'Variable'])

    # Get end of month dates
    eom_dates = []
    for y in range(2023, 2025):
        for m in range(1, 13):
            last_day = calendar.monthrange(y, m)[1]
            eom_dates.append(date(y, m, last_day))

    # FactCashFlow
    opening_cash = 1000000.0
    with open(os.path.join(base_dir, 'FactCashFlow.csv'), 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Date', 'CashIn', 'CashOut', 'OpeningCash', 'ClosingCash'])
        for eom in eom_dates:
            cash_in = round(random.uniform(50000, 150000), 2)
            cash_out = round(random.uniform(80000, 120000), 2)
            closing_cash = opening_cash + cash_in - cash_out
            writer.writerow([eom.strftime('%Y-%m-%d'), cash_in, cash_out, opening_cash, closing_cash])
            opening_cash = closing_cash

    # FactCustomers
    active = 50
    with open(os.path.join(base_dir, 'FactCustomers.csv'), 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Date', 'NewCustomers', 'ChurnedCustomers', 'ActiveCustomers'])
        for eom in eom_dates:
            new_c = random.randint(5, 20)
            churn_c = random.randint(0, 5)
            active = active + new_c - churn_c
            writer.writerow([eom.strftime('%Y-%m-%d'), new_c, churn_c, active])
            
    # ForecastAssumptions
    with open(os.path.join(base_dir, 'ForecastAssumptions.csv'), 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['RevenueGrowthPct', 'ExpenseGrowthPct', 'ChurnRatePct', 'CashCollectionDelay', 'ForecastMonths'])
        writer.writerow([0.05, 0.02, 0.01, 30, 12])
        
    print("Successfully generated all mock data CSV files.")

if __name__ == '__main__':
    generate_data()
