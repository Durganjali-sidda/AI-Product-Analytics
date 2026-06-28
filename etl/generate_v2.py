import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta
import uuid
import os
from datetime import date

from pipeline_logger import setup_logger


# =========================================================
# LOGGER CONFIGURATION
# =========================================================

logger = setup_logger(
    "data_generation_logger",
    "logs/data_generation_log.txt"
)

logger.info("\n" + "=" * 70)
logger.info("PROMPTSPHERE AI DATA GENERATION V2 STARTED")
logger.info("=" * 70)


# =========================================================
# CREATE REQUIRED FOLDERS
# =========================================================

os.makedirs("data/raw", exist_ok=True)
os.makedirs("logs", exist_ok=True)

logger.info("Required folders verified.")


# =========================================================
# INITIALIZE FAKER
# =========================================================

fake = Faker()

logger.info("Faker initialized.")


# =========================================================
# CONFIGURATION
# =========================================================

NUM_USERS = 20000

MIN_SESSIONS_PER_USER = 3

MAX_SESSIONS_PER_USER = 10


logger.info(
    f"Generating data for {NUM_USERS} users."
)

# =========================================================
# LOOKUP TABLES
# =========================================================

countries = [
    "India",
    "USA",
    "UK",
    "Canada",
    "Germany",
    "Australia",
    "Singapore"
]

device_types = [
    "Mobile",
    "Desktop",
    "Tablet"
]

traffic_sources = [
    "Organic",
    "LinkedIn",
    "YouTube",
    "Ads",
    "Referral",
    "Twitter"
]
country_weights = [
    25,  # India
    35,  # USA
    12,  # UK
    8,   # Canada
    10,  # Germany
    6,   # Australia
    4    # Singapore
]

device_weights = [
    35,  # Mobile
    55,  # Desktop
    10   # Tablet
]

traffic_source_weights = [
    30,  # Organic
    15,  # LinkedIn
    15,  # YouTube
    12,  # Ads
    20,  # Referral
    8    # Twitter
]

# =========================================================
# SUBSCRIPTION PLANS
# =========================================================

plan_prices = {
    "Free": 0,
    "Basic": 999,
    "Pro": 2999,
    "Enterprise": 9999
}


# =========================================================
# FEATURE ACCESS
# =========================================================



feature_access_by_year = {

    2023: [

        "AI Chat",

        "Prompt Builder",

        "Document Summary"

    ],

    2024: [

        "AI Chat",

        "Prompt Builder",

        "Document Summary",

        "Image Generation",

        "AI Analytics"

    ],

    2025: [

        "AI Chat",

        "Prompt Builder",

        "Document Summary",

        "Image Generation",

        "AI Analytics",

        "Voice Assistant",

        "Code Copilot",

        "AI Agents"

    ]
}

# =====================================================
# FEATURE LAUNCH TIMELINE
# =====================================================

FEATURE_LAUNCH_DATES = {

    "AI Chat": date(2023, 1, 1),

    "Prompt Builder": date(2023, 1, 1),

    "Document Summary": date(2023, 3, 1),

    "Image Generation": date(2024, 2, 1),

    "AI Analytics": date(2024, 6, 1),

    "Voice Assistant": date(2025, 1, 1),

    "Code Copilot": date(2025, 4, 1),

    "AI Agents": date(2025, 8, 1)

}

logger.info(
    "Lookup tables loaded successfully."
)

# =========================================================
# DATA CONTAINER
# =========================================================

data = []

logger.info(
    "Starting session-level data generation."
)

START_DATE = date(2023, 1, 1)
END_DATE = date(2025, 12, 31)
# =========================================================
# USER + SESSION GENERATION
# =========================================================

