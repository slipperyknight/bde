from pyspark.sql import SparkSession
from pyspark.sql.functions import from_json, col
from pyspark.sql.types import *

spark = SparkSession.builder.appName("DisasterMonitor").getOrCreate()

schema = StructType([
    StructField("type", StringType(), True),
    StructField("temp", DoubleType(), True),
    StructField("humidity", DoubleType(), True),
    StructField("magnitude", DoubleType(), True),
    StructField("place", StringType(), True),
    StructField("river", StringType(), True),
    StructField("level", DoubleType(), True),
    StructField("danger_level", DoubleType(), True),
    StructField("timestamp", StringType(), True)
])

topics = ["weather", "airquality", "earthquake", "flood"]

for t in topics:
    df = (spark.readStream.format("kafka")
          .option("kafka.bootstrap.servers", "localhost:9092")
          .option("subscribe", t)
          .load())
    parsed = df.selectExpr("CAST(value AS STRING)").select(from_json(col("value"), schema).alias("data")).select("data.*")
    query = (parsed.writeStream
             .outputMode("append")
             .format("parquet")
             .option("path", f"Part3_Analytics_Alerts_UI/data/{t}")
             .option("checkpointLocation", f"Part3_Analytics_Alerts_UI/checkpoints/{t}")
             .start())

spark.streams.awaitAnyTermination()
