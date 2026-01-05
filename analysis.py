import pandas as pd
import os 
import pickle

def analyze_file(file_path):
    filename = os.path.basename(file_path)

    ext = file_path.split(".")[-1].lower()

    if ext == "csv":
        df = pd.read_csv(file_path)
    elif ext in ["xlsx", "xls"]:
        df = pd.read_excel(file_path)
    elif ext == "json":
        df = pd.read_json(file_path)
    else:
        raise ValueError("Unsupported Format File")

# numerical statistics
    numerical_stats = {}
    for col in df.columns:
        if df[col].dtype in ["int","float"]:
          numerical_stats[col] = {
            "Count": int(df[col].count()),
            "Mean": round(float(df[col].mean()),2),
            "Std Dev": round(float(df[col].std()),2),
            "Min": round(float(df[col].min()),2),
            "Median": round(float(df[col].median()),2),
            "Max": round(float(df[col].max()),2),
            "Unique": int(df[col].nunique()),
            "Missing": int(df[col].isnull().sum())
        }
# categorical statistics
    categorical_stats = {}
    for col in df.columns:
        if df[col].dtype in ["object"]:
          categorical_stats[col] = {
            "Count": int(df[col].count()),
            "Unique Values": int(df[col].nunique()),
            "Most Common": df[col].mode().iloc[0] if not df[col].mode().empty else None,
            "Missing": int(df[col].isnull().sum()),
        }
    features = df.shape[1]
    numerical_count = df.select_dtypes(include=["int", "float"]).shape[1] 
    categorical_count = df.select_dtypes(include=["object"]).shape[1]     
# Data
    total_rows = len(df.values)
    total_cols = len(df.columns)
    duplicate_rows = df.duplicated().sum()
    total_cells = total_rows * total_cols
    missing_cells = df.isnull().sum().sum()
    missing_percentage = round((missing_cells / len(df))*100, 2)
    duplicate_percentage = round((duplicate_rows / total_rows)*100, 2)
# cardinality
    cardinality ={} 
    for col in df.columns:
        cardinality[col] = (df[col].nunique() / total_rows) * 100
     
# columns quality 
    column_quality = {}

    for col in df.columns:
        missing_count = df[col].isnull().sum()
        unique_count = df[col].nunique()
        cardinality = round((unique_count / total_rows) * 100, 2)
        missing_score = max(0, 100 - missing_percentage)

        # cardinality score
        if cardinality > 80:
          cardinality_score = 40      
        elif cardinality > 50:
          cardinality_score = 60
        elif cardinality > 20:
          cardinality_score = 80
        else:
          cardinality_score = 100

        quality_score = round((missing_score + cardinality_score) / 2, 2)
        column_quality[col] = {
            "Missing %": round((missing_count / total_rows) * 100, 2),
            "Unique": unique_count,
            "Cardinality": cardinality,
            "Quality Score": quality_score
        }
        overall_column_quality = round(sum(col["Quality Score"] for col in column_quality.values())/ len(column_quality),2)

     
# result
    result = {
         "Data preview": {
            "filename": filename,
            "preview":df.head(100).to_dict(orient="records"),
            "columns": df.columns.to_list()},
        "Statistics": {
            "numerical": numerical_stats,
            "categorical": categorical_stats
        },
        "Data Quality": {
            "Overall missing %": round((missing_cells / df.size * 100), 2),
            "Duplicate values": ((duplicate_rows / df.size * 100),2),
            "Overall": overall_column_quality
        },
        "Data box": {
            "Column Quality": column_quality
        },
        "Data": {
            "Missing values": missing_cells,
            "Missing %" : missing_percentage,
            "Duplicate %": duplicate_percentage,
            "Total Cells": total_cells,
            "Total Rows": total_rows,
            "Total Columns": total_cols,
            "Numerical Count": numerical_count,
            "Categorical Count": categorical_count,
            "features": features 
        },
        }
    return result