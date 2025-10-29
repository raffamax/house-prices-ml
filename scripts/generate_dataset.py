import kagglehub
import pandas as pd

# Download latest version
path = kagglehub.dataset_download("shashanknecrothapa/ames-housing-dataset")

# Load the dataset into a DataFrame
data = pd.read_csv(f"{path}/AmesHousing.csv")

# Save the DataFrame to a new CSV file in the 'data' folder
output_path = "/Users/rafaelmax/dev/python/house-prices-lite/data"
data.to_csv(f"{output_path}/ames_housing.csv", index=False)

print("Path to dataset files:", path)