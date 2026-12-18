import pandas as pd
import matplotlib.pyplot as plt
from numbers import Number
from pathlib import Path
import re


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


def numerical_column_boxplots(dataframe, title="Quartiles of Each Numerical Value", ax=None, label_points=True):
	"""Create a box-and-whisker plot for each numerical column and return its figure and axes."""
	stats = numerical_column_stats(dataframe)
	if stats.empty:
		return None, None

	box_stats = [
		{
			"label": column,
			"whislo": row["min"],
			"q1": row["q1"],
			"med": row["median"],
			"q3": row["q3"],
			"whishi": row["max"],
		}
		for column, row in stats.iterrows()
	]
	if ax is None:
		fig, ax = plt.subplots()
	else:
		fig = ax.figure
	ax.bxp(box_stats, showfliers=False, vert=True)
	if label_points:
		for position, box in enumerate(box_stats, start=1):
			for label, key in (("min", "whislo"), ("q1", "q1"), ("median", "med"), ("q3", "q3"), ("max", "whishi")):
				value = box[key]
				ax.annotate(
					f"{label}: {value:g}",
					(position, value),
					xytext=(5, 5),
					textcoords="offset points",
					va="center",
					fontsize="small",
				)
	ax.set_title(title)
	ax.set_ylabel("Value")
	if len(fig.axes) == 1:
		fig.tight_layout()
	return fig, ax


def categorical_value_dataframes(dataframe, x=10):
	"""Return subsets for each string category in columns with fewer than x unique strings.

	The result maps column names to dictionaries mapping category values to filtered
	DataFrames containing the rows for that category.
	"""
	result = {}
	for column in dataframe.columns:
		string_mask = dataframe[column].map(lambda value: isinstance(value, str))
		categories = dataframe.loc[string_mask, column].unique()
		if len(categories) < x:
			result[column] = {
				category: dataframe.loc[dataframe[column] == category].copy()
				for category in categories
			}
	return result


def categorical_value_boxplots(dataframe, x=10, title="Numerical Values by Category"):
	"""Save a separate boxplot for each categorical subset in an output folder."""
	categories = categorical_value_dataframes(dataframe, x=x)
	groups = [
		(column, category, subset)
		for column, values in categories.items()
		for category, subset in values.items()
		if not numerical_column_stats(subset).empty
	]
	if not groups:
		return None, None

	numerical_columns = dataframe.select_dtypes(include="number")
	column_count = len(numerical_columns.columns)
	values = numerical_columns.to_numpy().ravel()
	values = values[pd.notna(values)]
	if len(values):
		y_min, y_max = values.min(), values.max()
		padding = (y_max - y_min) * 0.05 or 1
		shared_ylim = (y_min - padding, y_max + padding)
	else:
		shared_ylim = None

	output_folder = Path("exploratory boxplots")
	output_folder.mkdir(parents=True, exist_ok=True)
	plots = []
	for index, (column, category, subset) in enumerate(groups, start=1):
		fig, ax = plt.subplots(figsize=(10, 4))
		numerical_column_boxplots(
			subset,
			title=f"{title}: {column} = {category}",
			ax=ax,
			label_points=True
		)
		if shared_ylim is not None:
			ax.set_ylim(shared_ylim)
		filename = re.sub(r"[^A-Za-z0-9._-]+", "_", f"{column}_{category}").strip("._")
		fig.savefig(output_folder / f"{filename}.png", bbox_inches="tight")
		plots.append((fig, ax))
	return plots




