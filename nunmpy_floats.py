# -*- coding: utf-8 -*-
"""
Created on Thu Aug 31 09:11:08 2023

@author: bardos
https://numpy.org/doc/stable/reference/generated/numpy.format_float_positional.html
"""

import numpy as np

z = np.format_float_positional(np.float32(np.pi))
print(z)

numb = 6873.363320000001

numb_float64 = np.format_float_positional(np.float64(numb))
print(numb_float64)

numb_float32 = np.format_float_positional(np.float32(numb))
print(numb_float32)

numb_float16 = np.format_float_positional(np.float16(numb))
print(numb_float16)
