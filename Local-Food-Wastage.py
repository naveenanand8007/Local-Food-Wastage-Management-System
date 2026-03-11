import streamlit as st
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

st.set_page_config(page_title="Food Waste Management", layout="wide")

st.title("🍽 Local Food Wastage Management System")

st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Go to",
    [
        "Project Introduction",
        "View Tables",
        "CRUD Operations",
        "SQL Queries & Visualization",
        "Learner SQL Queries",
        "User Introduction",
    ],
)





if page == "Project Introduction":
    

    st.subheader("Project Introduction")
    st.write("""
    The **Local Food Wastage Management System** is designed to reduce food waste by 
    connecting food providers with people or organizations that need food.

    Many restaurants, hotels, and households produce surplus food that often goes to waste. 
    At the same time, NGOs and shelters struggle to provide enough food for those in need.

    This system creates a **digital platform** where:
    - Food providers can list their surplus food
    - Receivers can claim available food
    - The system tracks food listings and claims
    - Data analysis helps understand food distribution patterns
    """)

    st.subheader("Objective")
    st.markdown(
        """
        - Reduce food waste by redistributing surplus food  
        - Connect providers (restaurants, hotels, households) with receivers (NGOs, shelters)  
        - Track food listings and claims  
        - Analyze data using SQL queries and visualizations
        """
    )

    st.subheader("Datasets Used")
    st.markdown(
        """
        - Providers data  
        - Receivers data  
        - Food listings data  
        - Claims data
        """
    )

    st.subheader("Tech Stack")
    st.markdown(
        """
        - Python, Pandas  
        - Streamlit (UI)  
        - SQL (analysis + queries)  
        - Matplotlib/Seaborn (charts)
        """
    )

    st.info("Use the sidebar to explore tables, perform CRUD, and run SQL queries.")



# View Tables


# Load datasets
providers = pd.read_csv(r"C:\Users\Naveen Anand\Downloads\Project -1\providers_data.csv")
receivers = pd.read_csv(r"C:\Users\Naveen Anand\Downloads\Project -1\receivers_data.csv")
food_listings = pd.read_csv(r"C:\Users\Naveen Anand\Downloads\Project -1\food_listings_data.csv")
claims = pd.read_csv(r"C:\Users\Naveen Anand\Downloads\Project -1\claims_data.csv")





if page == "View Tables":

    st.header("📊 View Dataset Tables")

    tables = {
        "Providers": providers,
        "Receivers": receivers,
        "Food Listings": food_listings,
        "Claims": claims
    }

    table_option = st.selectbox("Select Table", list(tables.keys()))

    df = tables[table_option].copy()

    st.subheader(f"{table_option} Table")

    # Search filter (works for everything including Contact)
    search_value = st.text_input("🔍 Search any value (Name, Contact, City, Food, etc.)")

    if search_value:
        df = df[df.astype(str).apply(
            lambda row: row.str.contains(search_value, case=False).any(), axis=1
        )]

    st.markdown("### Column Filters")

    filter_columns = st.multiselect(
        "Select columns to filter",
        df.columns
    )

    for column in filter_columns:

        unique_values = df[column].dropna().unique()

        if len(unique_values) < 50:
            selected_values = st.multiselect(
                f"Filter {column}",
                unique_values
            )

            if selected_values:
                df = df[df[column].isin(selected_values)]

        else:
            text_filter = st.text_input(f"Search in {column}")

            if text_filter:
                df = df[df[column].astype(str).str.contains(text_filter, case=False)]

    st.write("Filtered Rows:", len(df))

    st.dataframe(df, use_container_width=True)



# Crud        



FILES = {
    "Providers": r"C:\Users\Naveen Anand\Downloads\Project -1\providers_data.csv",
    "Receivers": r"C:\Users\Naveen Anand\Downloads\Project -1\receivers_data.csv",
    "Food Listings": r"C:\Users\Naveen Anand\Downloads\Project -1\food_listings_data.csv",
    "Claims": r"C:\Users\Naveen Anand\Downloads\Project -1\claims_data.csv",
}

@st.cache_data
def load_df(path):
    return pd.read_csv(path)

def save_df(path, df):
    df.to_csv(path, index=False)
    st.cache_data.clear()



