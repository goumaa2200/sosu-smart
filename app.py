import streamlit as st

# إعداد واجهة Sosu Engine
st.set_page_config(page_title="Sosu Engine", page_icon="🇩🇰")

st.title("🇩🇰 Sosu Engine")
st.write("مساعد التوثيق الذكي لموظفي الرعاية في الدنمارك")
st.markdown("---")

# 1. اختيار النظام
st.subheader("1. اختر النظام المستهدف")
system = st.radio("أين تود التوثيق الآن؟", ("Cura 🖥️", "Nexus 📱"), horizontal=True)

# 2. الميكروفون
st.subheader("2. سجل ملاحظتك")
if st.button("🎤 بدء التسجيل الصوتي"):
    st.info("جاري الاتصال بـ Gemini Advanced لمعالجة صوتك بالدنماركية...")

# 3. النتيجة النهائية
st.divider()
st.subheader("📄 النص المقترح للتوثيق:")
st.text_area("", placeholder="سيظهر التقرير هنا لتنسخه مباشرة...", height=250)

st.caption("Sosu Engine © 2026")
