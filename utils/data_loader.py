import pandas as pd

def load_candidates(path):
    df = pd.read_csv(path)
    df = df.fillna("")
    return df

def load_jobs(path):
    df = pd.read_csv(path)
    df = df.fillna("")
    return df