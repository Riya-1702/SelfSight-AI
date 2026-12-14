# 🛒 ShelfSight AI – Smart Inventory and Shelf Monitoring System

An AI-powered inventory monitoring system that uses Computer Vision and Machine Learning to detect products on retail shelves, count available items, identify low-stock products, and forecast future product demand.

## 📌 Project Overview

Managing inventory manually in supermarkets and retail stores can be time-consuming and prone to human errors. ShelfSight AI aims to simplify this process by automating shelf monitoring using Artificial Intelligence.

The system analyzes uploaded shelf images, detects visible products using YOLOv8, calculates product counts, checks inventory levels, and identifies products that need restocking.

It also uses Machine Learning to forecast future product demand based on historical sales data.

## 🎯 Objectives

- Automate product detection and counting from shelf images.
- Monitor product availability on retail shelves.
- Identify low-stock products using predefined reorder levels.
- Generate inventory reports automatically.
- Forecast future product demand using Machine Learning.
- Maintain historical inventory records.
- Visualize inventory information through an interactive dashboard.

## ✨ Key Features

### 1. AI-Based Object Detection
- Uses YOLOv8 for object detection.
- Detects products from uploaded shelf images.
- Displays bounding boxes around detected objects.
- Calculates total detected objects.
- Provides category-wise product counts.

### 2. Smart Inventory Monitoring
- Maintains product inventory information using CSV data.
- Compares detected quantities with predefined reorder levels.
- Automatically identifies low-stock products.
- Displays sufficient-stock and low-stock status.

### 3. Demand Forecasting
- Uses Random Forest Regression for demand prediction.
- Analyzes historical sales data.
- Uses features such as:
  - Day of the week
  - Previous day's sales
  - Sales from previous two and three days
  - Three-day rolling average
- Generates future demand predictions for a selected product.

### 4. Inventory Analytics
- Displays product detection charts.
- Shows shelf quantity versus reorder level.
- Provides inventory stock-status visualization.
- Displays future demand trends.

### 5. Inventory History Management
- Uses SQLite database to store inventory reports.
- Maintains records of previous inventory scans.
- Displays historical inventory information.
- Allows users to refresh inventory history.

### 6. Excel Report Export
- Allows users to download inventory reports.
- Supports Excel format for further analysis.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Computer Vision | OpenCV |
| Object Detection | YOLOv8 |
| Machine Learning | Scikit-learn |
| ML Algorithm | Random Forest Regressor |
| Data Processing | Pandas, NumPy |
| Dashboard | Streamlit |
| Data Visualization | Plotly, Matplotlib |
| Database | SQLite |
| Data Storage | CSV |
| Excel Export | OpenPyXL |

## 🏗️ Project Architecture

The project follows this workflow:

```text
             Shelf Image
                  |
                  v
          Image Upload
                  |
                  v
          YOLOv8 Detection
                  |
                  v
        Product Identification
                  |
                  v
          Product Counting
                  |
                  v
        Inventory Monitoring
                  |
          +-------+-------+
          |               |
          v               v
      Stock Status    Inventory Report
          |               |
          +-------+-------+
                  |
                  v
           SQLite Database
                  |
                  v
          Inventory History

       Historical Sales Data
                  |
                  v
        Data Preprocessing
                  |
                  v
       Feature Engineering
                  |
                  v
       Random Forest Model
                  |
                  v
        Demand Forecasting
                  |
                  v
          Future Predictions
                  |
                  v
          Streamlit Dashboard
```

## 📂 Project Structure

```text
ShelfSight-AI/
│
├── app.py
├── requirements.txt
├── README.md
│
├── generate_sales_data.py
│
├── test_detection.py
├── test_inventory.py
├── test_forecasting.py
├── test_database.py
│
├── yolov8n.pt
│
├── src/
│   ├── __init__.py
│   ├── detector.py
│   ├── inventory.py
│   ├── forecasting.py
│   ├── database.py
│   └── analytics.py
│
├── data/
│   ├── inventory.csv
│   ├── sales.csv
│   └── shelfsight.db
│
├── assets/
│   ├── sample_shelf.jpg
│   └── uploaded_shelf.jpg
│
└── models/
```

