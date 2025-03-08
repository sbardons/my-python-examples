data2 = {
    "firstname": ["Sally", "Mary", "John"],
    "age": [50, 4, 30],
    "favourite color": ["blue", "red", "green"],
}

df = pd.DataFrame(data2)


import random

a = random.gauss(4, 1)
print(int(a))
####################


# import the required libraries
import random
import matplotlib.pyplot as plt

# store the random numbers in a list
nums = []
mu = 5
sigma = 3

for i in range(10000):
    temp = random.lognormvariate(mu, sigma)
    nums.append(temp)

# plotting a graph
plt.hist(nums, bins=200)
plt.show()


import scipy.stats
import matplotlib.pyplot as plt

distribution = scipy.stats.norm(loc=100, scale=5)
sample = distribution.rvs(size=10000)
plt.hist(sample)
plt.show()
print(distribution.stats("mvsk"))


distribution = scipy.stats.gengamma(100, 70, loc=50, scale=10)
sample = distribution.rvs(size=10000)
plt.hist(sample)
plt.show()
print(distribution.stats("mvsk"))  # [mean, variance, skew, kurtosis]


random.lognormvariate(5000, 3000)
