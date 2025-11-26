import numpy as np 
import pandas as pd  
import matplotlib.pyplot as plt 
import seaborn as sns


#function to generate random sales per product
def generate_random_sales(min_val,max_val,size):
    return np.random.randint(min_val,max_val+1,size) #size= how many random nmbrs to make
