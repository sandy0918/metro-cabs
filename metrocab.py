import streamlit as st
st.title("metro and cab booking")
stations=["LB nagar",
          "Dsln",
          "Malakpet",
          "kooti"]
from_station=st.selectbox("from station",stations)
to_station=st.selectbox("To station",stations)
ticket=st.number_input("No of tickets",min_value=1,value=1)
need_cab=st.radio("Do you need cab?",["Yes","No"],index=None)
cab_destination=""
cab_fare=0
if need_cab=="Yes":
    cab_destination=st.text_input("Enter your cab destination")
    cab_fare=130
if st.button("Book"):
    if from_station==to_station:
        st.error("Both stations are same")
    else:
        metro_fare=30*ticket
        total=metro_fare+cab_fare
        st.success("Booking Done")
        st.subheader("***Bill Details***")
        st.write(f"From station:{from_station}")
        st.write(f"To station:{to_station}")
        st.write(f"Tickets:{ticket}")
        st.write(f"Metro:{metro_fare}")
        if need_cab=="Yes":
            st.write(f"Cab from:{to_station}")
            st.write(f"to:{cab_destination}")
            st.write(f"cab bill:{cab_fare}")
            st.write(f"---total---{total}")