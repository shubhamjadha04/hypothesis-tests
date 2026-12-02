import numpy as np
import pandas as ps
from scipy.stats import norm

def two_sample_ztest(sample1,sample2,sd1,sd2,sig_level):
    sample_mean1 = np.mean(sample1)
    sample_mean2 = np.mean(sample2)

    sd_error = np.sqrt((sd1**2)/len(sample1) + (sd2**2)/len(sample2))

    z_stats = (sample_mean1 - sample_mean2) / sd_error

    CV = norm.ppf(1-sig_level/2)
    
    if z_stats > CV:
        print("H0 is rejected")
        print("there is significant difference in sample mean and population mean")
    
    else:
        print("Fail to reject H0")
        print("there is no significant difference in sample mean and population mean")

# 
data1 = np.random.randint(1,1000,500)
data2 = np.random.randint(1,1000,500)
sd1 = np.std(data1)
sd2 = np.std(data2)
sample1 = np.random.choice(data1,100)
sample2 = np.random.choice(data2,100)
two_sample_ztest(sample1,sample2,sd1, sd2, sig_level=0.05 )