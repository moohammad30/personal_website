import streamlit as st

st.set_page_config(
    page_title="mohammad askari",
    page_icon="c:\\Users\\trigger\\Desktop\\photo-masthead-375-BoK_p8LG.webp",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.sidebar.title("Sidebar Menu")

st.sidebar.markdown("---")

page =st.sidebar.radio(
    "Go to",
    ["Home Page", "About me", "Skills", "Work Experience", "Contact Me"],
    label_visibility="collapsed"
)

st.sidebar.markdown("---")

st.sidebar.caption("Built with Streamlit")

st.sidebar.caption("© 2026")

if page == "Home Page":
    st.title("👏به وبسایت من خوش امدی👈")
    st.markdown(
        """

        ### از دیدن شما خوشحالم😍      
        """
        )

    col1, col2 = st.columns([2 , 1])
    with col1:
        st.markdown(
            """
           ### من **محمدعسکری** هستم و در حال اموزش پایتون هستم
            
            """
        )
        st.markdown("---")

    with col2:
        st.info("" \
        "")
elif page == "About Me":
    st.write("About Me")

