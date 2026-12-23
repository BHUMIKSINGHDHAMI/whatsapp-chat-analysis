# WhatsApp Chat Analyzer

## 📌 Overview

WhatsApp Chat Analyzer is a Python-based web application that analyzes exported WhatsApp chat conversations and provides useful insights through interactive visualizations.

The application allows users to upload their WhatsApp chat export (`.txt` file), select a particular participant or analyze the entire group, and explore different messaging patterns and statistics.

It uses **Python, Pandas, Streamlit, Matplotlib, Seaborn, and WordCloud** to process chat data and present the results in an easy-to-understand visual format.

## ✨ Features

- **Top Statistics:** Displays total messages, total words, media shared, and links shared.
- **Monthly Timeline:** Shows message activity month by month.
- **Daily Timeline:** Displays the number of messages sent on different dates.
- **Activity Map:** Identifies the busiest day and month.
- **Weekly Activity Map:** Visualizes messaging activity across different days and hours using a heatmap.
- **Most Busy Users:** Identifies the most active participants in a group chat.
- **WordCloud:** Generates a word cloud based on frequently used words.
- **Most Common Words:** Displays the most frequently used words in conversations.
- **Emoji Analysis:** Analyzes frequently used emojis and displays their distribution.
- **Individual Analysis:** Allows users to analyze messages from a particular participant.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Pandas | Data processing and analysis |
| Matplotlib | Data visualization |
| Seaborn | Heatmap visualization |
| WordCloud | Word cloud generation |
| URLExtract | Extracting links from messages |
| Emoji | Emoji detection and analysis |
| Regular Expressions | WhatsApp message parsing |

## 📂 Project Structure

```text
whatsapp-chat-analysis-main/
│
├── app.py                 # Main Streamlit application
├── preprocessor.py        # WhatsApp chat preprocessing
├── helper.py              # Data analysis functions
├── stop_hinglish.txt      # Stop words for text analysis
├── requirements.txt       # Project dependencies
└── README.md              # Project documentation
```

## 📥 Getting Started

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### 2. Open the Project in VS Code

Open VS Code, select **File → Open Folder**, and choose the downloaded project folder.

Alternatively, open the folder through the terminal:

```bash
cd whatsapp-chat-analysis-main
code .
```

### 3. Create a Virtual Environment

For macOS/Linux:

```bash
python3 -m venv venv
```

### 4. Activate the Virtual Environment

For macOS/Linux:

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

If `requirements.txt` is not available, install the dependencies manually:

```bash
pip install streamlit pandas matplotlib seaborn wordcloud urlextract emoji
```

### 6. Run the Application

In the VS Code integrated terminal, execute:

```bash
streamlit run app.py
```

Streamlit will start the local web server and provide a URL, usually:

```text
http://localhost:8501
```

Open this URL in your browser to access the application.

## 📊 How to Use

1. Export a WhatsApp conversation using WhatsApp's **Export Chat** option.
2. Select **Without Media** for a text-based export.
3. Open the WhatsApp Chat Analyzer application.
4. Upload the exported `.txt` file using the sidebar.
5. Select **Overall** to analyze the complete conversation or choose an individual participant.
6. Click **Show Analysis** to view the statistics and visualizations.

## 📝 Note

- The application works with exported WhatsApp text conversations (`.txt` format).
- Chat preprocessing depends on the timestamp and message format of the exported file.
- Media files themselves are not analyzed; the application identifies media-sharing placeholders in the exported text.
- The project processes uploaded chat data locally through the running application.

## 👨‍💻 Author

**Bhumik Singh Dhami**

B.Tech Computer Science and Engineering

GitHub: [Your GitHub Profile](https://github.com/)

---

⭐ If you find this project useful, consider giving it a star!
