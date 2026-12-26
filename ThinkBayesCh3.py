from empiricaldist import Pmf
import numpy as np

hypos = np.arange(101)

prior = Pmf(1, hypos)

prior.normalize()

like_vanilla = hypos / 100

# Update the prior after observing a vanilla cookie.
post = prior * like_vanilla
post.normalize()






