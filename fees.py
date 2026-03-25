from config import Fee_type

# List all fee here
# In the future, need to create different fee sets
Shopee_fee:{str, Fee_type} = {
    "Platform":Fee_type(percent=0.135,fixed=0,description="Phí sàn cố định"),
    "Piship":Fee_type(percent=0,fixed=1700,description="Phí chương trình Piship"),
    "Payment":Fee_type(percent=0.05,fixed=0,description="Phí thanh toán"),
    "Ha_tang":Fee_type(percent=0,fixed=3000,description="Phí hạ tầng"),
    "Voucher_Extra":Fee_type(percent=0.04,fixed=50000,description="Phí tham gia voucher Extra (tối đa 50k)"), # Bc the max amount for this fee is 50k -> fixed applied in that case?
    "TNCN_Shopee":Fee_type(percent=0.015,fixed=0,description="Thuế TNCN sàn thu"),
    # Add new Shopee fees here
}

Tax:{str, Fee_type} = {
    "TNCN_hkd":Fee_type(percent=0.17,fixed=0,description="Thuế TNCN hộ kinh doanh"),
}
