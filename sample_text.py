import pandas as pd

def sample_comment_data():
    """Fixture providing sample comment data."""
    
    data = {
        "Review Title": [
            "Great product! Highly recommend.",
            "Poor quality, not worth the money.",
            "Average product, does the job.",
            "Excellent customer service!",
            "Shipping was very slow."
        ],
        "Customer name": ["Alice", "Bob", "Charlie", "David", "Eve"],
        "Date": pd.to_datetime([
            "2023-01-01", "2023-01-02", "2023-01-03", "2023-01-04", "2023-01-05"
        ]),
        "Category": ["electronics", "home", "electronics", "service", "shipping"],
        "Comment": [
            "Great product! Highly recommend.",
            "Poor quality, not worth the money.",
            "Average product, does the job.",
            "Excellent customer service!",
            "Shipping was very slow."
        ],
        "Rating": ["4.0 out of 5", "2.0 out of 5", "3.0 out of 5", "5.0 out of 5", "2.0 out of 5"],
        "Useful": ["7 people found this helpful", "3 people found this helpful", None, "10 people found this helpful", None]
    }
    
    return pd.DataFrame(data)