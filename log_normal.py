import numpy as np
from scipy import stats
from scipy.stats import lognorm
import matplotlib.pyplot as plt
fig, ax = plt.subplots(1, 1)

#generate random number
s = 0.954
mean, var, skew, kurt = lognorm.stats(s, moments='mvsk')

s, loc, scale = stats.lognorm.fit(data, floc=0)

x = np.linspace(lognorm.ppf(0.01, s),
                lognorm.ppf(0.99, s), 100)
ax.plot(x, lognorm.pdf(x, s),
       'r-', lw=5, alpha=0.6, label='lognorm pdf')

r = lognorm.rvs(s, size=1000)


rv = lognorm(s)
ax.plot(x, rv.pdf(x), 'k-', lw=2, label='frozen pdf')


ax.hist(r, density=True, bins='auto', histtype='stepfilled', alpha=0.2)
ax.set_xlim([x[0], x[-1]])
ax.legend(loc='best', frameon=False)
plt.show()

############ Generate a log _normal
# import the required libraries
import random
import matplotlib.pyplot as plt

# store the random numbers in a list
nums = []
mu = 10
sigma = 0.4
for i in range(10000):
	temp = random.lognormvariate(mu, sigma)
	nums.append(temp)

# plotting a graph
plt.hist(nums, bins = 200)
plt.show()



#########Fit a log normal
#https://stackoverflow.com/questions/8747761/scipy-lognormal-distribution-parameters
import numpy as np
from scipy import stats

logsample = stats.norm.rvs(loc=10, scale=3, size=1000) # logsample ~ N(mu=10, sigma=3)

sample = np.exp(logsample) # sample ~ lognormal(10, 3)

shape, loc, scale = stats.lognorm.fit(sample, floc=0) # hold location to 0 while fitting

shape, loc, scale
(2.9212650122639419, 0, 21318.029350592606)

np.log(scale), shape  # mu, sigma
(9.9673084420467362, 2.9212650122639419)