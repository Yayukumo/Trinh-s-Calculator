from fees import Shopee_fee, Tax

# Some basic calculation for Shopee fees:
def shopee_total_percent_fee() -> float:
    return sum(fee.percent for fee in Shopee_fee.values())
    
def shopee_total_fixed_fee() -> int:
    return sum(fee.fixed for fee in Shopee_fee.values())

# Tax TNCN for HKD:
def total_tax_hkd(desired_income) -> int:
    return desired_income*sum(tax.percent for tax in Tax.values())

print(total_tax_hkd(250000))
# Selling price on Shopee (THE MOST IMPORTANT ONE)
def shopee_selling_price(cost, desired_income) -> int:
    return (cost + desired_income + total_tax_hkd(desired_income) +  shopee_total_fixed_fee())/(1-shopee_total_percent_fee())