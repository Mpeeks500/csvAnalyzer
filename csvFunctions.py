import pandas as pd
from numbers import Number


def csv_to_dataframe(filename):
	"""Load a CSV file and return its contents as a pandas DataFrame."""
	first_row = pd.read_csv(filename, nrows=1, header=None).iloc[0]
	has_number_or_null = any(
		pd.isna(value) or isinstance(value, Number)
		for value in first_row
	)

	if has_number_or_null:
		return pd.read_csv(filename, header=None)
	return pd.read_csv(filename)


def numerical_column_stats(dataframe):
	"""Return descriptive statistics, including the 5-number summary, for each numerical column."""
	numerical_columns = dataframe.select_dtypes(include="number")
	return pd.DataFrame({
		"average": numerical_columns.mean(),
		"standard_deviation": numerical_columns.std(),
		"min": numerical_columns.min(),
		"q1": numerical_columns.quantile(0.25),
		"median": numerical_columns.median(),
		"q3": numerical_columns.quantile(0.75),
		"max": numerical_columns.max(),
	})
