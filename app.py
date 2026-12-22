import streamlit as st
import sqlite3
import pandas as pd

# connect to the database file (creates it if it doesn't exist)
conn = sqlite3.connect("invoice.db", check_same_thread=False)
c = conn.cursor()

# make the table once
c.execute("""CREATE TABLE IF NOT EXISTS invoice (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    inv_num TEXT,
    beo TEXT,
    inv_amt REAL
)""")
conn.commit()

st.title("Procurement Tracker")

# form to collect input
with st.form("add_form", clear_on_submit=True):
    inv_num = st.text_input("Invoice Number")
    beo = st.text_input("BEO Number")
    inv_amt = st.number_input("Invoice Amount", min_value=0.0, format="%.2f")
    submit = st.form_submit_button("Save")

# save to the database when the button is clicked
if submit:
    if inv_num == "":
        st.warning("Please enter an invoice number")
    else:
        c.execute("INSERT INTO invoice (inv_num, beo, inv_amt) VALUES (?, ?, ?)", (inv_num, beo, inv_amt))
        conn.commit()
        st.success("Saved!")

# retrieve and search
search = st.text_input("Search by invoice number")
if search:
    c.execute("SELECT inv_num, beo, inv_amt FROM invoice WHERE inv_num LIKE ?", (f"%{search}%",))
else:
    c.execute("SELECT inv_num, beo, inv_amt FROM invoice")

rows = c.fetchall()
st.dataframe(pd.DataFrame(rows, columns=["Invoice Number", "BEO Number", "Invoice Amount"]))