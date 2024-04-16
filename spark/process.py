from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StringType, DoubleType
from pyspark.sql.functions import col

def main():
    spark = SparkSession.builder.appName("microbatch").getOrCreate()

    schema = (
        StructType()
        .add("ts", StringType())
        .add("user", StringType())
        .add("amount", DoubleType())
        .add("event", StringType())
    )

    df = spark.read.json("batches/*.json", schema=schema)
    df.createOrReplaceTempView("events")
    summary = spark.sql(
        "SELECT event, count(*) as cnt, avg(amount) as avg_amount "
        "FROM events GROUP BY event"
    )
    summary.show()
    summary.coalesce(1).write.mode("overwrite").csv("out/summary", header=True)
    spark.stop()

if __name__ == "__main__":
    main()
