import streamlit as st

st.set_page_config(layout="wide", page_title="Yönelt Komuta Merkezi")

st.title("🚀 Yönelt Komuta Merkezi")

# Kullanıcının istediği adresi yazabileceği kutu
hedef_adres = st.text_input("Açmak istediğiniz web sitesini veya bağlantıyı yazın:", "https://www.google.com")

# Kalkan korumalı ve tek dokunuşluk yönelt tuşu
if st.button("🚀 YÖNELT"):
    if hedef_adres:
        # Tarayıcı engeline ve yönlendirme hatalarına takılmadan güvenli açılış
        st.markdown(f'<meta http-equiv="refresh" content="0;url={hedef_adres}">', unsafe_allow_html=True)
        st.success(f"'{hedef_adres}' adresine yönlendiriliyorsunuz...")