import pandas as pd
import matplotlib.pyplot as plt

# Load Excel file
df = pd.read_excel(
    r"C:\Users\jeetk\OneDrive\Desktop\Pandas\matplotlib\file_example_XLS_1000.xls",
    sheet_name="Sheet1"
)

# Group by First Name
df_grouped = df.groupby("First Name")["Age"].mean()

plt.figure(figsize=(15,6))

df_grouped.plot(kind='bar')

# Only 45° angle labels, no zig-zag
plt.xticks(rotation=45, ha='right')

plt.ylabel("Age")
plt.title("Age by First Name (45° Labels)")
plt.tight_layout()
plt.show()
