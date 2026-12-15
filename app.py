import streamlit as st
from config import config
import json
from datetime import datetime
import mysql.connector as con
mydb=con.connect(host=config.DB_Host,user=config.DB_User,password=config.DB_Password)
mycursor=mydb.cursor()

# Initialize session state
if 'users' not in st.session_state:
    mycursor.execute("USE Bakery;")
    q1="Select * from employee as emp where e_desgn='admin';"
    q2="Select * from Cust1;"
    q3="Select * from employee as emp where e_desgn='employee';"
    mycursor.execute(q1)
    admins=mycursor.fetchall()
    mycursor.execute(q2)
    employees=mycursor.fetchall()
    mycursor.execute(q3)
    customers=mycursor.fetchall()
    st.session_state['users'] = {
        'admin': {
            'password': 'admin123',
            'name': 'Admin User',
            'mobile': '1234567890',
            'role': 'admin'
        },
        'employee1': {
            'password': 'emp123',
            'name': 'John Employee',
            'mobile': '9876543210',
            'role': 'employee'
        },
        'customer1': {
            'password':'cust123',
            'name': 'Alice Customer',
            'mobile': '5555555555',
            'role': 'customer'
        }
    }

if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'current_user' not in st.session_state:
    st.session_state.current_user = None
if 'cart' not in st.session_state:
    st.session_state.cart = []

# Sample bakery data
q4="SELECT DISTINCT (product_type) FROM Bakery.product1"
mycursor.execute(q4)
#categories = [item[0] for item in mycursor.fetchall()]
categories = ["Cakes", "Pastries", "Breads", "Cookies", "Donuts"]
bakery_items = {
    "Cakes": [
        {"id": 1, "name": "Chocolate Cake", "price": 12.99, "description": "Rich chocolate cake with frosting"},
        {"id": 2, "name": "Vanilla Cake", "price": 10.99, "description": "Classic vanilla flavor"},
        {"id": 3, "name": "Red Velvet", "price": 14.99, "description": "Cream cheese frosting"}
    ],
    "Pastries": [
        {"id": 4, "name": "Croissant", "price": 3.99, "description": "Buttery and flaky"},
        {"id": 5, "name": "Danish Pastry", "price": 4.50, "description": "Fruit-filled delight"},
        {"id": 6, "name": "Éclair", "price": 5.25, "description": "Cream filled pastry"}
    ],
    "Breads": [
        {"id": 7, "name": "Sourdough", "price": 6.99, "description": "Artisan sourdough bread"},
        {"id": 8, "name": "Baguette", "price": 4.99, "description": "French style baguette"},
        {"id": 9, "name": "Whole Wheat", "price": 5.50, "description": "Healthy whole wheat bread"}
    ],
    "Cookies": [
        {"id": 10, "name": "Chocolate Chip", "price": 2.99, "description": "Classic chocolate chip"},
        {"id": 11, "name": "Oatmeal Raisin", "price": 2.75, "description": "Hearty oatmeal with raisins"},
        {"id": 12, "name": "Sugar Cookie", "price": 2.50, "description": "Sweet and simple"}
    ],
    "Donuts": [
        {"id": 13, "name": "Glazed Donut", "price": 1.99, "description": "Classic glazed"},
        {"id": 14, "name": "Chocolate Donut", "price": 2.25, "description": "Chocolate frosted"},
        {"id": 15, "name": "Jelly Donut", "price": 2.50, "description": "Filled with jelly"}
    ]
}


def login_page():
    st.title("🍰 Bakery Management System - Login")
    
    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submit = st.form_submit_button("Login")
        
        if submit:
            if username in st.session_state.users:
                if st.session_state.users[username]['password'] == password:
                    st.session_state.logged_in = True
                    st.session_state.current_user = username
                    st.success(f"Welcome {st.session_state.users[username]['name']}!")
                    st.rerun()
                else:
                    st.error("Invalid password!")
            else:
                st.error("Username not found!")

def signup_page():
    st.title("🍰 Bakery Management System - Sign Up")
    
    with st.form("signup_form"):
        name = st.text_input("Full Name")
        mobile = st.text_input("Mobile Number")
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        confirm_password = st.text_input("Confirm Password", type="password")
        role = st.selectbox("Role", ["customer", "employee"])
        submit = st.form_submit_button("Sign Up")
        
        if submit:
            if username in st.session_state.users:
                st.error("Username already exists!")
            elif password != confirm_password:
                st.error("Passwords do not match!")
            elif not all([name, mobile, username, password]):
                st.error("Please fill all fields!")
            else:
                st.session_state.users[username] = {
                    'password': password,
                    'name': name,
                    'mobile': mobile,
                    'role': role
                }
                st.success("Account created successfully! Please login.")
                st.session_state.show_login = True
                st.rerun()

