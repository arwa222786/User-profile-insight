# User Profile Insights using Random User API

## 📊 Project Overview

User Profile Insights is an interactive data analysis dashboard built using Python and Streamlit.

The application retrieves user information from the Random User API, processes and organizes the data using Pandas, and presents demographic insights through statistical analysis and interactive visualizations.

The dashboard allows users to explore user profiles, analyze age and gender distributions, and examine geographical distribution using interactive filters.

## 🎯 Project Objectives

- Retrieve data from an external REST API.
- Extract and organize user information using Pandas.
- Convert JSON data into a structured DataFrame.
- Perform basic statistical analysis.
- Build an interactive dashboard using Streamlit.
- Visualize demographic data through charts.
- Enable dynamic data filtering by country and age group.

## 📡 Data Source

**Random User API**

https://randomuser.me/api/?results=50

The API provides randomly generated user profiles.

The project extracts the following fields:

- First Name
- Last Name
- Gender
- Age
- Country
- Email

## 🛠️ Technologies Used

- Python – Main programming language.
- Pandas – Data manipulation and analysis.
- Requests – API data retrieval.
- Streamlit – Interactive dashboard development.

## ⚙️ Key Features

### 1\. Data Collection

- Fetches 50 user profiles from the Random User API.
- Retrieves data through HTTP requests.
- Includes response status validation.

### 2\. Data Processing

- Converts JSON responses into a Pandas DataFrame.
- Selects relevant columns.
- Renames columns for better readability.
- Groups users into age categories.

### 3\. Interactive Filters

- Country filter using Multiselect.
- Age Group filter using Multiselect.
- Dynamically updates the displayed data and analysis.

### 4\. Statistical Analysis

- Total number of users.
- Average user age.
- Number of male and female users.
- Number of users by country.

### 5\. Data Visualization

- Gender distribution using bar charts.
- Country distribution using bar charts.

### 6\. Additional Features

- Refresh Data button to retrieve new API data.
- Cached data loading for improved performance.
- Customized dashboard appearance using CSS.

## 📈 Key Insights

The dashboard helps explore:

- The average age of users.
- Gender distribution and percentages.
- Countries with the highest user representation.
- Differences between demographic groups.
- Changes in results when applying interactive filters.

## 📂 Project Structure

``` text
User-Profile-Insights/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── screenshots/
    ├── dashboard.png
    ├── filters.png
    └── analysis.png
```

## 🚀 Installation and Setup

### Step 1: Clone the repository

``` bash
git clone YOUR_REPOSITORY_URL
```

### Step 2: Navigate to the project folder

``` bash
cd User-Profile-Insights
```

### Step 3: Install dependencies

``` bash
pip install -r requirements.txt
```

### Step 4: Run the application

``` bash
streamlit run app.py
```

The dashboard will open in your web browser.

## 📦 Requirements

``` text
requests
pandas
streamlit
```

## 🎓 Learning Outcomes

Through this project, I practiced:

- Working with REST APIs.
- Extracting and processing JSON data.
- Data manipulation using Pandas.
- Calculating descriptive statistics.
- Creating interactive dashboards with Streamlit.
- Building dynamic filters and visualizations.
- Improving dashboard design using CSS.

## 👩‍💻 Author

**Arwa Yousif**

GitHub: [arwa222786](<https://github.com/arwa222786>)

## 📌 Project Type

Data Analysis | Python | Streamlit | API Integration

