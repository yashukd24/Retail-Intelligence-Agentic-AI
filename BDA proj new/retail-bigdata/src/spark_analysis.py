"""Apache Spark (PySpark DataFrame) implementation of the same aggregations."""
import pandas as pd
from pyspark.sql import SparkSession, functions as F
from config import CLEAN_FILE


def get_spark(master="local[*]", app="RetailBigData"):
    import os
    os.environ.setdefault("SPARK_LOCAL_IP", "127.0.0.1")
    return (SparkSession.builder.master(master).appName(app)
            .config("spark.driver.bindAddress", "127.0.0.1")
            .config("spark.driver.host", "127.0.0.1")
            .config("spark.sql.shuffle.partitions", "8")
            .config("spark.ui.showConsoleProgress", "false").getOrCreate())


def run(path=CLEAN_FILE, spark=None):
    spark = spark or get_spark()
    spark.sparkContext.setLogLevel("ERROR")
    # explicit schema: inferSchema would turn "2011-03" / "2011-03-05" into dates and is slower
    schema = ("InvoiceNo STRING, StockCode STRING, Description STRING, Quantity INT, "
              "InvoiceDate STRING, UnitPrice DOUBLE, CustomerID STRING, Country STRING, "
              "Revenue DOUBLE, Date STRING, Month STRING")
    df = (spark.read.csv(str(path), header=True, schema=schema)
          .select("StockCode", "Quantity", "Country", "Revenue", "Date", "Month"))

    def agg(col):
        pdf = (df.groupBy(col).agg(F.sum("Quantity").alias("Quantity"),
                                   F.round(F.sum("Revenue"), 2).alias("Revenue"))
               .toPandas().set_index(col))
        pdf.index = pdf.index.astype(str)
        return pdf

    return {"product": agg("StockCode"), "month": agg("Month"),
            "country": agg("Country"), "day": agg("Date")}


if __name__ == "__main__":
    print(run()["month"].sort_index())
