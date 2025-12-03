import streamlit as st

st.title("My Calculator")
st.write("My App")

a = st.number_input("enter")

for i in range(1,11):
    st.write(f'{a}*{i} = {a*i}')

# st.image("photo.jpg")
st.image("photo.jpg", width = 100)

st.text_input("Enter your name")
st.text_area("Address")
st.number_input("Age")
st.radio("Gender",["male","female","others"])
st.selectbox("Education :",["Matric","Enter","Graduation","Intergraduation"])

st.date_input("Date of Birth")
st.time_input("time")
st.file_uploader("choose")
st.file_uploader("choose", type=[".jpg"])
st.slider("Select Range", 1,50,24)

st.checkbox("Acknowledge")

st.button("submit")

st.success("Form submitted")
st.balloons()

st.info("submitted, with warnings")

st.progress(50)

st.error("something is wrong")

st.exception(NameError("not defined"))
st.warning("warning")

# Slidebar

st.sidebar.title("Rough")
st.sidebar.write("write here")

if st.button("compeleted"):
    with st.spinner("Working..."):
        import time
        time.sleep(3)
    st.success("submitted")


weight = st.number_input("Enter weight in kg")
height = st.number_input("Enter height in m ")

if st.button('calculate'):
    BMI = weight/(height**2)
    st.write(BMI)