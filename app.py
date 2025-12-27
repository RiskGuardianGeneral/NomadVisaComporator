import streamlit as st
import pandas as pd
import os

# Page configuration
st.set_page_config(
    page_title="Digital Nomad Visa Comparator",
    page_icon="🌍",
    layout="wide"
)

# Load data
@st.cache_data
def load_data():
    """Load visa data from CSV file"""
    data_path = os.path.join('data', 'visas.csv')
    df = pd.read_csv(data_path)
    return df

# Function to highlight best options
def highlight_best_options(df):
    """Identifies best options by different criteria"""
    if len(df) == 0:
        return df

    best_indices = set()

    # Cheapest visa
    if 'visa_fee_usd' in df.columns:
        best_indices.add(df['visa_fee_usd'].idxmin())

    # Lowest income threshold
    if 'min_income_usd' in df.columns:
        best_indices.add(df['min_income_usd'].idxmin())

    # Longest duration
    if 'duration_months' in df.columns:
        best_indices.add(df['duration_months'].idxmax())

    return best_indices

# Main application
def main():
    # Header
    st.title("🌍 Digital Nomad Visa Comparator")
    st.markdown("*Based on Reddit community research. Find your perfect visa in 10 seconds.*")
    st.markdown("---")

    # Load data
    try:
        df = load_data()
    except FileNotFoundError:
        st.error("❌ Data file not found. Please ensure data/visas.csv exists.")
        return

    # Initialize session state for reset
    if 'reset_filters' not in st.session_state:
        st.session_state.reset_filters = False

    # Sidebar - Filters
    st.sidebar.header("🔍 Filters")

    # Reset filters button at the top
    if st.sidebar.button("🔄 Reset filters"):
        st.session_state.reset_filters = True
        st.rerun()

    # Set default values based on reset state
    if st.session_state.reset_filters:
        default_max_fee = int(df['visa_fee_usd'].max())
        default_min_income = int(df['min_income_usd'].max())
        default_regions = sorted(df['region'].unique().tolist())
        default_complexity = sorted(df['complexity'].unique().tolist())
        default_family = 0
        st.session_state.reset_filters = False
    else:
        default_max_fee = int(df['visa_fee_usd'].max())
        default_min_income = int(df['min_income_usd'].max())
        default_regions = sorted(df['region'].unique().tolist())
        default_complexity = sorted(df['complexity'].unique().tolist())
        default_family = 0

    # Filter by maximum visa fee
    max_fee = st.sidebar.slider(
        "💰 Maximum visa fee (USD)",
        min_value=0,
        max_value=int(df['visa_fee_usd'].max()),
        value=default_max_fee,
        step=50,
        key='max_fee_slider'
    )

    # Filter by maximum income requirement
    min_income = st.sidebar.slider(
        "📈 Maximum income requirement (USD/month)",
        min_value=0,
        max_value=int(df['min_income_usd'].max()),
        value=default_min_income,
        step=250,
        key='min_income_slider'
    )

    # Filter by region
    all_regions = sorted(df['region'].unique().tolist())
    selected_regions = st.sidebar.multiselect(
        "🌎 Select region(s)",
        options=all_regions,
        default=default_regions,
        key='regions_select'
    )

    # Filter by complexity
    st.sidebar.subheader("📊 Application Complexity")
    all_complexity = sorted(df['complexity'].unique().tolist())
    selected_complexity = st.sidebar.multiselect(
        "Select difficulty level",
        options=all_complexity,
        default=default_complexity,
        key='complexity_select'
    )

    # Filter by family-friendly
    st.sidebar.subheader("👨‍👩‍👧‍👦 Family Visas")
    family_filter = st.sidebar.radio(
        "Family support",
        options=["All", "Family-friendly only", "No family support"],
        index=default_family,
        key='family_radio'
    )

    # Apply filters
    filtered_df = df[
        (df['visa_fee_usd'] <= max_fee) &
        (df['min_income_usd'] <= min_income) &
        (df['region'].isin(selected_regions)) &
        (df['complexity'].isin(selected_complexity))
    ].copy()

    # Apply family-friendly filter
    if family_filter == "Family-friendly only":
        filtered_df = filtered_df[filtered_df['family_friendly'] == 'Yes']
    elif family_filter == "No family support":
        filtered_df = filtered_df[filtered_df['family_friendly'] == 'No']

    # Main area - Metrics
    if len(filtered_df) > 0:
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("📊 Visas found", len(filtered_df))

        with col2:
            st.metric("💰 Cheapest", f"${filtered_df['visa_fee_usd'].min()}")

        with col3:
            st.metric("📉 Min. income req.", f"${filtered_df['min_income_usd'].min()}")

        with col4:
            st.metric("⏱️ Max. duration", f"{filtered_df['duration_months'].max()} mo")

        st.markdown("---")

        # Identify best options
        best_indices = highlight_best_options(filtered_df)

        # Add column with marker for best options
        filtered_df['⭐'] = filtered_df.index.map(lambda x: '✨' if x in best_indices else '')

        # Rename columns for better display
        display_df = filtered_df.rename(columns={
            'country': 'Country',
            'min_income_usd': 'Income/mo ($)',
            'visa_fee_usd': 'Fee ($)',
            'duration_months': 'Duration (mo)',
            'complexity': 'Difficulty',
            'region': 'Region',
            'source_url': 'Source',
            'family_friendly': 'Family',
            'notes': 'Notes'
        })

        # Sort by default - by visa fee
        display_df = display_df.sort_values('Fee ($)')

        # Reorder columns for better display
        columns_order = ['⭐', 'Country', 'Income/mo ($)', 'Fee ($)', 'Duration (mo)', 'Difficulty', 'Family', 'Region', 'Notes', 'Source']
        display_df = display_df[columns_order]

        # Display table
        st.subheader(f"📋 Results ({len(display_df)} of {len(df)} visas)")

        # Use st.dataframe for interactive sorting
        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Source": st.column_config.LinkColumn(
                    "Source",
                    help="Official information source",
                    max_chars=50,
                    width="small"
                ),
                "Income/mo ($)": st.column_config.NumberColumn(
                    "Income/mo ($)",
                    help="Minimum required monthly income",
                    format="$%d",
                    width="small"
                ),
                "Fee ($)": st.column_config.NumberColumn(
                    "Fee ($)",
                    help="Visa application fee",
                    format="$%d",
                    width="small"
                ),
                "⭐": st.column_config.TextColumn(
                    "⭐",
                    help="Best options by various criteria",
                    width="small"
                ),
                "Family": st.column_config.TextColumn(
                    "Family",
                    help="Supports dependents and family members",
                    width="small"
                ),
                "Notes": st.column_config.TextColumn(
                    "Notes",
                    help="Important additional information",
                    width="large"
                )
            }
        )

        # Information about best options
        st.info("✨ - Marks visas that are best in one of the criteria: cheapest fee, lowest income requirement, or longest duration.")

    else:
        st.warning("⚠️ No visas found matching the selected criteria. Try adjusting the filters.")

    # Footer
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: #666;'>
            <p>💡 Data collected from official sources. Verify current requirements on official websites.</p>
            <p>Built with Streamlit | Data updated: 2024</p>
        </div>
        """,
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()
