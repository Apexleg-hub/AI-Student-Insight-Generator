

#Convert Data into AI-Readable Summary

def summarize_for_ai(df):
    summary = df.describe(include="all").to_string()
    head = df.head(5).to_string()

    return f"""
    Dataset preview:
    {head}

    Statistical summary:
    {summary}
        """
