import pandas as pd

def preprocess(df):

    df = df.dropna()

    # remove duplicate questions
    df = df.drop_duplicates(subset="conversation_id")

    # compute question length
    df["question_length"] = df["question"].apply(lambda x: len(str(x)))

    return df