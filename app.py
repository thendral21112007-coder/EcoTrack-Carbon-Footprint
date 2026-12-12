import streamlit as st
import matplotlib.pyplot as plt

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="EcoTrack | Carbon Footprint System",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
) 

# ==========================================
# SESSION STATE
# ==========================================

if "users" not in st.session_state:
    st.session_state.users = {"ecotrack": "green123"}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

if "results" not in st.session_state:
    st.session_state.results = None


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #d4fc79,
        #96e6a1,
        #c2e9fb,
        #e0c3fc
    );
}

.main-title {
    font-size: 48px;
    font-weight: 900;
    text-align: center;
    color: #087f5b;
}

.subtitle {
    text-align: center;
    font-size: 19px;
    color: #34495e;
}

.login-card {
    background: rgba(255,255,255,0.93);
    padding: 25px;
    border-radius: 25px;
    box-shadow: 0 8px 25px #00000020;
    text-align: center;
}

.card {
    background: white;
    padding: 22px;
    border-radius: 20px;
    box-shadow: 0 5px 20px #00000015;
}

div.stButton > button {
    background: linear-gradient(90deg,#11998e,#38ef7d);
    color: white;
    border: none;
    border-radius: 12px;
    height: 48px;
    font-weight: bold;
}

div.stButton > button:hover {
    background: #087f5b;
    color: white;
}

div.stFormSubmitButton > button {
    background: linear-gradient(90deg,#11998e,#38ef7d);
    color: white;
    border-radius: 12px;
    height: 48px;
    font-weight: bold;
}

[data-testid="stMetric"] {
    background: white;
    padding: 20px;
    border-radius: 18px;
    box-shadow: 0 4px 15px #00000015;
}

h1, h2, h3 {
    color: #087f5b;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# LOGIN AND REGISTER PAGE
# ==========================================

if not st.session_state.logged_in:

    st.write("")
    st.write("")

    st.markdown(
        '<div class="main-title">🌍 EcoTrack</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Carbon Footprint Estimation System'
        '</div>',
        unsafe_allow_html=True
    )

    st.write("")
    st.write("")

    left, center, right = st.columns([1, 1.4, 1])

    with center:

        st.markdown("""
        <div class="login-card">
            <h1>🌿 Welcome to EcoTrack</h1>
            <h3>Protect Our Planet</h3>
            <p>Calculate your carbon footprint and
            build a sustainable future.</p>
            <h2>🌎 💚 🌱</h2>
        </div>
        """, unsafe_allow_html=True)

        st.write("")

        login_tab, register_tab = st.tabs(
            ["🔐 Login", "📝 Register"]
        )

        # LOGIN
        with login_tab:

            with st.form("login_form"):

                username = st.text_input(
                    "👤 Username",
                    placeholder="Enter your username"
                )

                password = st.text_input(
                    "🔒 Password",
                    type="password",
                    placeholder="Enter your password"
                )

                login = st.form_submit_button(
                    "🚀 LOGIN",
                    use_container_width=True
                )

                if login:

                    if (
                        username in st.session_state.users
                        and st.session_state.users[username] == password
                    ):

                        st.session_state.logged_in = True
                        st.session_state.username = username

                        st.success("Login Successful!")
                        st.rerun()

                    else:
                        st.error("Invalid Username or Password")

        # REGISTER
        with register_tab:

            with st.form("register_form"):

                new_username = st.text_input(
                    "👤 Create Username"
                )

                new_password = st.text_input(
                    "🔒 Create Password",
                    type="password"
                )

                confirm_password = st.text_input(
                    "🔐 Confirm Password",
                    type="password"
                )

                register = st.form_submit_button(
                    "🌱 CREATE ACCOUNT",
                    use_container_width=True
                )

                if register:

                    if not new_username or not new_password:
                        st.warning("Please fill all fields.")

                    elif new_username in st.session_state.users:
                        st.error("Username already exists.")

                    elif len(new_password) < 6:
                        st.warning(
                            "Password must contain at least 6 characters."
                        )

                    elif new_password != confirm_password:
                        st.error("Passwords do not match.")

                    else:

                        st.session_state.users[new_username] = new_password

                        st.success(
                            "Account created successfully! Please Login."
                        )

        st.caption(
            "🌳 Save Nature | 💧 Save Water | ♻️ Reduce Pollution"
        )

    st.stop()


# ==========================================
# MAIN WEBSITE
# ==========================================

st.sidebar.markdown("## 🌍 EcoTrack")

st.sidebar.success(
    f"Welcome, {st.session_state.username}!"
)

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "🌿 Navigation",
    [
        "🏠 Home",
        "📊 Carbon Calculator",
        "🌱 Eco Tips",
        "ℹ️ About Project"
    ]
)

st.sidebar.markdown("---")

if st.sidebar.button("🚪 Logout", use_container_width=True):

    st.session_state.logged_in = False
    st.session_state.username = ""
    st.session_state.results = None
    st.rerun()


# ==========================================
# HOME PAGE
# ==========================================

if page == "🏠 Home":

    st.markdown(
        '<div class="main-title">🌍 EcoTrack</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Your Personal Carbon Footprint Estimator'
        '</div>',
        unsafe_allow_html=True
    )

    st.write("")

    st.markdown("""
    <div class="card">
        <h2>🌿 Welcome to a Greener World!</h2>
        <p>
        EcoTrack helps you understand your environmental impact.
        Calculate your carbon emissions, discover eco-friendly
        solutions and take action for a sustainable future.
        </p>
        <h3>🌎 Every Small Action Matters!</h3>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    st.subheader("🌱 Our Sustainability Goals")

    c1, c2, c3 = st.columns(3)

    c1.markdown("""
    <div class="card">
        <h2>⚡</h2>
        <h3>Save Energy</h3>
        <p>Use electricity wisely.</p>
    </div>
    """, unsafe_allow_html=True)

    c2.markdown("""
    <div class="card">
        <h2>💧</h2>
        <h3>Save Water</h3>
        <p>Protect natural resources.</p>
    </div>
    """, unsafe_allow_html=True)

    c3.markdown("""
    <div class="card">
        <h2>🌳</h2>
        <h3>Plant Trees</h3>
        <p>Support a greener planet.</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.success(
        "💚 Start your journey towards environmental sustainability!"
    )


# ==========================================
# CARBON CALCULATOR
# ==========================================

elif page == "📊 Carbon Calculator":

    st.title("📝 Carbon Footprint Calculator")

    st.write(
        "Enter your monthly lifestyle details to estimate emissions."
    )

    with st.form("carbon_form"):

        col1, col2 = st.columns(2)

        with col1:

            electricity = st.number_input(
                "⚡ Monthly Electricity (kWh)",
                min_value=0.0,
                value=100.0
            )

            distance = st.number_input(
                "🚗 Daily Travel Distance (km)",
                min_value=0.0,
                value=10.0
            )

            vehicle = st.selectbox(
                "🚘 Transport Type",
                [
                    "Bike",
                    "Car",
                    "Bus",
                    "Electric Vehicle"
                ]
            )

        with col2:

            water = st.number_input(
                "💧 Daily Water Usage (litres)",
                min_value=0.0,
                value=100.0
            )

            food = st.selectbox(
                "🥗 Food Habit",
                [
                    "Vegetarian",
                    "Mixed Diet",
                    "Non-Vegetarian"
                ]
            )

            days = st.slider(
                "📅 Days per Month",
                min_value=1,
                max_value=31,
                value=30
            )

        calculate = st.form_submit_button(
            "🌎 Calculate My Carbon Footprint",
            use_container_width=True
        )

    # EMISSION CALCULATION

    if calculate:

        electricity_factor = 0.70
        water_factor = 0.0003

        transport_factors = {
            "Bike": 0.04,
            "Car": 0.15,
            "Bus": 0.08,
            "Electric Vehicle": 0.05
        }

        food_factors = {
            "Vegetarian": 1.5,
            "Mixed Diet": 2.5,
            "Non-Vegetarian": 3.5
        }

        electricity_emission = (
            electricity * electricity_factor
        )

        transport_emission = (
            distance * days * transport_factors[vehicle]
        )

        water_emission = (
            water * days * water_factor
        )

        food_emission = (
            food_factors[food] * days
        )

        total = (
            electricity_emission
            + transport_emission
            + water_emission
            + food_emission
        )

        st.session_state.results = {
            "Electricity": electricity_emission,
            "Transport": transport_emission,
            "Water": water_emission,
            "Food": food_emission,
            "Total": total,
            "Days": days,
            "Food Habit": food
        }

    # ======================================
    # RESULTS DASHBOARD
    # ======================================

    if st.session_state.results is not None:

        result = st.session_state.results

        st.divider()

        st.header("📊 Your Carbon Dashboard")

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "🌍 Monthly Footprint",
            f"{result['Total']:.2f} kg CO₂e"
        )

        c2.metric(
            "📅 Daily Average",
            f"{result['Total']/result['Days']:.2f} kg CO₂e"
        )

        c3.metric(
            "🌱 Categories",
            "4 Activities"
        )

        st.write("")

        labels = [
            "Electricity",
            "Transport",
            "Water",
            "Food"
        ]

        values = [
            result["Electricity"],
            result["Transport"],
            result["Water"],
            result["Food"]
        ]

        colors = [
            "#FF7675",
            "#74B9FF",
            "#55EFC4",
            "#FDCB6E"
        ]

        left, right = st.columns(2)

        # DOUGHNUT CHART

        with left:

            st.subheader("🍩 Emission Distribution")

            if result["Total"] > 0:

                fig, ax = plt.subplots(figsize=(6, 5))

                ax.pie(
                    values,
                    labels=labels,
                    colors=colors,
                    autopct="%1.1f%%",
                    startangle=90,
                    wedgeprops={
                        "width": 0.45,
                        "edgecolor": "white",
                        "linewidth": 3
                    }
                )

                ax.set_title(
                    "Carbon Emission Breakdown",
                    fontsize=14
                )

                st.pyplot(fig)
                plt.close(fig)

            else:
                st.info("No emissions to display.")

        # BAR CHART

        with right:

            st.subheader("📈 Category Comparison")

            fig, ax = plt.subplots(figsize=(6, 5))

            bars = ax.bar(
                labels,
                values,
                color=colors,
                edgecolor="#34495e",
                linewidth=1.5
            )

            ax.bar_label(
                bars,
                fmt="%.1f",
                padding=3
            )

            ax.set_ylabel("Emissions (kg CO₂e)")
            ax.set_title("Activity Wise Emissions")

            plt.xticks(rotation=15)
            plt.tight_layout()

            st.pyplot(fig)
            plt.close(fig)

        # ECO SUGGESTIONS

        st.divider()

        st.header("🌿 Personalized Eco Suggestions")

        suggestions = []

        if result["Electricity"] > 50:

            suggestions.append(
                "⚡ Switch off unused lights and appliances."
            )

        if result["Transport"] > 30:

            suggestions.append(
                "🚌 Use public transport or carpool."
            )

        if result["Water"] > 5:

            suggestions.append(
                "💧 Reduce water wastage."
            )

        if result["Food Habit"] != "Vegetarian":

            suggestions.append(
                "🥗 Include more plant-based meals."
            )

        suggestions.append(
            "🌳 Plant trees and support green activities."
        )

        for tip in suggestions:
            st.info(tip)

        st.success(
            "🌍 Every small sustainable action makes a difference!"
        )

        # DOWNLOAD REPORT

        report = f"""
ECOTRACK
CARBON FOOTPRINT ESTIMATION REPORT

Username: {st.session_state.username}

Electricity: {result['Electricity']:.2f} kg CO2e
Transport: {result['Transport']:.2f} kg CO2e
Water: {result['Water']:.2f} kg CO2e
Food: {result['Food']:.2f} kg CO2e

Total Emission: {result['Total']:.2f} kg CO2e

Daily Average: {result['Total']/result['Days']:.2f} kg CO2e

Thank you for choosing a greener future!
"""

        st.download_button(
            "📥 Download My Carbon Report",
            data=report,
            file_name="EcoTrack_Report.txt",
            mime="text/plain",
            use_container_width=True
        )


# ==========================================
# ECO TIPS PAGE
# ==========================================

elif page == "🌱 Eco Tips":

    st.title("🌿 Environmental Sustainability Tips")

    st.markdown("""
    <div class="card">
        <h3>⚡ Energy Conservation</h3>
        <p>Turn off unnecessary lights and use energy-efficient appliances.</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    st.markdown("""
    <div class="card">
        <h3>💧 Water Conservation</h3>
        <p>Save water, repair leaks and avoid unnecessary wastage.</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    st.markdown("""
    <div class="card">
        <h3>♻️ Waste Management</h3>
        <p>Reduce, Reuse and Recycle materials whenever possible.</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    st.markdown("""
    <div class="card">
        <h3>🚲 Green Transportation</h3>
        <p>Choose walking, cycling or public transportation for suitable journeys.</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    st.markdown("""
    <div class="card">
        <h3>🌳 Tree Plantation</h3>
        <p>Grow more trees and protect green spaces.</p>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# ABOUT PROJECT PAGE
# ==========================================

elif page == "ℹ️ About Project":

    st.title("🌍 About EcoTrack")

    st.markdown("""
    <div class="card">

    <h2>🌿 Carbon Footprint Estimation System</h2>

    <p>
    EcoTrack is an environmental sustainability project
    developed using Python and Streamlit.
    It estimates carbon emissions based on electricity,
    transportation, water usage and food habits.
    </p>

    <h3>🎯 Objectives</h3>

    <ul>
        <li>Estimate individual carbon emissions.</li>
        <li>Create environmental awareness.</li>
        <li>Encourage sustainable lifestyle choices.</li>
        <li>Provide personalized eco-friendly suggestions.</li>
        <li>Visualize carbon emissions using charts.</li>
    </ul>

    <h3>🛠️ Technologies Used</h3>

    <ul>
        <li>Python</li>
        <li>Streamlit</li>
        <li>Matplotlib</li>
    </ul>

    </div>
    """, unsafe_allow_html=True)


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown("""
<div style="
text-align:center;
color:#087f5b;
padding:15px;
">

<h3>🌍 EcoTrack - Carbon Footprint Estimation System</h3>

<p>Built with Python & Streamlit</p>

<p>🌱 Go Green | Live Clean | Save Earth 💚</p>

</div>
""", unsafe_allow_html=True)
