import numpy as np

def calculate(list):

    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")
    list_reshp = np.array(list).reshape((3,3))
    total_mean = np.mean(list_reshp)
    vert_mean = np.mean(list_reshp, axis=0)
    horz_mean = np.mean(list_reshp, axis=1)
    total_var = np.var(list_reshp)
    vert_var = np.var(list_reshp, axis=0)
    horz_var = np.var(list_reshp, axis=1)    
    total_std = np.std(list_reshp)
    vert_std = np.std(list_reshp, axis=0)
    horz_std = np.std(list_reshp, axis=1)
    total_max = np.max(list_reshp)
    vert_max = np.max(list_reshp, axis=0)
    horz_max = np.max(list_reshp, axis=1)
    total_min = np.min(list_reshp)
    vert_min = np.min(list_reshp, axis=0)
    horz_min = np.min(list_reshp, axis=1)
    total_sum = np.sum(list_reshp)
    vert_sum = np.sum(list_reshp, axis=0)
    horz_sum = np.sum(list_reshp, axis=1)

    calculations = {
        'mean': [vert_mean, horz_mean, total_mean],
        'variance': [vert_var, horz_var, total_var],
        'standard deviation': [vert_std, horz_std, total_std],
        'max': [vert_max, horz_max, total_max],
        'min': [vert_min, horz_min, total_min],
        'sum': [vert_sum, horz_sum, total_sum]
    }

    return calculations
