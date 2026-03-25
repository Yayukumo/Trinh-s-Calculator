from fees import Shopee_fee, Tax

# Some basic calculation for Shopee fees:
def shopee_total_percent_fee() -> float:
    return sum(fee.percent for fee in Shopee_fee.values())
    
def shopee_total_fixed_fee() -> int:
    return sum(fee.fixed for fee in Shopee_fee.values())

# Tax TNCN for HKD:
def total_tax_hkd(net_profit_desired) -> float:
    tax_rate = sum(tax.percent for tax in Tax.values())
    pre_tax_profit = net_profit_desired / (1 - tax_rate)
    return pre_tax_profit * tax_rate

print(total_tax_hkd(250000))
# Selling price on Shopee (THE MOST IMPORTANT ONE)
def shopee_selling_price(cost, net_profit_desired) -> int:
    return (cost 
            + net_profit_desired 
            + total_tax_hkd(net_profit_desired) 
            + shopee_total_fixed_fee()
            )/(1-shopee_total_percent_fee())