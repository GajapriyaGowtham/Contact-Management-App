import streamlit as st
import pymysql
import pandas as pd

st.title("Contact Management Application")
st.write("Manage contacts with Create, View, Update, and Delete operations.")


# DATABASE CONNECTION
def connect_db():
    conn = pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="contact_db",
        cursorclass=pymysql.cursors.DictCursor
    )
    return conn


# SIDEBAR MENU
st.sidebar.title("Contact Manager")

menu = [
    "Create Contact",
    "View Contacts",
    "Update Contact",
    "Delete Contact"
]

choice = st.sidebar.selectbox("Menu", menu)


# CREATE CONTACT
if choice == "Create Contact":

    st.subheader("Add New Contact")

    first = st.text_input("First Name")
    last = st.text_input("Last Name")
    address = st.text_area("Address")
    email = st.text_input("Email")
    phone = st.text_input("Phone Number")

    if st.button("Add Contact"):

        if first == "" or email == "" or phone == "":
            st.warning("Please fill required fields")

        else:
            conn = connect_db()

            cursor = conn.cursor()

            sql = """
            INSERT INTO contacts
            (first_name,last_name,address,email,phone)
            VALUES (%s,%s,%s,%s,%s)
            """

            cursor.execute(sql, (first, last, address, email, phone))

            conn.commit()

            st.success("Contact Added Successfully")

            conn.close()

           


# VIEW CONTACTS
elif choice == "View Contacts":

    st.subheader("All Contacts")

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM contacts")

    data = cursor.fetchall()

    df = pd.DataFrame(data)

    st.dataframe(df)

    conn.close()


# UPDATE CONTACT
elif choice == "Update Contact":

    st.subheader("Update Email Address")

    old_email = st.text_input("Enter Existing Email")
    new_email = st.text_input("Enter New Email")

    if st.button("Update Email"):

        conn = connect_db()

        cursor = conn.cursor()

        sql = "UPDATE contacts SET email=%s WHERE email=%s"

        cursor.execute(sql, (new_email, old_email))

        conn.commit()

        if cursor.rowcount == 0:
            st.warning("Contact not found")
        else:
            st.success("Email Updated Successfully")

        conn.close()


# DELETE CONTACT
elif choice == "Delete Contact":

    st.subheader("Delete Contact")

    email = st.text_input("Enter Email to Delete")

    if st.button("Delete Contact"):

        conn = connect_db()

        cursor = conn.cursor()

        sql = "DELETE FROM contacts WHERE email=%s"

        cursor.execute(sql, (email,))

        conn.commit()

        if cursor.rowcount == 0:
            st.warning("Contact not found")
        else:
            st.success("Contact Deleted Successfully")

            cursor.execute("SELECT * FROM contacts")

            data = cursor.fetchall()

            df = pd.DataFrame(data)

            st.subheader("Updated Contact List")

            st.dataframe(df)

        conn.close()