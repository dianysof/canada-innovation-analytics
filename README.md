# Canada Innovation Ecosystem Analytics

### Data Science & AI Analysis of Canada's Innovation Strategy

This project analyzes Canada's innovation ecosystem using **data science, natural language processing (NLP), and generative AI** to identify key challenges and propose policy recommendations that could help Canada become one of the **top 10 global innovation economies by 2030**.

The project was developed as part of the **MIE1624 – Introduction to Data Science and Analytics** course at the **University of Toronto**.

---

# Project Demo

Click the image below to watch a full walkthrough of the project:

https://drive.google.com/file/d/1FLeiST-SNsjqQLM4keid26-8vWKP5P9p/view?usp=share_link

The video demonstrates:

* Data collection from Reddit and Google News
* Sentiment analysis of innovation discussions
* Visualization of innovation ecosystem trends
* An AI chatbot that answers questions about Canada's innovation strategy

---

# Project Overview

Canada has strong research institutions, world-class universities, and increasing startup activity. However, the country struggles to convert innovation inputs into economic outputs. According to the **Global Innovation Index 2024**, Canada ranks **14th globally**, performing well in research and venture capital but lagging in commercialization, intellectual property outputs, and SME scaling. 

This project combines **policy analysis, media sentiment analysis, and global benchmarking** to evaluate Canada's innovation ecosystem and propose a national strategy to improve innovation outcomes.

The analysis integrates:

* Global innovation metrics
* Media and social sentiment analysis
* Policy benchmarking against leading innovation economies
* Data-driven policy recommendations
* An interactive AI chatbot for exploring innovation insights

---

# Project Objectives

The main goals of the project are:

1. Analyze how innovation is measured across countries using global datasets.
2. Compare Canada’s innovation performance with leading economies such as Switzerland and the United States.
3. Analyze media and public sentiment around innovation policy.
4. Identify structural challenges in Canada's innovation ecosystem.
5. Develop a national innovation strategy with practical policy recommendations.
6. Build an AI chatbot capable of answering questions about Canada's innovation ecosystem.

---

# Data Sources

The project analyzes innovation discussions from multiple sources.

## Global Innovation Index Data

Innovation performance across countries was evaluated using metrics such as:

* R&D investment
* Venture capital funding
* technological progress
* human capital
* innovation outputs

Countries such as **Switzerland and the United States consistently rank among the top innovation ecosystems**, while Canada faces challenges in commercialization and productivity growth. 

---

## News Articles

Over **150 innovation-related news articles** were collected from Google News using RSS feeds.

These articles were analyzed to understand how innovation policies and technology developments are portrayed in media narratives.

---

## Reddit Discussions

Reddit posts and comments were collected from subreddits including:

* r/Canada
* r/startups
* r/artificial
* r/technology
* r/CanadaPolitics

These discussions provide insight into **public perception and grassroots opinions** about innovation policy and technology development.

---

# Methodology

The project combines multiple data science and NLP techniques.

## Text Processing

Text data from Reddit and news articles was cleaned and preprocessed using:

* BeautifulSoup
* NLTK
* tokenization
* lemmatization
* HTML removal

---

## Sentiment Analysis

Sentiment classification was performed using the **VADER algorithm**, which categorized text into:

* Positive
* Neutral
* Negative

Results were visualized through:

* sentiment distribution charts
* keyword frequency word clouds
* sentiment trends over time

---

## Key Insights from Sentiment Analysis

The sentiment analysis revealed several important patterns:

* Approximately **50% of news coverage was positive**, highlighting government investment and Canada's AI leadership.
* Around **35% of articles were neutral**, focusing on policy announcements.
* Approximately **15% expressed negative sentiment**, mainly related to regulatory uncertainty and AI ethics concerns.

Reddit discussions showed a different dynamic:

* Neutral posts received the most upvotes.
* Negative posts generated the highest comment engagement.
* Technology-focused subreddits were generally optimistic.
* Broader political subreddits expressed skepticism about federal innovation strategies.

These results highlight a **gap between media narratives and public perception**, suggesting the need for more transparent and responsive policy communication. 

---

# Key Policy Challenges Identified

The analysis identified several structural barriers to innovation in Canada:

1. Commercialization gap between research and market adoption
2. Limited scaling opportunities for SMEs
3. Regional disparities in innovation infrastructure
4. Weak intellectual property monetization
5. Fragmented governance across innovation programs

---

# Proposed Innovation Strategy

The project proposes a **five-pillar national innovation strategy**:

### 1. Commercialization Tax Credit Program

Restructuring Canada's R&D tax credit system to reward commercialization outcomes such as patents, licensing, and IP exports.

### 2. SME Scale-Up Canada Platform

A public-private venture capital initiative designed to help Canadian startups scale globally.

### 3. Regional Transformation Hubs

Innovation hubs in underserved regions to support rural and Indigenous entrepreneurs.

### 4. IP Commercialization Acceleration Fund

A national intellectual property exchange and expanded IP clinics to improve patent monetization.

### 5. Innovation Governance Dashboard

Creation of a National Innovation Coordination Council and a public innovation KPI dashboard.

Together, these initiatives aim to close Canada's innovation output gap and position the country among the **top 10 global innovators by 2030**. 

---

# Chatbot (LLM + RAG System)

The project includes a chatbot built using a **Retrieval-Augmented Generation (RAG)** architecture.

The chatbot allows users to ask questions such as:

* *Why does Canada struggle with innovation commercialization?*
* *How does Canada compare with Switzerland and the United States?*
* *What policies could improve Canada's innovation ecosystem?*

The chatbot retrieves information from the project datasets and policy analysis before generating responses using a large language model.

---

# Project Structure

```
canada-innovation-ecosystem-analytics
│
├── data
│   ├── raw
│   └── processed
│
├── notebooks
│
├── src
│
├── chatbot
│
├── images
│
├── reports
│   └── innovation_strategy_report.pdf
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

# Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Seaborn
* NLTK
* BeautifulSoup
* Feedparser
* Newspaper3k
* LangChain
* OpenAI API
* Jupyter Notebook

---

# Skills Demonstrated

This project demonstrates:

* Data collection from APIs and web sources
* Natural Language Processing (NLP)
* Sentiment analysis
* Data visualization
* Policy analytics
* Generative AI integration
* Retrieval-Augmented Generation (RAG)
* End-to-end data science workflows

---

# Author

GROUP 14
Master of Engineering — Data Science & Machine Learning
University of Toronto
