# WhatsApp Chat Analyzer

Welcome to my **WhatsApp Chat Analyzer** project. In this project, I built an **interactive data analysis application using Python and Streamlit** that analyzes exported WhatsApp chat data and generates meaningful insights.

The system processes chat files and provides **statistics, visualizations, word clouds, emoji analysis, and activity patterns** to understand communication behavior within a conversation.

---

## Dataset

The dataset used in this project is an **exported WhatsApp chat file (.txt)** obtained directly from WhatsApp.

Users can export chat data from WhatsApp using:

WhatsApp → Chat → Export Chat → Without Media

The exported file contains:

- Timestamp
- Sender name
- Message content

This data is then processed to extract structured information for analysis.

---

## Tools & Libraries

### Programming
- Python

### Libraries
- Pandas
- Matplotlib
- Seaborn
- WordCloud
- Emoji
- URLExtract

### Framework
- Streamlit (for interactive web application)

---

## Project Workflow

### 1. Data Preprocessing

The raw WhatsApp chat text file is parsed and converted into a structured dataframe.

Key preprocessing steps include:

- Extracting timestamps
- Identifying users
- Separating messages
- Converting dates into structured time features (Year, Month, Day, Hour, Minute)

Example preprocessing logic: :contentReference[oaicite:0]{index=0}

---

### 2. Feature Extraction

Additional features were extracted from the chat data:

- Number of messages
- Total words
- Media messages
- Links shared
- Message timestamps

Statistical calculations are handled through helper functions.

Example analytics functions: :contentReference[oaicite:1]{index=1}

---

### 3. Interactive Dashboard

The analysis is displayed through a **Streamlit dashboard**, allowing users to upload their chat file and view results instantly.

The dashboard provides:

- Message statistics
- Activity timelines
- Word frequency analysis
- Emoji distribution
- User participation analysis

Dashboard implementation: :contentReference[oaicite:2]{index=2}

---

## Features of the Chat Analyzer

### Basic Statistics
- Total messages
- Total words
- Media shared
- Links shared

### User Analysis
- Most active users in the group
- Percentage contribution of each user

### Timeline Analysis
- Monthly message trends
- Daily message trends

### Activity Maps
- Most active day of the week
- Most active month
- Weekly activity heatmap

### Text Analysis
- Word Cloud visualization
- Most common words used in chat

### Emoji Analysis
- Most frequently used emojis
- Emoji distribution chart

---

## Key Insights

This project helps reveal interesting communication patterns such as:

- Who sends the most messages
- When users are most active
- Commonly used words and emojis
- Media and link sharing behavior
- Messaging activity trends over time

---

## Real-World Applications

WhatsApp chat analysis can be useful in several areas:

- **Social Media Analytics**
  Understanding communication patterns in groups.

- **Customer Support Analysis**
  Businesses can analyze chat interactions with customers.

- **Community Engagement Monitoring**
  Track participation levels in online communities.

- **Sentiment & Communication Research**
  Researchers can analyze conversational patterns.

- **Team Collaboration Analysis**
  Companies can evaluate internal communication dynamics.

---

## Conclusion

This project demonstrates how **data analysis, visualization, and interactive dashboards** can transform raw chat logs into meaningful insights.

By combining **Python, Streamlit, and data visualization libraries**, the application provides a simple and powerful way to analyze messaging behavior.

---

## Contact

For questions, feedback, or collaboration:

LinkedIn:  
https://www.linkedin.com/in/pranav-kumar-553583394  

Email:  
d.sci.pranav@gmail.com
