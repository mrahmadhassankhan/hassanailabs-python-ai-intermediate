"""Exercise 31: measure, profile, and make it faster.  Fill in the five TODOs, then run: python check.py"""
import cProfile
import pstats
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np


def time_it(fn, repeat=5):
    # TODO 1: call fn() `repeat` times, timing each call with time.perf_counter(). Return the fastest time in seconds.
    raise NotImplementedError


def hottest(fn):
    # TODO 2: run fn under cProfile.Profile() (profiler.runcall(fn)), then read
    # pstats.Stats(profiler).get_stats_profile().func_profiles. Return the name of the Python function with the
    # highest tottime. Skip built-ins: their file_name is "~".
    raise NotImplementedError


def unique_words(texts):
    # TODO 3: how many different words (lower case, split on spaces) are in all the texts? It must be fast for
    # 100,000 words: use a set, not a list.
    raise NotImplementedError


def top_k(query, matrix, k=3):
    # TODO 4: the row numbers of the k rows of matrix most similar to query by cosine, best first, as a list.
    # No Python loop over the rows: one matrix product.
    raise NotImplementedError


def ask_all(questions, ask, workers=8):
    # TODO 5: call ask(question) for every question in a ThreadPoolExecutor, and return the answers in order.
    raise NotImplementedError
