from config import Fee_type

# List all fee here
# In the future, need to create different fee sets
Shopee_fee:{str, Fee_type} = {
    "Platform":Fee_type(percent=0.135,fixed=0),
    "Piship":Fee_type(percent=0,fixed=1700),
    "Payment":Fee_type(percent=0.05,fixed=0),
    "Ha_tang":Fee_type(percent=0,fixed=3000),
    "Voucher_Extra":Fee_type(percent=0.04,fixed=50000), # Bc the max amount for this fee is 50k -> fixed applied in that case?
    "TNCN_Shopee":Fee_type(percent=0.015,fixed=0),
    # Add new Shopee fees here
}

Tax:{str, Fee_type} = {
    "TNCN_hkd":Fee_type(percent=0.17,fixed=0),
}


