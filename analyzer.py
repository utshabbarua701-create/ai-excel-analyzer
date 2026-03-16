import pandas as pd

def load_file(file):
    df = pd.read_excel(file)
    return df

def basic_summary(df):
    return df.describe()

def find_duplicates(df):
    return df[df.duplicated()]

def column_list(df):
    return df.columns.tolist()