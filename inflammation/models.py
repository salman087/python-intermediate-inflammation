"""Module containing models representing patients and their data.

The Model layer is responsible for the 'business logic' part of the software.

Patients' data is held in an inflammation table (2D array) where each row contains 
inflammation data for a single patient taken over a number of days 
and each column represents a single day across all patients.
"""

import numpy as np


def load_csv(filename):  
    """Load a Numpy array from a CSV

    :param filename: Filename of CSV to load
    """
    return np.loadtxt(fname=filename, delimiter=',')


def daily_aggregate(data, func):
    """Apply an aggregation function to a 2d inflammation data array over patients.

    :param data: 2D inflammation data array
    :param func: Aggregation function to apply (e.g. np.mean, np.max, np.min)
    """
    return func(data, axis=0)


def daily_mean(data):
    """Calculate the daily mean of a 2d inflammation data array."""
    return daily_aggregate(data, np.mean)


def daily_max(data):
    """Calculate the daily max of a 2d inflammation data array."""
    return daily_aggregate(data, np.max)


def daily_min(data):
    """Calculate the daily min of a 2d inflammation data array."""
    return daily_aggregate(data, np.min)


class Patient:
    """A patient in an inflammation study."""

    def __init__(self, name):
        self.name = name

