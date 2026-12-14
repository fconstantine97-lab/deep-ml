import numpy as np
def final_grade(scores, weights):
    final = np.dot(scores, weights) / np.sum(weights)
    return final
