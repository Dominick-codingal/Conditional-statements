actual_cost = float(input("Enter the actual product Price"))
sale_amount =  float(input("Enter the sale Amount"))

if(sale_amount > actual_cost):
    amount = sale_amount - actual_cost
    print("Totol Profit = {0}". format(amount))
else:
    print("No profit!!!!")    
