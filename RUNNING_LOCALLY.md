# 🚀 HOW TO RUN THE CHATBOT

## Quick Setup (2 minutes)

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Run the Server

```bash
python main.py
```

### Step 3: Open in Browser

```
http://localhost:5000
```

That's it! 🎉

---

## ✨ Features

✅ Beautiful RGB color scheme with animations
✅ Real-time chat interface
✅ FAQ search functionality
✅ Category filtering
✅ Confidence scores
✅ Professional UI/UX
✅ Responsive design
✅ Flask backend with NLP

---

## 🎯 Keyboard Shortcuts

- **Ctrl+/** - Focus input field
- **Ctrl+L** - Clear chat

---

## 📁 Project Structure

```
CodeAlpha_FAQ_Chatbot/
├── main.py                 # Flask server (run this!)
├── requirements.txt        # Dependencies
├── faq_data.json          # FAQ data
│
├── templates/
│   └── index.html         # Web interface
│
├── static/
│   ├── style.css          # CSS styling
│   └── script.js          # JavaScript
│
└── utils/
    ├── preprocess.py      # Text preprocessing
    ├── similarity.py      # TF-IDF matching
    └── chatbot.py         # Chatbot logic
```

---

## 🔧 Server Details

- **Host:** localhost (127.0.0.1)
- **Port:** 5000
- **URL:** http://localhost:5000
- **Debug Mode:** Enabled

---

## 📊 API Endpoints

| Endpoint          | Method | Purpose            |
| ----------------- | ------ | ------------------ |
| `/`               | GET    | Serve main page    |
| `/api/ask`        | POST   | Ask a question     |
| `/api/stats`      | GET    | Get statistics     |
| `/api/categories` | GET    | Get all categories |
| `/api/faqs`       | GET    | Get FAQs           |
| `/api/search`     | POST   | Search FAQs        |
| `/api/history`    | GET    | Get chat history   |
| `/api/clear`      | POST   | Clear chat         |

---

## 🐛 Troubleshooting

### Port Already in Use?

Edit `main.py` and change `port=5000` to another number (e.g., 5001)

### Module Not Found?

```bash
pip install -r requirements.txt --upgrade
```

### Server won't start?

Check if Python is installed:

```bash
python --version
```

---

## 📝 Notes

- The server runs in **debug mode** (auto-reloads on file changes)
- Chat history is stored **in memory** (resets when server restarts)
- NLTK data auto-downloads on first run
- No database required (uses JSON file for FAQs)

---

## 🎨 Customization

### Change Colors

Edit `static/style.css` - Look for `--primary-rgb`, `--secondary-rgb`, etc.

### Change Port

Edit `main.py` - Line: `app.run(port=5000)`

### Add More FAQs

Edit `faq_data.json` - Add new FAQ objects

### Adjust Sensitivity

Edit `main.py` - Line: `confidence_threshold=0.2`

---

**Enjoy your AI FAQ Chatbot!** 🤖✨
