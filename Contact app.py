import streamlit as st
import pymysql
import pandas as pd
import re

st.title("Contact Management Application")
st.write("Manage contacts with Create, View, Update, and Delete operations.")



# DATABASE CONNECTION

def connect_db():
    try:
        conn = pymysql.connect(
            host="localhost",
            user="root",
            password="",
            database="contact_db",
            cursorclass=pymysql.cursors.DictCursor
        )
        return conn
    except Exception as e:
        st.error(f"Database connection failed: {e}")
        return None



# EMAIL VALIDATION

def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email)



# SIDEBAR MENU

st.sidebar.title("Contact Manager")

menu = ["Create Contact", "View Contacts", "Update Contact", "Delete Contact"]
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

        elif not validate_email(email):
            st.error("Invalid email format")

        else:
            conn = connect_db()

            try:
                with conn.cursor() as cursor:

                    # Check duplicate email
                    cursor.execute(
                        "SELECT * FROM contacts WHERE email=%s",
                        (email,)
                    )

                    if cursor.fetchone():
                        st.warning("Email already exists")

                    else:
                        sql = """
                        INSERT INTO contacts
                        (first_name,last_name,address,email,phone)
                        VALUES (%s,%s,%s,%s,%s)
                        """

                        cursor.execute(
                            sql,
                            (first,last,address,email,phone)
                        )

                        conn.commit()

                        st.success("Contact Added Successfully")

            except Exception as e:
                st.error(f"Error: {e}")

            finally:
                conn.close()



# VIEW CONTACTS

elif choice == "View Contacts":

    st.subheader("All Contacts")

    conn = connect_db()

    try:
        with conn.cursor() as cursor:

            cursor.execute("SELECT * FROM contacts")

            data = cursor.fetchall()

            df = pd.DataFrame(data)

            st.dataframe(df)

    except Exception as e:
        st.error(e)

    finally:
        conn.close()



# UPDATE CONTACT

elif choice == "Update Contact":

    st.subheader("Update Phone Number")

    email = st.text_input("Enter Email")
    new_phone = st.text_input("New Phone Number")

    if st.button("Update"):

        conn = connect_db()

        try:
            with conn.cursor() as cursor:

                sql = "UPDATE contacts SET phone=%s WHERE email=%s"

                cursor.execute(sql,(new_phone,email))

                conn.commit()

                if cursor.rowcount == 0:
                    st.warning("Contact not found")

                else:
                    st.success("Contact Updated")

        except Exception as e:
            st.error(e)

        finally:
            conn.close()



# DELETE CONTACT

elif choice == "Delete Contact":

    st.subheader("Delete Contact")

    email = st.text_input("Enter Email")

    if st.button("Delete"):

        conn = connect_db()

        try:
            with conn.cursor() as cursor:

                sql = "DELETE FROM contacts WHERE email=%s"

                cursor.execute(sql,(email,))
                conn.commit()

                if cursor.rowcount == 0:
                    st.warning("Contact not found")

                else:
                    st.success("Contact Deleted")

        except Exception as e:
            st.error(e)

        finally:
            conn.close()

