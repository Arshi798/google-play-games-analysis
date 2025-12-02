# 🎮 Google Play Games Data Analysis – Narin Games Technical Task

This repository contains the full implementation of a data analysis task completed for **Narin Games**, focusing on:

- Web scraping (crawler development)
- Data cleaning and structuring
- Storing game data in **Elasticsearch**
- Visual analytics using **Kibana**
- Extracting real insights from Google Play market data
- Preparing a final analytical report (PDF)

---

# 📌 1. Project Overview

The objective of this project was to analyze mobile games available on Google Play in order to understand:

- Market structure  
- User behavior  
- Game popularity patterns  
- Rating distributions  

The final deliverables include:

- Python-based crawler  
- Structured JSON & NDJSON datasets  
- Elasticsearch index  
- Kibana dashboards  
- Technical + analytical PDF report  

---

# 📥 2. Data Collection (Crawler)

### 🔧 Tools Used:
- **Python**
- **Selenium WebDriver** (ChromeDriver)
- BeautifulSoup / Requests (initial attempt)

### 📌 Summary

Initial attempts with `requests` + `BeautifulSoup` failed due to **dynamic JavaScript-rendered content** on Google Play.

Crawler was therefore implemented using **Selenium** to extract dynamic elements reliably.

### ✔ Crawling Steps:
1. Load main Google Play collection page  
2. Extract game links (up to **2 depth levels**)  
3. For each game, extract:
   - `title`  
   - `genre`  
   - `downloads`  
   - `rating`  
   - `count_rating`  
   - `description`  
   - `url`
4. Save raw data to:  
   **`games_sample.json`**
5. Clean and convert data to NDJSON:  
   **`games_cleaned.ndjson`**

Crawler code is included in the repository.

---

# 🗂 3. Data Structure

Each game entry contains the following fields (based on the extracted dataset and confirmed in the PDF report):

| Field | Description |
|-------|-------------|
| title | Name of the game |
| genre | Game category |
| downloads | Number of installs |
| rating | Average rating |
| count_rating | Number of user votes |
| description | Full game description |
| url | Google Play link |

⚠ **Important:** Due to Google Play limitations, two fields (`genre`, `downloads`) were sometimes missing — as documented in the final PDF report.

---

# 🗄 4. Elasticsearch Storage

- Elasticsearch Version: **7.17.10**  
- Kibana Version: **7.17.10**  
- Index name: **`3v_games`**

The environment was deployed using `docker-compose.yml`.

Dataset was imported into Elasticsearch using NDJSON bulk indexing.

---

# 📊 5. Kibana Visualizations

Three main charts were developed (see PDF report for screenshots):

### 📈 1) Rating Distribution (Histogram)
- Most games fall in the **4.2 – 4.6** rating range  
- Very few games have ratings below **3.5**

### 📉 2) Rating vs. Vote Count (Scatter Plot)
- Strong positive correlation  
- Higher quality games receive exponentially more votes  
- Indicates both popularity + user satisfaction

### 📊 3) Average Vote Count per Rating Range
- Highest user engagement occurs in the **4.0 – 5.0** range  
- Consistent with market behavior of successful mobile titles

---

# 🔍 6. Key Insights & Findings

Based on the analysis and as outlined in the PDF report:

### ⭐ 1. Quality clustering in high-rating range  
Most successful games have ratings **above 4.2**.

### ⭐ 2. Popularity ↔ Satisfaction link  
Games with higher ratings receive *dramatically more* votes.

### ⭐ 3. Main competition occurs in the 4.2–4.8 range  
This is where the strongest mobile games compete.

---

# 💡 7. Recommendations for Narin Games

These strategic recommendations were included in the final report:

- Focus on achieving **minimum 4.3 rating** through technical & visual quality  
- Release frequent updates to maintain rating performance  
- Study patterns from top-performing Free Games for feature inspiration  
- Prioritize user experience improvements to boost engagement metrics

---

# 🧾 8. Final Report

📄 Full PDF Report: **Report.pdf**

Contains:
- Methodology  
- Technical approach  
- Challenges faced  
- Visual analytics  
- Findings & insights  
- Recommendations  

---

# 🛠 9. How to Run the Project

### 1️⃣ Clone repository
```bash
git clone https://github.com/Arshi798/<repo-folder-name>
cd <repo-folder-name>
### 2️⃣ Start Elasticsearch + Kibana
```bash
docker-compose up -d

