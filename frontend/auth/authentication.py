import streamlit as st

DEMO_USERS = {
    "admin@shopwise.ai": {
        "password": "Admin@123",
        "name": "Admin",
        "role": "admin"
    }
}


def show_authentication():

    st.markdown("""
    <div class="login-card">
        <h1>Shopwise AI</h1>
        <p>Smarter Marketplace Operations. Better Decisions.</p>
    </div>
    """, unsafe_allow_html=True)

    login_tab, register_tab = st.tabs(
        ["Login", "Create Account"]
    )

    with login_tab:

        email = st.text_input("Email Address")
        password = st.text_input("Password", type="password")

        if st.button("Login", use_container_width=True):

            account = DEMO_USERS.get(email.lower().strip())

            if account and account["password"] == password:

                st.session_state.user = {
                    "email": email,
                    "name": account["name"],
                    "role": account["role"]
                }

                st.rerun()

            else:
                st.error("Invalid email or password.")

        st.info(
            "Demo Admin Login\n\n"
            "Email: admin@shopwise.ai\n\n"
            "Password: Admin@123"
        )

    with register_tab:

        name = st.text_input("Full Name")
        new_email = st.text_input("Email Address")
        new_password = st.text_input(
            "Create Password",
            type="password"
        )

        role = st.selectbox(
            "Account Type",
            ["customer", "seller"]
        )

        if st.button("Create Account", use_container_width=True):

            if (
                name.strip()
                and "@" in new_email
                and len(new_password) >= 6
            ):

                st.session_state.user = {
                    "email": new_email.strip().lower(),
                    "name": name.strip(),
                    "role": role
                }

                st.rerun()

            else:
                st.error("Please enter valid registration details.")


def logout():
    st.session_state.user = None