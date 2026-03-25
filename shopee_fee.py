import streamlit as st

from fees import Shopee_fee
from backend import shopee_selling_price, total_tax_hkd

cost = st.number_input("Chi phí",min_value=1,value=1000,step=1000)
desired_income = st.number_input("Lợi nhuận mong muốn", value=1000,step=1000)

if st.button("Xem giá bán"):

    price = shopee_selling_price(cost, desired_income)
    tax = total_tax_hkd(desired_income)
    total_shopee_fee = sum(price * fee.percent + fee.fixed for fee in Shopee_fee.values())

    # Thông tin đầu vào
    st.markdown(f"""
### Thông tin đầu vào
- Chi phí: **{cost:,.0f}đ**
- Lợi nhuận mong muốn: **{desired_income:,.0f}đ**
""")

    # Thuế
    st.markdown(f"### Thuế HKD Red Bean\n- Thuế TNCN: **{tax:,.0f}đ**")

    # Phí Shopee, cần sửa lại để print ra từng loại phí
    st.markdown("### Phí Shopee")
    st.write(f"Tổng phí Shopee: {int(total_shopee_fee):,}")
    for fee, fee_att in Shopee_fee.items():
        st.markdown(f"- {fee_att.description}:  {(price*fee_att.percent + fee_att.fixed):,.0f} ({fee_att.percent * 100:.1f}%)")

    # Giá bán cuối cùng
    st.markdown(f"""
### Giá bán đề xuất
 **{price:,.0f}đ**
""")