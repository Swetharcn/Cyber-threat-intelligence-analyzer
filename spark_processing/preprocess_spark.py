import time
from pyspark.sql import SparkSession

# Create Spark Session
spark = SparkSession.builder \
    .appName("DarkWebThreatAnalyzer") \
    .getOrCreate()

# Load Dataset
df = spark.read.csv(
    "../datasets/final_dataset.csv",
    header=True,
    inferSchema=True
)

# Show original data
print("Original Dataset")
df.show(5)

# Print columns
print("Dataset Columns")
print(df.columns)

# Select useful columns
selected_df = df.select(
    "timestamp",
    "source",
    "threat_type",
    "description",
    "severity"
)

# Remove null values
cleaned_df = selected_df.dropna()

# Show cleaned dataset
print("Cleaned Dataset")
cleaned_df.show(5)

# Save cleaned dataset
cleaned_df.toPandas().to_csv(
    "../outputs/cleaned_threat_data.csv",
    index=False
)

print("Cleaned dataset saved successfully")

# Threat Analysis
print("Top Threats Detected")

cleaned_df.groupBy("threat_type") \
    .count() \
    .orderBy("count", ascending=False) \
    .show(10)

# Severity Analysis
print("Threat Severity Analysis")

cleaned_df.groupBy("severity") \
    .count() \
    .orderBy("count", ascending=False) \
    .show()

time.sleep(500)

spark.stop()