for user_num in range(1, NUM_USERS + 1):

    user_id = f"USR_{user_num:06d}"

    # =====================================================
    # GROWTH BASED USER ACQUISITION
    # =====================================================

    growth_random = random.random()

    if growth_random < 0.20:

        signup_date = fake.date_between(
            start_date=date(2023, 1, 1),
            end_date=date(2023, 12, 31)
        )

    elif growth_random < 0.50:

        signup_date = fake.date_between(
            start_date=date(2024, 1, 1),
            end_date=date(2024, 12, 31)
        )

    else:

        signup_date = fake.date_between(
            start_date=date(2025, 1, 1),
            end_date=date(2025, 12, 31)
        )

    signup_year = signup_date.year

    country = random.choices(
        countries,
        weights=country_weights,
        k=1
    )[0]

    device_type = random.choices(
        device_types,
        weights=device_weights,
        k=1
    )[0]

    traffic_source = random.choices(
        traffic_sources,
        weights=traffic_source_weights,
        k=1
    )[0]

    # =====================================================
    # SUBSCRIPTION DISTRIBUTION
    # =====================================================

    plan_probability = random.random()

    if plan_probability < 0.65:

        subscription_type = "Free"

    elif plan_probability < 0.85:

        subscription_type = "Basic"

    elif plan_probability < 0.95:

        subscription_type = "Pro"

    else:

        subscription_type = "Enterprise"

    # =====================================================
    # PREVIOUS SUBSCRIPTION
    # =====================================================

    if subscription_type == "Free":

        previous_subscription_type = "Free"

        upgrade_flag = "No"

    elif subscription_type == "Basic":

        previous_subscription_type = random.choice(
            ["Free", "Basic"]
        )

        upgrade_flag = (
            "Yes"
            if previous_subscription_type == "Free"
            else "No"
        )

    elif subscription_type == "Pro":

        previous_subscription_type = random.choice(
            ["Basic", "Pro"]
        )

        upgrade_flag = (
            "Yes"
            if previous_subscription_type == "Basic"
            else "No"
        )

    else:

        previous_subscription_type = random.choice(
            ["Pro", "Enterprise"]
        )

        upgrade_flag = (
            "Yes"
            if previous_subscription_type == "Pro"
            else "No"
        )

    # =====================================================
    # REVENUE
    # =====================================================

    plan_price_inr = plan_prices[
        subscription_type
    ]

    monthly_revenue_inr = (
        plan_price_inr
    )

    annual_revenue_inr = (
        monthly_revenue_inr * 12
    )
   

    

    # =====================================================
    # USER SEGMENTATION
    # =====================================================

    user_segment = random.choices(
        ["Power User", "Regular User", "Casual User"],
        weights=[15, 55, 30],
        k=1
    )[0]

    # =====================================================
    # SESSION COUNT
    # =====================================================

    if user_segment == "Power User":

        if subscription_type == "Free":
            num_sessions = random.randint(50,100)

        elif subscription_type == "Basic":
            num_sessions = random.randint(80, 150)

        elif subscription_type == "Pro":
            num_sessions = random.randint(120, 200)

        else:
            num_sessions = random.randint(180, 300)

    elif user_segment == "Regular User":

        if subscription_type == "Free":
            num_sessions = random.randint(20,40)

        elif subscription_type == "Basic":
            num_sessions = random.randint(30,60)

        elif subscription_type == "Pro":
            num_sessions = random.randint(50,90)

        else:
            num_sessions = random.randint(70,120)

    else:  # Casual User

        if subscription_type == "Free":
            num_sessions = random.randint(1, 5)

        elif subscription_type == "Basic":
            num_sessions = random.randint(3, 10)

        elif subscription_type == "Pro":
            num_sessions = random.randint(5, 15)

        else:
            num_sessions = random.randint(8, 20)
    

    # =====================================================
    # CHURN LOGIC
    # =====================================================

    churn_probability = {

        "Free": 0.25,
        "Basic": 0.15,
        "Pro": 0.08,
        "Enterprise": 0.05

    }

    churned = (
        "Yes"
        if random.random()
            < churn_probability[
            subscription_type
            ]
        else "No"
        )
    

    # ====================================
    # LAST ACTIVE DATE
    # ====================================

    if churned == "Yes":

        last_active_date = (
            END_DATE
            - timedelta(
                days=random.randint(30, 90)
        )
    )
        

    else:

        last_active_date = (
            END_DATE
            - timedelta(
            days=random.randint(1, 29)
        )
    )

    # ====================================
    # USER LEVEL PAYMENT STATUS
    # ====================================

    payment_status = (
        "Paid"
        if subscription_type != "Free"
        else "Unpaid"
    )

    # =====================================================
    # PRODUCT FUNNEL STAGE
    # =====================================================

    if subscription_type == "Free":

        funnel_stage = random.choices(
            ["Signup", "Active User"],
            weights=[35, 65]
        )[0]

    elif subscription_type == "Basic":

        funnel_stage = random.choices(
            ["Active User", "Paid User"],
            weights=[25, 75]
        )[0]

    elif subscription_type == "Pro":

        funnel_stage = random.choices(
            ["Paid User", "Retained User"],
            weights=[70, 30]
        )[0]

    else:  # Enterprise

        funnel_stage = random.choices(
            ["Paid User", "Retained User"],
            weights=[20, 80]
        )[0]