def customer_dashboard():
    st.title(f"🍰 Welcome to Our Bakery, {st.session_state.users[st.session_state.current_user]['name']}!")
    
    # Category selection
    st.subheader("Browse Categories")
    selected_category = st.selectbox("Choose a category:", categories)
    
    # Display items in selected category
    if selected_category in bakery_items:
        st.subheader(f"{selected_category}")
        
        items = bakery_items[selected_category]
        cols = st.columns(3)
        
        for i, item in enumerate(items):
            with cols[i % 3]:
                st.write(f"**{item['name']}**")
                st.write(f"${item['price']:.2f}")
                st.write(item['description'])
                
                if st.button(f"Add to Cart", key=f"add_{item['id']}"):
                    st.session_state.cart.append(item)
                    st.success(f"Added {item['name']} to cart!")
    
    # Cart section
    st.subheader("🛒 Your Cart")
    if st.session_state.cart:
        total = 0
        for item in st.session_state.cart:
            st.write(f"- {item['name']}: ${item['price']:.2f}")
            total += item['price']
        
        st.write(f"**Total: ${total:.2f}**")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("Clear Cart"):
                st.session_state.cart = []
                st.rerun()
        with col2:
            if st.button("Checkout"):
                st.success("Order placed successfully! Thank you for your purchase.")
                st.session_state.cart = []
                st.rerun()
    else:
        st.info("Your cart is empty!")

def employee_dashboard():
    st.title(f"👨‍💼 Employee Dashboard")
    st.write(f"Welcome, {st.session_state.users[st.session_state.current_user]['name']}!")
    
    st.subheader("Available Categories & Items")
    for category, items in bakery_items.items():
        with st.expander(f"{category} ({len(items)} items)"):
            for item in items:
                st.write(f"**{item['name']}** - ${item['price']:.2f}")
                st.write(f"  {item['description']}")

def admin_dashboard():
    st.title(f"👑 Admin Dashboard")
    st.write(f"Welcome, {st.session_state.users[st.session_state.current_user]['name']}!")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("User Management")
        st.write(f"Total Users: {len(st.session_state.users)}")
        
        for username, user_info in st.session_state.users.items():
            with st.expander(f"{username} ({user_info['role']})"):
                st.write(f"Name: {user_info['name']}")
                st.write(f"Mobile: {user_info['mobile']}")
                st.write(f"Role: {user_info['role']}")
    
    with col2:
        st.subheader("Inventory Management")
        total_items = sum(len(items) for items in bakery_items.values())
        st.write(f"Total Items: {total_items}")
        
        for category, items in bakery_items.items():
            st.write(f"**{category}**: {len(items)} items")

def main_app():
    if not st.session_state.logged_in:
        col1, col2 = st.columns([1, 1])
        with col1:
            if st.button("Login"):
                st.session_state.show_login = True
                st.session_state.show_signup = False
        with col2:
            if st.button("Sign Up"):
                st.session_state.show_login = False
                st.session_state.show_signup = True
        
        if 'show_login' not in st.session_state or st.session_state.show_login:
            login_page()
        elif st.session_state.show_signup:
            signup_page()
    else:
        # Logout button
        if st.sidebar.button("Logout"):
            st.session_state.logged_in = False
            st.session_state.current_user = None
            st.session_state.cart = []
            st.rerun()
        
        # User info in sidebar
        st.sidebar.write(f"Logged in as: {st.session_state.current_user}")
        st.sidebar.write(f"Role: {st.session_state.users[st.session_state.current_user]['role']}")
        
        # Role-based routing
        user_role = st.session_state.users[st.session_state.current_user]['role']
        
        if user_role == 'customer':
            customer_dashboard()
        elif user_role == 'employee':
            employee_dashboard()
        elif user_role == 'admin':
            admin_dashboard()

if __name__ == "__main__":
    st.set_page_config(
        page_title="Bakery Management System",
        page_icon="🍰",
        layout="wide"
    )
    main_app()