from datasets import load_dataset
import pandas as pd

def load_openrl_dataset():

    ds = load_dataset("TuringEnterprises/Open-RL")

    df = ds["train"].to_pandas()

    return df