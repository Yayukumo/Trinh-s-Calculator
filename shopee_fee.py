import streamlit as st

from fees import Shopee_fee
from backend import shopee_selling_price, total_tax_hkd

cost = st.number_input("Chi phí",min_value=1,value=1000,step=1000)
desired_income = st.number_input("Lợi nhuận mong muốn", value=1000,step=1000)

if st.button("Xem giá bán"):

    price = shopee_selling_price(cost, desired_income)
    tax = total_tax_hkd(desired_income)

    # Thông tin đầu vào
    st.markdown(f"""
### Thông tin đầu vào
- Chi phí: **{cost:,.0f}đ**
- Lợi nhuận mong muốn: **{desired_income:,.0f}đ**
""")

    # Thuế
    st.markdown(f"""
### Thuế HKD Red Bean
- Thuế TNCN (17% lợi nhuận): **{tax:,.0f}đ**
- Thuế Shopee: xem bên dưới
""")

    # 🔹 Phí Shopee, cần sửa lại để print ra từng loại phí
    st.markdown("### Phí Shopee")
    st.write(f"Tổng phí Shopee: {int(price - cost - desired_income - total_tax_hkd(desired_income)):,}")
    # for fee, amount in Shopee_fee.items():
    #     st.markdown(f"- Phí {fee}: **{amount.percent * 100:.0f}%**")

    # 🔹 Giá bán cuối cùng
    st.markdown(f"""
### 💰 Giá bán đề xuất
👉 **{price:,.0f}đ**
""")