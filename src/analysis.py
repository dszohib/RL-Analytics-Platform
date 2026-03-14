def compute_metrics(df):

    metrics = {}

    metrics["total_problems"] = len(df)

    metrics["domains"] = df["domain"].nunique()

    metrics["subdomains"] = df["sub_domain"].nunique()

    metrics["avg_question_length"] = int(df["question_length"].mean())

    return metrics