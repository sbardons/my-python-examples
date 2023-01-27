# -*- coding: utf-8 -*-
"""
Created on Thu May 26 13:45:43 2022

@author: bardos
"""

import pyspark.sql.types as T
import pyspark.sql.functions as F
import pandas as pd
from pyspark.sql.types import StructType,StructField, StringType, IntegerType

from importlib.machinery import SourceFileLoader

adr = SourceFileLoader("adr_functions",
                       "/home/cdsw/adruk_tools/adruk_tools/adr_functions.py"
                       ).load_module()


# Start session
spark = adr.session_small()


## Test dataframe
df = adr.make_test_df(spark)


class Describe:
    def __init__(self, df, out, descrybe_type):
        self.df = df
        self.out = out
        self.type = descrybe_type
            

    @classmethod
    def positive_describe(cls, df):
      out = df.select([F.count(F.when(df[c] > 0, True)).\
                                alias(c) for c in df.columns]).\
                                      toPandas().transpose().reset_index()
      return cls(df, out, 'positive')
    
    
    @classmethod
    def sum_describe(cls, df):
      out = df.groupBy().sum()
      out = out.toDF(*[x.replace("(", ")").split(")")[1] for x in out.columns])
      out = out.toPandas().transpose().reset_index()
      return cls(df, out, 'sum')
    
    

    def desc_spec(self, descrybe_type):
        self.out.columns = ['variable', descrybe_type]
        return self.out
 


obj1 = Describe.positive_describe(df)
obj1.desc_spec('positive')

obj2 = Describe.sum_describe(df)
obj2.desc_spec('sum')
