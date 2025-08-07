from src.data.processor import DataProcessor

processor = DataProcessor(data_path="data")

df = processor.load_customer_comments("customer_comment.csv")
df = processor._clean_comments_data(df)
sumary_data = processor.get_data_summary(df)

example = processor._create_sample_comment_data()

print(example.head())
print(df.head())


# comments = df[df["Customer name"] == "Rishikumar Thakur"]["Comments"]

# for i in comments:
#     print(i)