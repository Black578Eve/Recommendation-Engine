import streamlit as st
import pandas as pd
import plotly.express as px

st.title("🛍️ Recommendation Engine 🛒 🛒")

recommendations = {
    'Phone': {'case': 18, 'earpiece': 12, 'charger': 15, 'screen guard': 14},
    'Laptop': {'mouse': 16, 'bag': 12, 'charger': 9, 'keyboard': 7},
    'Shoes': {'socks': 20, 'laces': 8, 'shoe polish': 6, 'shoe cleaner': 10},
    'Rice': {'oil': 17, 'tomato': 15, 'pepper': 11, 'onion': 13},
    'tv': {'decoder': 14, 'wall mount': 10, 'hdmi cable': 9, 'remote': 5},
    'Wig': {'wig cap': 16, 'edge control': 11, 'hair spray': 13, 'wig stand': 7},
    'Bag': {'wallet': 12, 'sunglasses': 8, 'makeup pouch': 10, 'key holder': 6},
    'Perfume': {'body spray': 14, 'lotion': 11, 'roll-on': 9, 'soap': 7},
    'Watch': {'bracelet': 9, 'watch box': 6, 'battery': 12, 'strap': 8},
    'Skincare': {'sunscreen': 15, 'face wash': 13, 'moisturizer': 12, 'serum': 10},
    'Headphones': {'headphone case': 11, 'aux cable': 8, 'ear pads': 6, 'stand': 5},
    'Gaming console': {'controller': 18, 'game disc': 16, 'headset': 12, 'charging dock': 9},
}


selected = st.selectbox("Customer bought:", list(recommendations.keys()))

if st.button("Recommend"):
    data = recommendations[selected]

    df = pd.DataFrame({
        'product': list(data.keys()),
        'times_bought_together': list(data.values())
    })

    st.success(f"People who bought {selected} also bought:")
    st.dataframe(df)

    fig = px.bar(df, x='product', y='times_bought_together',
                 title=f"Top recommendations for {selected}")
    st.plotly_chart(fig)
