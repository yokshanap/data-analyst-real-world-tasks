Day 1 – Task 1: Sales Decrease Analysis
Completed
 GitHub project

1. Business problem
Task: Find the issue behind the sales decrease from October to November.

The company wanted to understand:
- Why did sales decrease?
- Which product category caused the decrease?
- What was the total revenue loss?
- What should the company do to improve sales?
2. GitHub repository structure
We created a GitHub repository and added our Task 1 folder.
data-analyst-real-world-tasks/
│
└── Task_01_Sales_Analysis/
    │
    ├── sales_analysis.py
    ├── sales.csv
    └── report.txt


3. What each file contains
File	Purpose
sales.csv	Original sales dataset
sales_analysis.py	Python code for analysing sales
report.txt	Business findings and recommendations
4. Python concepts and functions we used
No.	Function/concept	Purpose
1	import pandas as pd	Import Pandas
2	pd.read_csv()	Load CSV file
3	print(df)	Display dataset
4	df.info()	Check data types and non-null values
5	df.shape	Find rows and columns
6	df.columns	Display column names
7	df.isnull().sum()	Find missing values
8	drop_duplicates()	Remove duplicate records
9	pd.pivot_table()	Summarise sales by category and month
10	round()	Round numerical results
11	pd.to_datetime()	Convert dates into datetime format
12	.dt.month	Extract month from dates
Important analysis we performed
- Monthly sales comparison: October vs November.
- Category-wise revenue comparison.
- Revenue difference between the two months.
- Percentage decrease.
- Quantity sold analysis.
- Average selling price using sales and quantity.
- Pivot tables using index, columns, values, and aggfunc.
5. Business report structure
Our report.txt contained:
1. Company name
2. Task name
3. Task ID
4. Analysis period
5. Prepared by
6. Business problem
7. Dataset description
8. Data cleaning and preparation
9. Analysis methodology
10. Key findings
11. Category responsible for sales decrease
12. Revenue loss
13. Root cause
14. Business recommendations
15. Conclusion
6. What i learned from Task 1
i didn't just write Python code. i followed an actual Data Analyst workflow:
1. Understand the business problem
   
   Identify what the manager wants to know.
2. Inspect the dataset
   
   Understand rows, columns and information.
3. Clean the data
   
   Handle missing values and duplicates.
4. Analyse the data
   
   Use Pandas and pivot tables.
5. Find business insights
   
   Identify the category responsible for revenue loss.
6. Prepare a report
   
   Explain findings and recommendations.
7. Upload to GitHub
   
   Maintain project files and demonstrate your work.
