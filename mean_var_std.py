import numpy as np

def calculate(list):
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.")
    matrix = np.array(list).reshape(3, 3)

    mean_axis1 = np.average(matrix, axis = 0).tolist()
    mean_axis2 = np.average(matrix, axis = 1).tolist()
    mean_flattened = np.average(matrix).tolist()

    variance_axis1 = np.var(matrix, axis = 0).tolist()
    variance_axis2 = np.var(matrix, axis = 1).tolist()
    variance_flattened = np.var(matrix).tolist()

    standard_deviation_axis1 = np.std(matrix, axis = 0).tolist()
    standard_deviation_axis2 = np.std(matrix, axis = 1).tolist()
    standard_deviation_flattened = np.std(matrix).tolist()

    max_axis1 = np.max(matrix, axis = 0).tolist()
    max_axis2 = np.max(matrix, axis = 1).tolist()
    max_flattened = np.max(matrix).tolist()

    min_axis1 = np.min(matrix, axis = 0).tolist()
    min_axis2 = np.min(matrix, axis = 1).tolist()
    min_flattened = np.min(matrix).tolist()

    sum_axis1 = np.sum(matrix, axis = 0).tolist()
    sum_axis2 = np.sum(matrix, axis = 1).tolist()
    sum_flattened = np.sum(matrix).tolist()

    calculations = { 
        'mean': [mean_axis1, mean_axis2, mean_flattened],
        'variance': [variance_axis1, variance_axis2, variance_flattened],
        'standard deviation': [standard_deviation_axis1, standard_deviation_axis2, standard_deviation_flattened],
        'max': [max_axis1, max_axis2, max_flattened],
        'min': [min_axis1, min_axis2, min_flattened],
        'sum': [sum_axis1, sum_axis2, sum_flattened]
    }
    return calculations