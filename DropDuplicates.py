# -*- coding: utf-8 -*-
"""
Created on Thu Jan 20 15:24:37 2022

@author: bardos
"""

import pandas as pd
df = pd.DataFrame({"Col1":["foo", "foo", "bar", "bar", 'bar'], "Col2":[0,0,0,1,1], "Col3":["A","A","B","C","D"]})
df

#By default, it removes duplicate rows based on all columns.
df.drop_duplicates()

#To remove duplicates on specific column(s)
df.drop_duplicates(subset=['Col1', 'Col2'])

#This will drop all the records that have duplicates
df.drop_duplicates(subset=['Col1', 'Col2'], keep=False)

#keeping the first of the duplicates
df.drop_duplicates(subset=['Col1', 'Col2'], keep='first')

#keeping the last of the duplicates
df.drop_duplicates(subset=['Col1', 'Col2'], keep='last')
