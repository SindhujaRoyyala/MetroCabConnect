import streamlit as st
name=st.text_input("Full Name")
email=st.text_input("Email")
mobile=st.text_input("Mobile Number")
stations=["Select Station","JNTUH","KPHB","Miyapur","Ameerpet","Secunderabad","MG Bus Station","LB Nagar","Nagole","Hitech City"]
from_station=st.selectbox("From_station", stations)
to_station=st.selectbox("To_station", stations)
ticket=st.number_input("Number of Tickets",min_value=1,value=1)
cab_required=st.radio("Do you need a Cab?",["Yes","No"],index=None)
if cab_required=="Yes":
    destination=st.text_input("Final Destination")
if st.button("Book "):
   if from_station==  to_station:
        st.error("Please select correct stations")
   else:
        bill=40*ticket
        st.subheader("Metro Ticket Details")
        st.write("Name:",name)
        st.write("Mobile :",mobile)
        st.write("From Station:",from_station)
        st.write("To Station:",to_station)
        st.write("Tickets:",ticket)
        st.write("Total Bill:",bill)

        if cab_required=="Yes":
            st.subheader("Cab Deatils")
            st.write("PickUp:",to_station)
            st.write("Drop:",destination)
        else:
            st.write("Cab not requires")