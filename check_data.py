import pandas as pd

df = pd.read_csv(
    "data/raw/promptsphere_ai_v2.csv"
)

print("\nDataset Shape")
print(df.shape)

print("\nSubscription Distribution")
print(
    df["subscription_type"]
    .value_counts(normalize=True) * 100
)

print("\nRevenue Validation")
print(
    df.groupby("subscription_type")
      ["monthly_revenue_inr"]
      .agg(["count","sum","mean"])
)

print("\nFeature Validation")
print(
    pd.crosstab(
        df["subscription_type"],
        df["ai_feature_used"]
    )
)

print("\nChurn Validation")
print(
    pd.crosstab(
        df["subscription_type"],
        df["churned"],
        normalize="index"
    ) * 100
)

# ==========================================
# USER LEVEL CHURN VALIDATION
# ==========================================

print("\nUser Level Churn Validation")

user_churn = (
    df.groupby("user_id")["churned"]
      .first()
      .value_counts(normalize=True) * 100
)

print(user_churn)

sessions_per_user = (
    df.groupby("user_id")
      .size()
)

print("\nSessions Per User")
print(
    sessions_per_user.describe()
)

print("\nRevenue Check")

print(
    "Session Revenue Sum:",
    df["monthly_revenue_inr"].sum()
)

print(
    "User Revenue Sum:",
    df.groupby("user_id")
      ["monthly_revenue_inr"]
      .max()
      .sum()
)

print("\nActive User Validation")

reference_date = pd.Timestamp("2025-12-31")

active_users = (
    (reference_date -
     pd.to_datetime(df["last_active_date"]))
    .dt.days <= 30
)

print(
    active_users.value_counts(
        normalize=True
    ) * 100
)


print("\nUser Distribution By Subscription")

print(
    df[
        ["user_id", "subscription_type"]
    ]
    .drop_duplicates()
    ["subscription_type"]
    .value_counts(normalize=True) * 100
)

print("\nUser Growth By Signup Year")

user_growth = (
    df[
        ["user_id", "signup_date"]
    ]
    .drop_duplicates()
)

user_growth["signup_year"] = pd.to_datetime(
    user_growth["signup_date"]
).dt.year

print(
    user_growth["signup_year"]
    .value_counts()
    .sort_index()
)

print("\nFunnel Stage Distribution")

print(
    df[
        ["user_id", "funnel_stage"]
    ]
    .drop_duplicates()
    ["funnel_stage"]
    .value_counts()
)

print("\nUnique Funnel Stages Per User")

print(
    df.groupby("user_id")["funnel_stage"]
      .nunique()
      .value_counts()
      .sort_index()
)

print("\nSample User Funnel Stages")

print(
    df.groupby("user_id")["funnel_stage"]
      .unique()
      .head(20)
)

print("\nAverage Sessions Per User By Subscription")

user_sessions = (

    df.groupby(
        ["user_id", "subscription_type"]
    )
    .size()
    .reset_index(name="session_count")

)

print(

    user_sessions
    .groupby("subscription_type")
    ["session_count"]
    .mean()

)

print("\nFeatures By Year")

df["session_year"] = pd.to_datetime(
    df["session_date"]
).dt.year

print(

    pd.crosstab(
        df["session_year"],
        df["ai_feature_used"]
    )

)

print("\nAverage Tokens By Subscription")

print(

    df.groupby("subscription_type")
    ["tokens_used"]
    .mean()

)
