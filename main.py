import  streamlit as st

name = st.text_input("Enter Your Name")
fname = st.text_input("Enter Your Father Name")
sname = st.text_input("Enter Your Mother Name")
vname = st.text_input("Enter Your Brother/Sister Name")
adr =  st.text_area("Enter Your Address")
school = st.text_area("Enter Your School Name")
town = st.text_input("Enter Your City/Town Name")
classdata = st.selectbox("Enter Your Class :",(1,2,3,4,5,6,7,8,9,10))

button = st.button("Done")
if button :
    st.markdown(f"""
    Name :{name},
    Father Name :{fname},
    Mother Name :{sname},
    Brother/Sister Name :{vname},
    Address :{adr},
    School Name :{school},
    City/Town Name :{town},
    class :{classdata}""")


