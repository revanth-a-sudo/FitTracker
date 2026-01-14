# 🚀 How to Run FitTracker

## Quick Start (2 Steps)

### Step 1: Start the Backend Server

Open a terminal in the project directory and run:

```bash
cd d:\gym_smart_assistance\backend
python app.py
```

You should see:
```
🏋️ Gym Smart Assistant Backend Starting...
📍 API running on http://localhost:5000
🔥 Database initialized at: [path]
```

**Keep this terminal window open!** The backend must be running for login/register to work.

### Step 2: Open the Frontend

Open your browser and navigate to:
```
file:///d:/gym_smart_assistance/frontend/index.html
```

Or simply double-click `index.html` in the `frontend` folder.

## ✅ You're Ready!

Now you can:
1. Click "Get Started" on the landing page
2. Create an account or sign in
3. Start tracking your fitness journey!

## 🔧 Troubleshooting

### "Failed to fetch" or "Connection refused" errors

**Problem**: The backend server is not running.

**Solution**: 
1. Open a terminal
2. Navigate to `d:\gym_smart_assistance\backend`
3. Run `python app.py`
4. Keep the terminal open
5. Refresh your browser

### Backend won't start

**Problem**: Missing Python packages.

**Solution**:
```bash
cd d:\gym_smart_assistance\backend
pip install -r requirements.txt
python app.py
```

### Port 5000 already in use

**Problem**: Another application is using port 5000.

**Solution**:
1. Stop the other application, OR
2. Edit `backend/app.py` line 536 to use a different port (e.g., 5001)
3. Update `frontend/js/app.js` line 2 to match the new port

## 📝 Normal Workflow

Every time you want to use FitTracker:

1. **Start Backend**: `python backend/app.py`
2. **Open Frontend**: Open `frontend/index.html` in browser
3. **Use the App**: Login and track your fitness!
4. **When Done**: Close browser, press Ctrl+C in terminal to stop backend

## 🎯 First Time Setup

If this is your first time running FitTracker:

1. Install Python dependencies:
   ```bash
   cd backend
   pip install flask flask-cors werkzeug
   ```

2. The database will be created automatically when you first run the backend

3. Create your account through the web interface

## 💡 Tips

- **Keep Backend Running**: Don't close the terminal with the backend server
- **Check Console**: If something doesn't work, check the browser console (F12) for errors
- **Backend Logs**: The terminal running the backend will show all API requests

---

**That's it!** Enjoy using FitTracker! 💪
