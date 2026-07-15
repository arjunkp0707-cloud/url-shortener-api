📌 URL Shortener API (Python)

A simple URL shortener built using Python that converts long URLs into short, shareable links and redirects users.

🚀 Features
🔗 Shorten long URLs
🔁 Redirect to original URL
⚡ Lightweight and fast
🐍 Pure Python implementation
📂 Project Structure
url-shortener-api/
│── app.py        # Main application
│── urls.py       # URL logic (if exists)
│── utils.py      # Helper functions (optional)
│── data.json     # Storage (if used)
│── requirements.txt
│── README.md

(Adjust filenames if yours are slightly different)

⚙️ Installation
1. Clone the repository
git clone https://github.com/arjunkp0707-cloud/url-shortener-api.git
cd url-shortener-api
2. Create virtual environment (recommended)
python -m venv venv
venv\Scripts\activate   # Windows
3. Install dependencies
pip install -r requirements.txt

(If you don’t have requirements.txt, skip this)

▶️ Run the Project
python app.py
📡 API Usage
🔹 Shorten URL

POST /shorten

Request:
{
  "url": "https://example.com"
}
Response:
{
  "short_url": "http://localhost:5000/abc123"
}
🔹 Redirect

GET /<short_code>

➡️ Redirects to the original URL

🧪 Example

Input:

https://google.com

Output:

http://localhost:5000/xYz12
🗄️ Storage

Depending on your implementation:

JSON file (local storage)
Dictionary (in-memory)
SQLite (if used)
⚠️ Notes
Data may not persist if using in-memory storage
Ensure valid URLs before shortening
Port may vary (default: 5000)
👤 Author

Arjun KP
GitHub: https://github.com/arjunkp0707-cloud
