import streamlit as st
from datetime import datetime

# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="My Professional Website",
    page_icon="🚀",
    layout="wide",
)

# -------------------------------
# Custom CSS
# -------------------------------
st.markdown("""
<style>
.main-title{
    font-size:50px;
    font-weight:bold;
    text-align:center;
    color:#4CAF50;
}
.subtitle{
    font-size:20px;
    text-align:center;
    color:gray;
}
.card{
    background:#1e1e1e;
    padding:20px;
    border-radius:15px;
    border:1px solid #333;
    margin-bottom:20px;
}
.footer{
    text-align:center;
    color:gray;
    padding-top:30px;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------
# Sidebar
# -------------------------------
st.sidebar.title("🚀 Navigation")

page = st.sidebar.radio(
    "Go To",
    [
        "Home",
        "About",
        "Gallery",
        "Contact"
    ]
)

# -------------------------------
# HOME
# -------------------------------
if page == "Home":

    st.markdown("<h1 class='main-title'>Welcome</h1>", unsafe_allow_html=True)

    st.markdown(
        "<p class='subtitle'>Professional Website built using Python + Streamlit</p>",
        unsafe_allow_html=True,
    )

    st.write("---")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown(
            """
            <div class="card">
            <h2>About this Website</h2>
            <p>
            This website is completely built using Python and Streamlit.
            It can later be deployed on Streamlit Cloud and shared using a URL.
            </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:

        st.markdown(
            """
            <div class="card">
            <h2>Features</h2>

            ✅ Beautiful Interface

            ✅ Fast Performance

            ✅ Responsive Layout

            ✅ Easy Deployment

            ✅ Built with Python
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.write("---")

    name = st.text_input("Enter your name")

    if st.button("Submit"):

        if name.strip() == "":
            st.warning("Please enter your name.")
        else:
            st.success(f"Welcome, {name}! 👋")

            st.balloons()

# -------------------------------
# ABOUT
# -------------------------------
elif page == "About":

    st.title("About")

    st.write("""
This website demonstrates how to build modern web applications
using Streamlit.

You can customize it with:

- AI Chatbots
- Dashboards
- Login Systems
- Databases
- File Uploads
- Machine Learning
- APIs
""")

# -------------------------------
# GALLERY
# -------------------------------
elif page == "Gallery":

    st.title("Gallery")

    st.info("Upload your images below.")

    uploaded = st.file_uploader(
        "Choose Images",
        type=["png", "jpg", "jpeg"],
        accept_multiple_files=True,
    )

    if uploaded:

        cols = st.columns(3)

        for index, image in enumerate(uploaded):

            cols[index % 3].image(
                image,
                use_container_width=True,
                caption=image.name,
            )

# -------------------------------
# CONTACT
# -------------------------------
elif page == "Contact":

    st.title("Contact")

    with st.form("contact"):

        name = st.text_input("Name")

        email = st.text_input("Email")

        message = st.text_area("Message")

        submit = st.form_submit_button("Send")

        if submit:

            st.success("Thank you! Your message has been received.")

# -------------------------------
# Footer
# -------------------------------
st.write("---")

st.markdown(
    f"<div class='footer'>© {datetime.now().year} | Built with ❤️ using Streamlit</div>",
    unsafe_allow_html=True,
)