# =====================================================
# CREATE SESSIONS
# =====================================================

    for _ in range(num_sessions):

        session_id = (
            str(uuid.uuid4())[:12]
        )

        session_date = fake.date_between(
            start_date=max(signup_date,END_DATE-timedelta(days=365)),
            end_date=END_DATE
        )
    
        # =====================================================
        # FEATURE ACCESS
        # =====================================================

        available_features = [
            
            feature

            for feature, launch_date in FEATURE_LAUNCH_DATES.items()

            if session_date >= launch_date

        ]

        ai_feature_used = random.choice(
            available_features
        )

        feature_access_tier = (
            subscription_type
        )

        feature_usage_count = random.randint(
            1,
            20
        )

        # =====================================================
        # ENGAGEMENT METRICS
        # =====================================================

        if subscription_type == "Free":

            session_duration_mins = round(
                random.uniform(5, 20),
                2
            )

            pages_visited = random.randint(
                3,
                5
            )

            tokens_used = random.randint(
                50,
                1000
            )

            satisfaction_score = random.randint(
                1,
                4
            )

        elif subscription_type == "Basic":

            session_duration_mins = round(
                random.uniform(10, 45),
                2
            )

            pages_visited = random.randint(
                3,
                12
            )

            tokens_used = random.randint(
                500,
                5000
            )

            satisfaction_score = random.randint(
                3,
                5
            )

        elif subscription_type == "Pro":

            session_duration_mins = round(
                random.uniform(20, 90),
                2
            )

            pages_visited = random.randint(
                8,
                25
            )

            tokens_used = random.randint(
                2000,
                15000
            )

            satisfaction_score = random.randint(
                4,
                5
            )

        else:

            session_duration_mins = round(
                random.uniform(45, 120),
                2
            )

            pages_visited = random.randint(
                15,
                50
            )

            tokens_used = random.randint(
                10000,
                100000
            )

            satisfaction_score = random.randint(
                4,
                5
            )

       
        
                    
        # =====================================================
        # EVENT TIMESTAMP
        # =====================================================

        event_timestamp = fake.date_time_between(
            start_date=datetime(2025, 1, 1),
            end_date=datetime(2025, 12, 31, 23, 59, 59)

        )



        # =====================================================
        # RECORD CREATION
        # =====================================================

        record = {

            "user_id": user_id,

            "session_id": session_id,

            "signup_date": signup_date,

            "session_date": session_date,

            "last_active_date": last_active_date,

            "event_timestamp": event_timestamp,

            "country": country,

            "device_type": device_type,

            "traffic_source": traffic_source,
            
            "user_segment": user_segment,

            "subscription_type":
                subscription_type,

            "previous_subscription_type":
                previous_subscription_type,

            "upgrade_flag":
                upgrade_flag,

            "plan_price_inr":
                plan_price_inr,

            "monthly_revenue_inr":
                monthly_revenue_inr,

            "annual_revenue_inr":
                annual_revenue_inr,

            "payment_status":
                payment_status,

            "ai_feature_used":
                ai_feature_used,

            "feature_access_tier":
                feature_access_tier,

            "feature_usage_count":
                feature_usage_count,

            "session_duration_mins":
                session_duration_mins,

            "pages_visited":
                pages_visited,

            "tokens_used":
                tokens_used,

            "satisfaction_score":
                satisfaction_score,

            "funnel_stage":
                funnel_stage,

            "churned":
                churned

        }

        data.append(record)

# =========================================================
# CREATE DATAFRAME
# =========================================================

logger.info(
    "Creating DataFrame..."
)

df = pd.DataFrame(data)

logger.info(
    f"DataFrame created successfully."
)

logger.info(
    f"Shape: {df.shape}"
)


# =========================================================
# DATA QUALITY CHECKS
# =========================================================

logger.info(
    "Running data quality checks..."
)

print("\n" + "=" * 70)
print("DATA QUALITY CHECKS")
print("=" * 70)

print("\nDataset Shape:")
print(df.shape)

print("\nColumns:")
print(list(df.columns))

print("\nSubscription Distribution:")
print(
    df["subscription_type"]
    .value_counts()
)

print("\nFeature Distribution:")
print(
    df["ai_feature_used"]
    .value_counts()
)

print("\nTraffic Source Distribution:")
print(
    df["traffic_source"]
    .value_counts()
)

print("\nChurn Distribution:")
print(
    df["churned"]
    .value_counts()
)

print("\nRevenue By Subscription:")
print(
    df.groupby(
        "subscription_type"
    )["monthly_revenue_inr"]
    .sum()
)

print("\nUpgrade Distribution:")
print(
    df["upgrade_flag"]
    .value_counts()
)


# =========================================================
# NULL CHECKS
# =========================================================

print("\nNull Values Check:")

print(
    df.isnull()
    .sum()
    .sort_values(
        ascending=False
    )
)

logger.info(
    "Data quality checks completed."
)


# =========================================================
# SAVE CSV
# =========================================================

output_path = (
    "data/raw/promptsphere_ai_v2.csv"
)

df.to_csv(
    output_path,
    index=False
)

logger.info(
    f"Dataset saved: {output_path}"
)


# =========================================================
# FINAL SUMMARY
# =========================================================

print("\n" + "=" * 70)
print("PROMPTSPHERE AI V2 GENERATED SUCCESSFULLY")
print("=" * 70)

print(
    f"\nTotal Records: {len(df):,}"
)

print(
    f"Total Users: "
    f"{df['user_id'].nunique():,}"
)

print(
    f"Total Sessions: "
    f"{df['session_id'].nunique():,}"
)

print(
    f"CSV Saved At:\n{output_path}"
)

print("\nSample Data:\n")

print(
    df.head()
)

logger.info(
    "Generation completed successfully."
)