import csvFunctions as cf
import argparse


def main():
	parser = argparse.ArgumentParser()
	parser.add_argument("filepath", help="path to the CSV file")
	filepath = parser.parse_args().filepath
	df = cf.csv_to_dataframe(filepath)
	print(df.head(5))
	print(cf.numerical_column_stats(df))


if __name__ == "__main__":
	main()
