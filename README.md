# Live Demo 
[click Here](https://ml-files-analyzer-1.onrender.com/)

# Ml Data Analyzer 🚀

* A Web based Data Analysis project for analyzing the datasets 
built using HTML,CSS,Bootstrap for frontend and python, FastAPI
for backend.
* Designed to analyze structured datasets (CSV, Xlxs, xls, json)
and generates Data Preview (data), Statistical Analysis (numerical, categorical) : mean,
median, min, max, unique, missing etc..,

# Features 📷

📋 Data Preview
   🔃 rows
   🔃 Columns
   📁 df.head() * sample data
   
📈 Statistics

*  🔢 numerical
     * mean
     * median
     * missing
     * min
     * max
     * unique
     * std dev
     * count
     
 *  🔡 Categorical 
       * count
       * unique
       * most common
       * missing
       
* 🥇 Data Quality
     * overall quality
     * misisng %
     * duplicates %
     * total cells
     * cardinality

# Project Structure 📽️
|

|--pyache

|--static/css

|--templates/--index.html
            /--analyzer.html
|--analysis.py

|--app.py

|--requirements.txt

|--readme.md
     
# How it will work 🤖
1. Upload file (.csv, .xls, .xlxs, .json) ⬆️
   upload through frontend
   
2. Backend processing
   * through frontend file got uploads and gets
     read automatically by backend using FastAPI
     and then reads file and performs different operations
     based on analysis.py and user requirements
     like data preview, statistical analysis like numerical,
     categorical and data quality.
     * file got computed using pandas. .
3. Output
   Results are returned via API endpoints and gives us in a result page.


# Tech Stack ⚙️

| Technology | Usage |
|-----------|--------|
| Python | Backend logic |
| FastAPI | API framework |
| Pandas | Data processing |
| NumPy | Numerical computation |
| HTML/CSS | Frontend |
| Bootstrap | Styling |

# How to run the project 

1. Clone the repository
'''
git clone https://github.com/Ajju-03/ml-data-analyzer.git
'''
2. Install dependencies
'''
 pip install -r requirements.txt
'''  
  