if page == "CRUD Operations":
    st.header("🛠 CRUD Operations (Local CSV)")

    table_name = st.selectbox("Select table", list(FILES.keys()))
    path = FILES[table_name]

    df = load_df(path)

    

    st.info("Edit cells directly. Use the table controls to add/remove rows. Then click **Save Changes**.")

    edited_df = st.data_editor(
        df,
        use_container_width=True,
        num_rows="dynamic",   # ✅ allows add/delete rows
        key=f"editor_{table_name}"
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button("💾 Save Changes"):
            save_df(path, edited_df)
            st.success("Saved to CSV ✅")
            st.rerun()

    with col2:
        if st.button("↩ Reset (Reload from disk)"):
            st.cache_data.clear()
            st.rerun()


# SQL Queries & Visualization



import sqlite3
import matplotlib.pyplot as plt


def plot_barh(df, label_col, value_col, title, top_n=10):
    if df.empty:
        st.warning("No data found.")
        return

    chart_df = df.head(top_n).copy()

    fig, ax = plt.subplots(figsize=(12, 6))
    ax.barh(chart_df[label_col].astype(str), chart_df[value_col])
    ax.set_title(title)
    ax.set_xlabel(value_col)
    ax.set_ylabel(label_col)
    ax.invert_yaxis()
    plt.tight_layout()
    st.pyplot(fig)


if page == "SQL Queries & Visualization":
    st.header("📈 SQL Queries & Visualization")

    conn = sqlite3.connect(":memory:")
    providers.to_sql("Providers", conn, index=False, if_exists="replace")
    receivers.to_sql("Receivers", conn, index=False, if_exists="replace")
    food_listings.to_sql("Food_Listings", conn, index=False, if_exists="replace")
    claims.to_sql("Claims", conn, index=False, if_exists="replace")

    question = st.selectbox(
        "Select a Question",
        [
            "1. How many food providers and receivers are there in each city?",
            "2. Which type of provider contributes the most food?",
            "3. What is the contact information of food providers in a specific city?",
            "4. Which receivers have claimed the most food?",
            "5. What is the total quantity of food available from all providers?",
            "6. Which city has the highest number of food listings?",
            "7. What are the most commonly available food types?",
            "8. How many food claims have been made for each food item?",
            "9. Which provider has had the highest number of successful food claims?",
            "10. What percentage of food claims are completed vs. pending vs. canceled?",
            "11. What is the average quantity of food claimed per receiver?",
            "12. Which meal type is claimed the most?",
            "13. What is the total quantity of food donated by each provider?",
        ],
    )

    # Q1
    if question == "1. How many food providers and receivers are there in each city?":
        q1_providers = """
        SELECT City, COUNT(*) AS provider_count
        FROM Providers
        GROUP BY City
        ORDER BY provider_count DESC;
        """

        q1_receivers = """
        SELECT City, COUNT(*) AS receiver_count
        FROM Receivers
        GROUP BY City
        ORDER BY receiver_count DESC;
        """

        df1 = pd.read_sql(q1_providers, conn)
        df2 = pd.read_sql(q1_receivers, conn)

        st.subheader("Providers per City")
        st.dataframe(df1, use_container_width=True)
        plot_barh(df1, "City", "provider_count", "Providers per City", top_n=len(df1))

        st.subheader("Receivers per City")
        st.dataframe(df2, use_container_width=True)
        plot_barh(df2, "City", "receiver_count", "Receivers per City", top_n=len(df2))

    # Q2
    elif question == "2. Which type of provider contributes the most food?":
        q2 = """
        SELECT
          p.Type AS provider_type,
          SUM(f.Quantity) AS total_quantity_donated
        FROM Food_Listings f
        JOIN Providers p ON f.Provider_ID = p.Provider_ID
        GROUP BY p.Type
        ORDER BY total_quantity_donated DESC;
        """

        df = pd.read_sql(q2, conn)
        st.dataframe(df, use_container_width=True)
        plot_barh(df, "provider_type", "total_quantity_donated", "Provider Type Contribution", top_n=len(df))

    # Q3
    elif question == "3. What is the contact information of food providers in a specific city?":
        city_name = st.selectbox("Select City", sorted(providers["City"].dropna().unique()))

        q3 = f"""
        SELECT Provider_ID, Name, Type, Address, City, Contact
        FROM Providers
        WHERE City = '{city_name}'
        ORDER BY Name;
        """

        df = pd.read_sql(q3, conn)
        st.dataframe(df, use_container_width=True)

    # Q4
    elif question == "4. Which receivers have claimed the most food?":
        q4 = """
        SELECT
          r.Receiver_ID,
          r.Name,
          r.Type,
          r.City,
          SUM(f.Quantity) AS total_quantity_claimed
        FROM Claims c
        JOIN Receivers r ON c.Receiver_ID = r.Receiver_ID
        JOIN Food_Listings f ON c.Food_ID = f.Food_ID
        WHERE c.Status = 'Completed'
        GROUP BY r.Receiver_ID, r.Name, r.Type, r.City
        ORDER BY total_quantity_claimed DESC;
        """

        df = pd.read_sql(q4, conn)
        st.dataframe(df, use_container_width=True)
        plot_barh(df, "Name", "total_quantity_claimed", "Receivers by Total Quantity Claimed", top_n=10)

    # Q5
    elif question == "5. What is the total quantity of food available from all providers?":
        q5 = """
        SELECT SUM(Quantity) AS total_quantity_available
        FROM Food_Listings;
        """

        df = pd.read_sql(q5, conn)
        st.dataframe(df, use_container_width=True)
        st.metric("Total Quantity Available", int(df.loc[0, "total_quantity_available"]))

    # Q6
    elif question == "6. Which city has the highest number of food listings?":
        q6 = """
        SELECT Location AS city, COUNT(*) AS number_of_listings
        FROM Food_Listings
        GROUP BY Location
        ORDER BY number_of_listings DESC
        LIMIT 1;
        """

        df = pd.read_sql(q6, conn)
        st.dataframe(df, use_container_width=True)
        st.metric("City", df.loc[0, "city"])
        st.metric("Number of Listings", int(df.loc[0, "number_of_listings"]))

    # Q7
    elif question == "7. What are the most commonly available food types?":
        q7 = """
        SELECT Food_Type, COUNT(*) AS food_type_count
        FROM Food_Listings
        GROUP BY Food_Type
        ORDER BY food_type_count DESC;
        """

        df = pd.read_sql(q7, conn)
        st.dataframe(df, use_container_width=True)
        plot_barh(df, "Food_Type", "food_type_count", "Most Common Food Types", top_n=len(df))

    # Q8
    elif question == "8. How many food claims have been made for each food item?":
        q8 = """
        SELECT 
            f.Food_ID,
            f.Food_Name,
            COUNT(c.Claim_ID) AS total_claims
        FROM Food_Listings f
        LEFT JOIN Claims c ON f.Food_ID = c.Food_ID
        GROUP BY f.Food_ID, f.Food_Name
        ORDER BY total_claims DESC;
        """

        df = pd.read_sql(q8, conn)
        st.dataframe(df, use_container_width=True)
        plot_barh(df, "Food_Name", "total_claims", "Claims for Each Food Item", top_n=10)

    # Q9
    elif question == "9. Which provider has had the highest number of successful food claims?":
        q9 = """
        SELECT 
            p.Provider_ID,
            p.Name,
            COUNT(c.Claim_ID) AS successful_claims
        FROM Claims c
        JOIN Food_Listings f ON c.Food_ID = f.Food_ID
        JOIN Providers p ON f.Provider_ID = p.Provider_ID
        WHERE c.Status = 'Completed'
        GROUP BY p.Provider_ID, p.Name
        ORDER BY successful_claims DESC;
        """

        df = pd.read_sql(q9, conn)
        st.dataframe(df, use_container_width=True)
        plot_barh(df, "Name", "successful_claims", "Provider with Most Successful Claims", top_n=10)

    # Q10
    elif question == "10. What percentage of food claims are completed vs. pending vs. canceled?":
        q10 = """
        SELECT 
            Status,
            COUNT(*) AS total_count,
            ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM Claims), 2) AS percentage
        FROM Claims
        GROUP BY Status;
        """

        df = pd.read_sql(q10, conn)
        st.dataframe(df, use_container_width=True)

        fig, ax = plt.subplots(figsize=(7, 7))
        ax.pie(df["percentage"], labels=df["Status"], autopct="%1.1f%%")
        ax.set_title("Claim Status Percentage")
        plt.tight_layout()
        st.pyplot(fig)

    # Q11
    elif question == "11. What is the average quantity of food claimed per receiver?":
        q11 = """
        SELECT 
            r.Receiver_ID,
            r.Name,
            ROUND(AVG(f.Quantity), 2) AS avg_quantity_claimed
        FROM Claims c
        JOIN Receivers r ON c.Receiver_ID = r.Receiver_ID
        JOIN Food_Listings f ON c.Food_ID = f.Food_ID
        WHERE c.Status = 'Completed'
        GROUP BY r.Receiver_ID, r.Name
        ORDER BY avg_quantity_claimed DESC;
        """

        df = pd.read_sql(q11, conn)
        st.dataframe(df, use_container_width=True)
        plot_barh(df, "Name", "avg_quantity_claimed", "Average Quantity Claimed per Receiver", top_n=10)

    # Q12
    elif question == "12. Which meal type is claimed the most?":
        q12 = """
        SELECT 
            f.Meal_Type,
            COUNT(c.Claim_ID) AS total_claims
        FROM Claims c
        JOIN Food_Listings f ON c.Food_ID = f.Food_ID
        WHERE c.Status = 'Completed'
        GROUP BY f.Meal_Type
        ORDER BY total_claims DESC;
        """

        df = pd.read_sql(q12, conn)
        st.dataframe(df, use_container_width=True)
        plot_barh(df, "Meal_Type", "total_claims", "Most Claimed Meal Type", top_n=len(df))

    # Q13
    elif question == "13. What is the total quantity of food donated by each provider?":
        q13 = """
        SELECT 
            p.Provider_ID,
            p.Name,
            SUM(f.Quantity) AS total_quantity_donated
        FROM Food_Listings f
        JOIN Providers p ON f.Provider_ID = p.Provider_ID
        GROUP BY p.Provider_ID, p.Name
        ORDER BY total_quantity_donated DESC;
        """

        df = pd.read_sql(q13, conn)
        st.dataframe(df, use_container_width=True)
        plot_barh(df, "Name", "total_quantity_donated", "Total Quantity Donated by Each Provider", top_n=10)

    conn.close()




# Learner SQL Queries

elif page == "Learner SQL Queries":

    st.header("📘 Learner SQL Queries")

    conn = sqlite3.connect(":memory:")
    providers.to_sql("Providers", conn, index=False, if_exists="replace")
    receivers.to_sql("Receivers", conn, index=False, if_exists="replace")
    food_listings.to_sql("Food_Listings", conn, index=False, if_exists="replace")
    claims.to_sql("Claims", conn, index=False, if_exists="replace")

    question = st.selectbox(
        "Select a Question",
        [
            "14. Which food items are expiring soon and still unclaimed?",
            "15. Which providers have listed the highest number of food items?",
            "16. Which receivers have the highest number of completed claims?",
            "17. What is the city-wise total quantity of food donated?",
            "18. Which food type has the highest number of completed claims?",
            "19. Which meal type has the most unclaimed food quantity?",
            "20. Which providers have the most pending claims?"
        ]
    )

    if question == "14. Which food items are expiring soon and still unclaimed?":
        query = """
        SELECT 
            f.Food_ID,
            f.Food_Name,
            f.Quantity,
            f.Expiry_Date,
            p.Name AS Provider_Name,
            f.Location
        FROM Food_Listings f
        JOIN Providers p ON f.Provider_ID = p.Provider_ID
        LEFT JOIN Claims c ON f.Food_ID = c.Food_ID
        WHERE c.Claim_ID IS NULL
        ORDER BY f.Expiry_Date;
        """

        df = pd.read_sql(query, conn)
        st.write("Rows found:", len(df))
        st.dataframe(df, use_container_width=True)

    elif question == "15. Which providers have listed the highest number of food items?":
        query = """
        SELECT 
            p.Provider_ID,
            p.Name,
            p.Type,
            COUNT(f.Food_ID) AS total_food_items
        FROM Providers p
        JOIN Food_Listings f ON p.Provider_ID = f.Provider_ID
        GROUP BY p.Provider_ID, p.Name, p.Type
        ORDER BY total_food_items DESC;
        """

        df = pd.read_sql(query, conn)
        st.dataframe(df, use_container_width=True)

    elif question == "16. Which receivers have the highest number of completed claims?":
        query = """
        SELECT 
            r.Receiver_ID,
            r.Name,
            COUNT(c.Claim_ID) AS completed_claims
        FROM Receivers r
        JOIN Claims c ON r.Receiver_ID = c.Receiver_ID
        WHERE c.Status = 'Completed'
        GROUP BY r.Receiver_ID, r.Name
        ORDER BY completed_claims DESC;
        """

        df = pd.read_sql(query, conn)
        st.dataframe(df, use_container_width=True)

    elif question == "17. What is the city-wise total quantity of food donated?":
        query = """
        SELECT 
            Location AS City,
            SUM(Quantity) AS total_quantity
        FROM Food_Listings
        GROUP BY Location
        ORDER BY total_quantity DESC;
        """

        df = pd.read_sql(query, conn)
        st.dataframe(df, use_container_width=True)

    elif question == "18. Which food type has the highest number of completed claims?":
        query = """
        SELECT 
            f.Food_Type,
            COUNT(c.Claim_ID) AS completed_claims
        FROM Claims c
        JOIN Food_Listings f ON c.Food_ID = f.Food_ID
        WHERE c.Status = 'Completed'
        GROUP BY f.Food_Type
        ORDER BY completed_claims DESC;
        """

        df = pd.read_sql(query, conn)
        st.dataframe(df, use_container_width=True)

    elif question == "19. Which meal type has the most unclaimed food quantity?":
        query = """
        SELECT 
            f.Meal_Type,
            SUM(f.Quantity) AS unclaimed_food
        FROM Food_Listings f
        LEFT JOIN Claims c ON f.Food_ID = c.Food_ID
        WHERE c.Claim_ID IS NULL
        GROUP BY f.Meal_Type
        ORDER BY unclaimed_food DESC;
        """

        df = pd.read_sql(query, conn)
        st.dataframe(df, use_container_width=True)

    elif question == "20. Which providers have the most pending claims?":
        query = """
        SELECT 
            p.Provider_ID,
            p.Name,
            COUNT(c.Claim_ID) AS pending_claims
        FROM Providers p
        JOIN Food_Listings f ON p.Provider_ID = f.Provider_ID
        JOIN Claims c ON f.Food_ID = c.Food_ID
        WHERE c.Status = 'Pending'
        GROUP BY p.Provider_ID, p.Name
        ORDER BY pending_claims DESC;
        """

        df = pd.read_sql(query, conn)
        st.dataframe(df, use_container_width=True)

    conn.close()




#  User Introduction


elif page == "User Introduction":

    st.header("👥 Users of the System")

    st.write("""
    The Local Food Wastage Management System is built for different types of users who work together
    to reduce food waste and improve food distribution.
    """)

    st.subheader("🍴 Food Providers")
    st.write("""
    Food providers are the people or organizations that donate surplus food.
    These may include restaurants, supermarkets, grocery stores, hotels, and catering services.

    Their role is to:
    - add available food items
    - mention quantity and meal type
    - provide location and contact details
    - support timely food distribution
    """)

    st.subheader("🤝 Food Receivers")
    st.write("""
    Food receivers are the people or organizations that request and collect available food.
    These may include NGOs, shelters, community centers, and individuals in need.

    Their role is to:
    - view available food listings
    - claim suitable food items
    - coordinate with providers
    - reduce food insecurity in their communities
    """)

    st.subheader("🛠 Administrator")
    st.write("""
    The administrator manages the platform and monitors the entire workflow.

    The administrator helps to:
    - maintain provider and receiver records
    - track food claims
    - monitor claim status
    - analyze wastage and distribution trends
    """)

    st.subheader("🌱 Why This System Matters")
    st.write("""
    By connecting providers and receivers through one platform, the system reduces unnecessary food waste,
    improves food access, and creates a more sustainable distribution process.
    """)