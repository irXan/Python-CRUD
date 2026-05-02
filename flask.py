import streamlit as st

class Car:
    def __init__(self, name, model, color):
        self.name = name
        self.model = model
        self.color = color
        self._is_bought_out = True

    def purchased(self):
        self._is_bought_out = True
        return f"Purchased: {self.name} | {self.model} | ({self.color})"

    def sold(self):
        self._is_bought_out = False
        return f"Sold: {self.name} | {self.model} | ({self.color})"
        
    @property    
    def is_bought_out(self):
        return self._is_bought_out
    
    @is_bought_out.setter  
    def is_bought_out(self, value):
        self._is_bought_out = value

# user_decision = False
# while(user_decision != "1" and user_decision != "2"):
#     user_decision=input("\nPlease specifiy if you are here to Sell OR Purchase?\n\nOptions:\n(1).Purchase\n(2).Sell\n\n Select an Option: ")

# if user_decision == "1" or user_decision == "2":
#     user_car_name = input("Enter Your Car Name: ")
#     user_car_model = input("Enter Your Car Model: ")
#     user_car_color = input("Enter Your Car Color: ")

#     showroom = Car(user_car_name, user_car_model, user_car_color)

#     if user_decision == "2":
#        print(showroom.sold())
#     else:
#         showroom.is_bought_out=True
#         print(showroom.purchased())

st.set_page_config(page_title= "CAR RENTAL", page_icon="🚓")
st.title(" Car Showroom")
st.write("Buy or Sell cars using")

if "car" not in st.session_state:
    st.session_state.car = None

with st.form("Car form"):
    st.subheader("Enter Car Details")
    col1,col2=st.columns(2)

    with col1:
        action=st.radio("Action",["Purchase","Sell"])
        name=st.text_input("Car Name" , placeholder="e.g Honda")

    with col2:
        model=st.text_input("Car model",placeholder="e.g Civic")
        color=st.text_input("Car color",placeholder="e.g pink")
    
    submitted=st.form_submit_button("Submit")
            
if submitted:
    if name and model and color:
        st.session_state.car=Car(name,model,color)

        if action=="Purchase":
            result=st.session_state.car.purchased()
            st.success(result)
        else:
            result = st.session_state.car.sold()
            st.info(result)

    else:
        st.error("Please fill all fields")

if st.session_state.car:
    st.divider()
    st.subheader("Current Car Status")
    st.write(f"**Car:** {st.session_state.car.name} {st.session_state.car.model}")
    st.write(f"**Status:** {'Owned' if st.session_state.car.is_bought_out else 'Not Owned'}")