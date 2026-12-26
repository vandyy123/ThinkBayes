from empiricaldist import Pmf
import numpy as np
import matplotlib.pyplot as plt

hypos = np.arange(101)

prior = Pmf(1, hypos)

prior.normalize()

like_vanilla = hypos / 100

# Update the prior after observing a vanilla cookie.
post = prior * like_vanilla
post.normalize()

prior.plot(label='prior', color='grey')
post.plot(label='posterior', color='red')
plt.legend()
plt.show()






