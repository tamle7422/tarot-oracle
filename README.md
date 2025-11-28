# Tarot Oracle AI ✨  
**A full-stack Tarot card predictor powered by Machine Learning, Django, Node.js + Redis**

Ask any question or type any feeling — the Oracle instantly draws the perfect card from the 78 Major & Minor Arcana.

Live example:  
“feeling trapped, powerless, anxiety” → **Eight of Swords**  
“new love, soulmate, butterflies” → **The Lovers** or **Two of Cups**  
“money, legacy, family wealth” → **Ten of Pentacles**

https://github.com/yourname/tarot-oracle-ai/assets/123456789/awesome-screenshot.png

### Features
- Real-time predictions via Node.js backend
- All readings saved with timestamp in Redis
- History page with instant loading
- Works 100% offline/local

### Tech Stack
- **Frontend**: Django 5 + Bootstrap 5 + custom tarot-themed CSS
- **Backend**: Node.js (Express) + Python ML subprocess
- **Model**: Scikit-learn (LogisticRegression + TF-IDF) – 78+ classes
- **Storage**: Redis (fast in-memory history)
- **No database migrations needed** – pure simplicity

### How to Run (3 terminals)

```bash
# 1. Start Redis (keep running)
redis-server
# Windows: just double-click redis-server.exe

# 2. Backend + ML (Node.js)
cd backend
npm install
pip install -r requirements.txt
python train_model.py          # ← run once (or when you update train_data.csv)
npm start                      # → http://localhost:5000

# 3. Frontend (Django)
cd ../frontend
pip install django requests
python manage.py migrate
python manage.py runserver     # → http://localhost:8000


tarot-oracle-ai/
├── backend/
│   ├── train_data.csv           # ← your 78+ cards (thousands of rows OK)
│   ├── train_model.py
│   ├── predict.py
│   ├── server.js
│   └── model/                    # auto-created after training
├── frontend/
│   ├── manage.py
│   └── predictor/templates/predictor/  # beautiful dark theme
└── README.md


card,text
Eight of Swords,feeling trapped powerless victim mentality anxiety no escape
The Lovers,new love soulmate twin flame deep connection
Ten of Pentacles,inheritance family money legacy wealth retirement

cd backend
python train_model.py