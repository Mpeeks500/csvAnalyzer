import csvFunctions as cf
import argparse
import matplotlib.pyplot as plt


def main1():
	# Tests csv_to_dataframe, numerical_column_stats, and numerical_column_boxplots functions
	parser = argparse.ArgumentParser()
	parser.add_argument("filepath", help="path to the CSV file")
	filepath = parser.parse_args().filepath
	df = cf.csv_to_dataframe(filepath)
	print(df.head(5))
	print(cf.numerical_column_stats(df))
	fig, axis = cf.numerical_column_boxplots(df)
	plt.show()

def main2():
	# Tests categorical_value_dataframes
	parser = argparse.ArgumentParser()
	parser.add_argument("filepath", help="path to the CSV file")
	filepath = parser.parse_args().filepath
	df = cf.csv_to_dataframe(filepath)
	categorical_dataframes = cf.categorical_value_dataframes(df)
	for column, categories in categorical_dataframes.items():
		print(f"Column: {column}")
		for category, sub_df in categories.items():
			print(f"  Category: {category}")
			print(f"    Rows: {len(sub_df)}")
			print(sub_df.head(5))

def main3():
	# Tests categorical_value_boxplots
	parser = argparse.ArgumentParser()
	parser.add_argument("filepath", help="path to the CSV file")
	filepath = parser.parse_args().filepath
	df = cf.csv_to_dataframe(filepath)
	plots = cf.categorical_value_boxplots(df)
	if plots is not None:
		plt.show()
	else:
		print("No categorical subsets with numerical data found.")

if __name__ == "__main__":
	main3()