**Note:** The exact files in the project may vary depending on the version shared. The `venv` virtual environment folder should not be included in the ZIP or GitHub repository.

## ⚙️ Installation and Setup

Follow these steps to run ShelfSight AI on your computer.

### Step 1: Clone the Repository

```bash
git clone https://github.com/Riya-1702/SelfSight-AI.git
```

Navigate to the project directory:

```bash
cd SelfSight-AI
```

Alternatively, download and extract the project ZIP file.

### Step 2: Install Python

Install Python 3.12 or a compatible Python version.

Check the installed version:

```bash
python --version
```

On macOS, you can also use:

```bash
python3 --version
```

### Step 3: Create a Virtual Environment

**For Windows:**

```powershell
python -m venv venv
```

Activate it using:

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate the environment again:

```powershell
.\venv\Scripts\Activate.ps1
```

Alternatively, using Windows Command Prompt:

```cmd
venv\Scripts\activate.bat
```

**For macOS/Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 4: Install Dependencies

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

Install additional dashboard and Excel dependencies if they are not already included:

```bash
pip install plotly openpyxl
```

### Step 5: Check Project Data

Make sure the following files are available:

- `data/inventory.csv`
- `data/sales.csv`
- `assets/sample_shelf.jpg`
- `yolov8n.pt`

If the sales dataset is missing or needs to be regenerated, run:

```bash
python generate_sales_data.py
```

This generates sample sales data for demand forecasting.

### Step 6: Run the Application

From the main project directory, execute:

```bash
streamlit run app.py
```

The terminal will display a local URL, usually:

```text
http://localhost:8501
```

Open this URL in your web browser to access the ShelfSight AI dashboard.

## 🧪 Testing

The project contains individual test files for checking different modules.

Run the following commands from the main project directory:

**1. Test Object Detection**

```bash
python test_detection.py
```

**2. Test Inventory Management**

```bash
python test_inventory.py
```

**3. Test Demand Forecasting**

```bash
python test_forecasting.py
```

**4. Test Database Operations**

```bash
python test_database.py
```

These tests help verify the individual project modules.

## 📊 Sample Output

The application provides the following outputs:

- Total number of detected objects.
- Category-wise product counts.
- Annotated shelf image with bounding boxes.
- Product-wise inventory report.
- Low-stock alerts.
- Inventory analytics and charts.
- Future demand predictions for a selected product.
- Historical inventory records.
- Downloadable Excel reports.

## 🧠 Machine Learning Approach

### Object Detection – YOLOv8

YOLOv8 is used to detect objects in uploaded shelf images.

The model processes an image and identifies objects belonging to its supported classes. The detected objects are counted category-wise to estimate visible shelf quantities.

### Demand Forecasting – Random Forest Regression

Random Forest Regression is used to predict future product demand.

The model uses historical sales information and engineered time-series features to estimate future sales for a selected product.

The forecasting module generates predictions for the requested number of future days.

## ⚠️ Limitations

- The pretrained YOLOv8 model detects general object categories rather than specific product brands or SKUs.
- Detection performance may be affected by overlapping products, poor lighting, and partially visible objects.
- The current application processes uploaded images rather than continuous live camera feeds.
- Inventory thresholds and unit prices are predefined sample values.
- The sales dataset may contain synthetically generated sample records and should not be treated as actual retail sales data.
- Demand forecasting performance has not been established through real-world validation.
- Inventory updates are based on detected visible quantities, not complete warehouse stock.

## 🚀 Future Enhancements

- Train a custom YOLO model for retail-specific product detection.
- Add real-time shelf monitoring using CCTV or cameras.
- Integrate IoT-based inventory monitoring.
- Implement automated restocking notifications.
- Improve forecasting using advanced time-series models.
- Add cloud-based database integration.
- Support product-level and SKU-level recognition.
- Develop a complete retail inventory management platform.

## 👩‍💻 Author

**Riya Sharma**

Computer Science and Engineering (Artificial Intelligence)

Project: ShelfSight AI – Smart Inventory and Shelf Monitoring System

## 📜 License

This project is developed for educational, learning, and portfolio purposes.

---

⭐ If you find this project interesting, consider giving the repository a star!
