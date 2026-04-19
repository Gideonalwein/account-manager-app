import streamlit as st
import pandas as pd
from database import (
    create_table,
    insert_account,
    get_all_accounts,
    delete_account,
    update_account
)

st.set_page_config(page_title="Account Manager", page_icon="🔐")

create_table()

st.title("🔐 Account Manager System")

# -----------------------------
# Add New Account
# -----------------------------
st.subheader("Add New Account")

project_name = st.text_input("Project Name")
name = st.text_input("Account Holder Name")
email = st.text_input("Email")
password = st.text_input("Password", type="password")

if st.button("Save Account"):
    if project_name and name and email and password:
        insert_account(project_name, name, email, password)
        st.success(f"Account for {name} saved successfully!")
        st.rerun()
    else:
        st.error("Please fill in all fields.")

# -----------------------------
# View Accounts
# -----------------------------
st.subheader("Saved Accounts")

accounts = get_all_accounts()

if accounts:
    df = pd.DataFrame(accounts, columns=["ID", "Project Name", "Account Holder Name", "Email", "Password"])

    search_term = st.text_input("Search by Project, Name or Email")

    if search_term:
        df = df[
            df["Project Name"].str.contains(search_term, case=False, na=False) |
            df["Account Holder Name"].str.contains(search_term, case=False, na=False) |
            df["Email"].str.contains(search_term, case=False, na=False)
        ]

    st.dataframe(df)

    # -----------------------------
    # Edit Account
    # -----------------------------
    st.subheader("Edit Account")

    selected_id = st.selectbox("Select Account ID to Edit", df["ID"].tolist())
    selected_row = df[df["ID"] == selected_id].iloc[0]

    updated_project = st.text_input("Update Project Name", value=selected_row["Project Name"])
    updated_name = st.text_input("Update Account Holder Name", value=selected_row["Account Holder Name"])
    updated_email = st.text_input("Update Email", value=selected_row["Email"])
    updated_password = st.text_input("Update Password", value=selected_row["Password"], type="password")

    if st.button("Update Selected Account"):
        update_account(selected_id, updated_project, updated_name, updated_email, updated_password)
        st.success("Account updated successfully!")
        st.rerun()

    # -----------------------------
    # Delete Account
    # -----------------------------
    st.subheader("Delete Account")

    delete_id = st.selectbox("Select Account ID to Delete", df["ID"].tolist())

    if st.button("Delete Selected Account"):
        delete_account(delete_id)
        st.success("Account deleted successfully!")
        st.rerun()

else:
    st.info("No accounts saved yet.")