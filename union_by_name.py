    
import pyspark

from typing import List
from pyspark.sql import DataFrame

from pyspark.sql.types import (
    StructType,
    StructField,
    StringType,
    IntegerType,
)

from functools import reduce

def deduplicate_schema(duplicated_list: list) -> list:
    """Get expected schema by deduplicating list of combined input schemas.

    Args:
    ----
    duplicated_list: list of combined StructFields from multiple input schemas

    Returns:
    -------
    Expected dataframe schema with no duplicated columns
    """
    # using a dict like an ordered set
    dedup_dict = {k: None for k in duplicated_list}
    return StructType([*dedup_dict])


schema1 = StructType(
    [
        StructField("col1", StringType(), True),
        StructField("col2", IntegerType(), True),
        StructField("col3", StringType(), True),
    ],
)

schema2 = StructType(
    [
        StructField("col2", IntegerType(), True),
        StructField("col3", StringType(), True),
        StructField("col4", StringType(), True),
    ],
)

schema3 = StructType(
    [
        StructField("col5", StringType(), True),
        StructField("col6", StringType(), True),
        StructField("col7", StringType(), True),
    ],
)


schema4 = StructType(
        [
            StructField("col1", StringType(), True),
            StructField("col2", StringType(), True),
            StructField("col3", StringType(), True),
        ],
    )


test = deduplicate_schema(schema1.fields + schema4.fields)

duplicated_list = schema1.fields + schema4.fields


for k in duplicated_list:
    print (k)


def union_by_name(
    dfs: List[DataFrame],
    allow_missing_cols: bool = False,
) -> DataFrame:
    """Union a list of dataframes by name, optionally keeping non-overlapping columns.

    Parameters
    ----------
    dfs: dataframes
        List of dataframes

    allow_missing_cols: bool
        If True, columns are added to all dataframes where they are missing. If False
        it reverts to the default behaviour of DataFrame.unionByName.

    Returns
    -------
    DataFrame
    """
    if len(dfs) < 2:
        msg = "Two or more dataframes must be passed"
        raise ValueError(msg)

    return reduce(lambda df1, df2: df1.unionByName(df2, allow_missing_cols), dfs)

input_df1 = [
    (schema1),
    ("cat", 12, "mammal"),
    ("salmon", 9, "fish"),
]
input_df4 = [
    (schema4),
    ("dog", "13", "mammal"),
    ("mouse", "2", "mammal"),
]


from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()

dfs = createDa

actual_df = union_by_name(dfs)
