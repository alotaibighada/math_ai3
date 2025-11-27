import streamlit as st

# إعداد الصفحة
st.set_page_config(page_title="Math AI – البرنامج الحسابي", layout="centered")

# CSS لتحسين الواجهة والألوان
st.markdown("""
<style>
.stApp {
    background-image: linear-gradient(rgba(0,0,0,0.5), rgba(0,0,0,0.5)),
                      url("https://images.unsplash.com/photo-1518770660439-4636190af475?auto=format&fit=crop&w=1050&q=80");
    background-size: cover;
    background-attachment: fixed;
    color: white;
    font-family: Arial, sans-serif;
}
/* مربعات إدخال الأرقام */
.stNumberInput>div>div>input {
    background: rgba(255,255,255,0.95);
    color: black;
    font-size: 1.3em;
    padding: 0.5em;
    border-radius: 5px;
    border: 1px solid #ccc;
    text-align: center;
}
/* زر الحساب */
.stButton>button {
    background-color: #4CAF50;
    color: white;
    height: 3em;
    width: 100%;
    border-radius: 8px;
    border: none;
    font-weight: bold;
    font-size: 1.2em;
}
/* أزرار العمليات الحسابية */
.op-buttons button {
    padding: 0.6em 1.2em;
    margin: 0.2em;
    border-radius: 5px;
    font-size: 1.2em;
    font-weight: bold;
    color: white;
    border: none;
    cursor: pointer;
}
/* تحسين وضوح الناتج */
.stAlert {
    background-color: rgba(0, 0, 0, 0.6) !important;
    color: #FFD700 !important;
    font-size: 1.4em;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# عنوان البرنامج
st.title("Math AI – البرنامج الحسابي 🧮")
st.markdown("مرحبًا! أدخل الرقمين، اختر العملية الحسابية، واضغط على **احسب** للحصول على النتيجة.")

# إدخال الأرقام
col1, col2 = st.columns(2)
num1 = col1.number_input("الرقم الأول:", value=0)
num2 = col2.number_input("الرقم الثاني:", value=0)

# أزرار العمليات الحسابية مع ألوان مختلفة
operations = {"جمع": "#FF6347", "طرح": "#1E90FF", "ضرب": "#3CB371", "قسمة": "#DAA520"}
st.markdown("اختر العملية الحسابية:")
col_op1, col_op2, col_op3, col_op4 = st.columns(4)
op_selected = None
for col, (op_name, color) in zip([col_op1, col_op2, col_op3, col_op4], operations.items()):
    if col.button(op_name):
        op_selected = op_name

# سجل النتائج
if 'history' not in st.session_state:
    st.session_state.history = []

# الحساب وتنفيذ العملية
if op_selected:
    result = None
    symbol = ""
    if op_selected == "جمع":
        result = num1 + num2
        symbol = "+"
    elif op_selected == "طرح":
        result = num1 - num2
        symbol = "-"
    elif op_selected == "ضرب":
        result = num1 * num2
        symbol = "×"
    elif op_selected == "قسمة":
        if num2 != 0:
            result = num1 / num2
            symbol = "÷"
        else:
            st.error("❌ لا يمكن القسمة على صفر")
    
    if result is not None:
        st.success(f"{num1} {symbol} {num2} = {result}")
        st.session_state.history.append(f"{num1} {symbol} {num2} = {result}")

# عرض سجل النتائج
if st.session_state.history:
    st.subheader("📜 سجل العمليات السابقة")
    for idx, item in enumerate(reversed(st.session_state.history), 1):
        st.write(f"{idx}. {item}")

# أزرار إضافية للتفاعل
col_reset, col_clear = st.columns(2)
if col_reset.button("🔄 إعادة تعيين الأرقام"):
    st.experimental_rerun()
if col_clear.button("🗑️ مسح سجل النتائج"):
    st.session_state.history = []
    st.experimental_rerun()

st.info("يمكنك كتابة الأرقام مباشرة، اختيار العملية الحسابية، ومتابعة سجل العمليات بسهولة.")
