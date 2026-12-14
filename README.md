
# Retail Customer Analytics

## Project Overview
This project explores retail sales performance and customer purchasing patterns using MongoDB Atlas, Python, and Streamlit. It transforms 1,000 retail transactions into an interactive dashboard that presents meaningful business insights.

## Technologies Used
- MongoDB Atlas
- Python
- PyMongo
- Pandas
- Streamlit
- GitHub Codespaces

## Dataset
The project uses the Retail Sales Dataset from Kaggle, containing transaction dates, customer demographics, product categories, quantities, prices, and purchase amounts.

## Project Features
- Overall retail performance metrics
- Revenue and units sold by product category
- Customer purchasing patterns by gender
- Monthly revenue trends with an interactive year filter
- MongoDB aggregation pipelines and indexing

## Project Files
- `app.py` - Interactive Streamlit dashboard
- `database.py` - Database connection and analytical queries
- `import_data.py` - Dataset preparation and MongoDB import
- `retail_sales_dataset.csv` - Retail transaction dataset
- `requirements.txt` - Required Python libraries

## How to Run

1. Install the required libraries:

   ```bash
   pip install -r requirements.txt
   ```

2. Create a MongoDB Atlas cluster and configure database and network access.

3. Create a `.env` file containing your own MongoDB connection string:

   ```env
   MONGO_URI=your_mongodb_connection_string
   ```

4. Import the dataset:

   ```bash
   python import_data.py
   ```

5. Launch the dashboard:

   ```bash
   streamlit run app.py
   ```

## Key Findings
- Total revenue: 456,000
- Total transactions: 1,000
- Total units sold: 2,514
- Average purchase value: 456.00
- Electronics generated the highest revenue.
- Clothing recorded the highest number of units sold.
- May recorded the highest monthly revenue in 2023.

## Academic Purpose
This project was developed for the Advanced Database Systems and Design course at Kent State University. It demonstrates practical applications of document databases, cloud database connectivity, aggregation pipelines, and interactive data visualization.
