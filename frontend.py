import streamlit as st
import pandas as pd
from backend import (
    add_customer, view_all_customers, get_customer_by_id,
    update_customer, delete_customer, get_total_customers,
    get_total_revenue, get_average_customer_age,
    get_campaign_with_max_budget, get_most_profitable_campaign
)

def main():
    st.set_page_config(layout="wide")
    st.title("Marketing Campaign Management Dashboard")
    
    # !! IMPORTANT !! -> Add your details here
    st.markdown("---")
    st.markdown("**Name:** [Your Name]")
    st.markdown("**Roll No:** [Your Roll No]")
    st.markdown("---")

    menu = ["Customer Management", "Business Insights"]
    choice = st.sidebar.selectbox("Menu", menu)

    if choice == "Customer Management":
        st.subheader("Customer Relationship Management")

        crud_options = ["Create", "Read", "Update", "Delete"]
        crud_choice = st.sidebar.radio("CRUD Operations", crud_options)

        if crud_choice == "Create":
            st.subheader("Add New Customer")
            with st.form(key="add_customer_form"):
                name = st.text_input("Name")
                email = st.text_input("Email")
                age = st.number_input("Age", min_value=1, max_value=120)
                city = st.text_input("City")
                submit_button = st.form_submit_button(label="Add Customer")

                if submit_button:
                    try:
                        add_customer(name, email, int(age), city)
                        st.success(f"Successfully added customer: {name}")
                    except Exception as e:
                        st.error(f"Error: {e}. Could not add customer. Email might already exist.")

        elif crud_choice == "Read":
            st.subheader("View All Customers")
            result = view_all_customers()
            df = pd.DataFrame(result, columns=['ID', 'Name', 'Email', 'Age', 'City'])
            st.dataframe(df, use_container_width=True)

        elif crud_choice == "Update":
            st.subheader("Update Customer Information")
            
            # Dropdown to select a customer to update
            all_customers = view_all_customers()
            customer_list = [f"{c[0]} - {c[1]}" for c in all_customers]
            selected_customer_str = st.selectbox("Select Customer to Update", customer_list)
            
            if selected_customer_str:
                selected_customer_id = int(selected_customer_str.split(" - ")[0])
                customer_data = get_customer_by_id(selected_customer_id)
                
                if customer_data:
                    with st.form(key="update_customer_form"):
                        name = st.text_input("Name", value=customer_data[0])
                        email = st.text_input("Email", value=customer_data[1])
                        age = st.number_input("Age", min_value=1, max_value=120, value=customer_data[2])
                        city = st.text_input("City", value=customer_data[3])
                        submit_button = st.form_submit_button(label="Update Customer")

                        if submit_button:
                            try:
                                update_customer(selected_customer_id, name, email, int(age), city)
                                st.success(f"Successfully updated customer ID: {selected_customer_id}")
                            except Exception as e:
                                st.error(f"Error: {e}")

        elif crud_choice == "Delete":
            st.subheader("Delete a Customer")
            
            all_customers = view_all_customers()
            customer_list = [f"{c[0]} - {c[1]}" for c in all_customers]
            selected_customer_str = st.selectbox("Select Customer to Delete", customer_list, key="delete_select")

            if selected_customer_str:
                selected_customer_id = int(selected_customer_str.split(" - ")[0])
                
                if st.button("Delete Selected Customer"):
                    try:
                        delete_customer(selected_customer_id)
                        st.success(f"Successfully deleted customer ID: {selected_customer_id}")
                        st.experimental_rerun()
                    except Exception as e:
                        st.error(f"Error: {e}")

    elif choice == "Business Insights":
        st.subheader("Key Business Intelligence Metrics")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric(label="Total Customers", value=get_total_customers())
        with col2:
            st.metric(label="Total Revenue Generated", value=f"${get_total_revenue():,.2f}")
        with col3:
            st.metric(label="Average Customer Age", value=f"{get_average_customer_age():.1f} years")

        st.markdown("---")
        st.subheader("Campaign Performance")
        
        max_budget_campaign = get_campaign_with_max_budget()
        most_profitable_campaign = get_most_profitable_campaign()

        col4, col5 = st.columns(2)
        with col4:
            if max_budget_campaign:
                st.info(f"**Campaign with Max Budget:** {max_budget_campaign[0]} (${max_budget_campaign[1]:,.2f})")
            else:
                st.info("No campaign data available.")

        with col5:
            if most_profitable_campaign:
                st.success(f"**Most Profitable Campaign:** {most_profitable_campaign[0]} (${most_profitable_campaign[1]:,.2f} revenue)")
            else:
                st.success("No profitable campaign data available.")


if __name__ == '__main__':
    main()