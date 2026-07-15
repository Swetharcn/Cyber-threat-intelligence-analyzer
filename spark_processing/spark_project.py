from pyspark.sql import SparkSession

from pyspark.ml.feature import (
    Tokenizer,
    StopWordsRemover,
    HashingTF,
    IDF,
    PCA
)

from pyspark.ml.clustering import KMeans

# ---------------------------------------------------------
# CREATE SPARK SESSION
# ---------------------------------------------------------

spark = SparkSession.builder \
    .appName("CyberThreatAnalyzer") \
    .getOrCreate()

# ---------------------------------------------------------
# LOAD DATASET
# ---------------------------------------------------------

df = spark.read.csv(
    "datasets/final_dataset.csv",
    header=True,
    inferSchema=True
)

print("Original Dataset")
df.show(5)

# ---------------------------------------------------------
# SELECT IMPORTANT COLUMNS
# ---------------------------------------------------------

selected_df = df.select(
    "timestamp",
    "source",
    "threat_type",
    "description",
    "severity"
)

# ---------------------------------------------------------
# REMOVE NULL VALUES
# ---------------------------------------------------------

cleaned_df = selected_df.dropna()

print("Cleaned Dataset")
cleaned_df.show(5)

# ---------------------------------------------------------
# TOKENIZATION
# ---------------------------------------------------------

tokenizer = Tokenizer(
    inputCol="description",
    outputCol="words"
)

words_df = tokenizer.transform(cleaned_df)

# ---------------------------------------------------------
# REMOVE STOP WORDS
# ---------------------------------------------------------

remover = StopWordsRemover(
    inputCol="words",
    outputCol="filtered_words"
)

filtered_df = remover.transform(words_df)

# ---------------------------------------------------------
# TF
# ---------------------------------------------------------

hashingTF = HashingTF(
    inputCol="filtered_words",
    outputCol="rawFeatures",
    numFeatures=100
)

featurized_df = hashingTF.transform(filtered_df)

# ---------------------------------------------------------
# IDF
# ---------------------------------------------------------

idf = IDF(
    inputCol="rawFeatures",
    outputCol="features"
)

idf_model = idf.fit(featurized_df)

tfidf_df = idf_model.transform(featurized_df)

print("TF-IDF Features Created")

# ---------------------------------------------------------
# KMEANS CLUSTERING
# ---------------------------------------------------------

kmeans = KMeans(
    featuresCol="features",
    predictionCol="cluster",
    k=5,
    seed=42
)

model = kmeans.fit(tfidf_df)

clustered_df = model.transform(tfidf_df)

print("Clusters Created")

clustered_df.select(
    "description",
    "cluster"
).show(10, truncate=False)

# ---------------------------------------------------------
# CLUSTER ANALYSIS
# ---------------------------------------------------------

print("Threat Cluster Distribution")

clustered_df.groupBy(
    "cluster"
).count().show()

# ---------------------------------------------------------
# PCA
# ---------------------------------------------------------

pca = PCA(
    k=2,
    inputCol="features",
    outputCol="pcaFeatures"
)

pca_model = pca.fit(clustered_df)

pca_result = pca_model.transform(clustered_df)

# ---------------------------------------------------------
# SAVE FINAL OUTPUT
# ---------------------------------------------------------

pca_result.select(
    "timestamp",
    "source",
    "threat_type",
    "description",
    "severity",
    "cluster"
).write.csv(
    "outputs/final_clustered_output",
    header=True,
    mode="overwrite"
)

print("Final clustered output saved")

# ---------------------------------------------------------
# SAVE MODEL
# ---------------------------------------------------------

model.write().overwrite().save(
    "models/kmeans_spark_model"
)

print("Spark Model Saved Successfully")

# ---------------------------------------------------------
# STOP SPARK
# ---------------------------------------------------------

spark.stop()
