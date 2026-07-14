📌 URL Shortener API

A simple and efficient URL shortener API built to convert long URLs into short, shareable links.

🚀 Features
🔗 Shorten long URLs
📥 Redirect to original URL
⚡ Fast and lightweight
🌐 REST API based
🧩 Easy to integrate
🛠️ Tech Stack
Backend: Node.js / Express (adjust if different)
Database: MongoDB (or your DB)
Hosting: (optional – add later)
📂 Project Structure
url-shortener-api/
│── controllers/
│── models/
│── routes/
│── config/
│── app.js
│── package.json
⚙️ Installation

Clone the repository:

git clone https://github.com/arjunkp0707-cloud/url-shortener-api.git
cd url-shortener-api

Install dependencies:

npm install
▶️ Run the Project
npm start

or (for development):

npm run dev
📡 API Endpoints
🔹 Shorten URL
POST /shorten

Request Body:

{
  "url": "https://example.com"
}

Response:

{
  "shortUrl": "http://localhost:5000/abc123"
}
🔹 Redirect
GET /:code

➡️ Redirects to original URL

🧪 Example

Input:

https://very-long-url-example.com/page

Output:

http://localhost:5000/xYz12
🔐 Environment Variables

Create a .env file:

PORT=5000
MONGO_URI=your_mongodb_connection
BASE_URL=http://localhost:5000
📦 Deployment

You can deploy on:

Render
Railway
Vercel (for serverless)
AWS / DigitalOcean
🤝 Contributing

Pull requests are welcome. For major changes, open an issue first.

📄 License

This project is licensed under the MIT License.

👤 Author
GitHub: arjunkp0707-cloud
