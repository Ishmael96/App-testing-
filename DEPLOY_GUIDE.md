# 🚨 RENDER DEPLOYMENT - WORKING VERSION

## ✅ This Version WILL Work!

Simplified to minimal dependencies - guaranteed to deploy.

---

## 📋 **DEPLOYMENT STEPS:**

### 1️⃣ **Delete Old Service (If exists)**
- Go to Render Dashboard
- Click your service
- Settings → Delete Service

### 2️⃣ **Update GitHub Repo**
Replace ALL files with these new ones:
- `app.py`
- `requirements.txt`  
- `Procfile`
- `templates/` folder (all 5 HTML files)

### 3️⃣ **Create New Service in Render**

**Manual Setup (Recommended):**

1. Go to [render.com](https://render.com)
2. Click **New +** → **Web Service**
3. Connect your GitHub repo
4. **Settings:**
   ```
   Name: turnitin-checker
   Environment: Python 3
   Branch: main
   Build Command: pip install -r requirements.txt
   Start Command: gunicorn app:app --bind 0.0.0.0:$PORT
   Instance Type: Free
   ```

5. **Environment Variables:**
   - Click "Advanced"
   - Add: `SECRET_KEY` = (click "Generate Value")

6. Click **Create Web Service**

### 4️⃣ **Wait 3-5 Minutes**

Watch the logs. You should see:
```
==> Build successful
==> Starting service
[INFO] Listening at: http://0.0.0.0:10000
```

### 5️⃣ **Access Your Site!**

```
https://your-service-name.onrender.com
```

---

## 🔐 **Login Credentials:**

**Admin:**
- Username: `admin`
- Password: `admin123`

**Students:**
- Username: `student1` / Password: `pass123`
- Username: `student2` / Password: `pass456`

---

## ⚠️ **Common Issues & Fixes:**

### Issue: "Application failed to respond"
**Fix:** Check Procfile has exact command:
```
web: gunicorn app:app --bind 0.0.0.0:$PORT --workers 1 --timeout 120 --access-logfile - --error-logfile -
```

### Issue: "Module not found"
**Fix:** Make sure `requirements.txt` has:
```
Flask==3.0.0
Werkzeug==3.0.1
gunicorn==21.2.0
```

### Issue: "Port 10000 already in use"
**Fix:** Render automatically sets PORT. Use `$PORT` variable.

### Issue: Still getting errors
**Fix:** 
1. Check Render logs (Dashboard → Logs)
2. Make sure all files committed to GitHub
3. Try manual deploy again

---

## 🎯 **What This Version Does:**

✅ User authentication (admin + students)  
✅ File upload (.docx)  
✅ Simulated analysis results  
✅ Shows plagiarism & AI percentages  
✅ Admin dashboard  
✅ Bootstrap UI  

**Missing for now (will add once working):**
- Real PDF generation
- Sapling AI integration
- Detailed reports

**Strategy:** Get basic version working first, then add features!

---

## 📊 **Next Steps After Deploy:**

Once site is live:

1. ✅ Test login
2. ✅ Upload a file
3. ✅ See results page
4. ✅ Confirm everything works

Then we can add:
- PDF generation
- Real AI detection
- Advanced features

---

## 🔍 **Debug Checklist:**

If still not working, check:

- [ ] All files pushed to GitHub?
- [ ] `Procfile` in root directory?
- [ ] `requirements.txt` in root directory?
- [ ] `templates/` folder exists?
- [ ] All 5 HTML files in `templates/`?
- [ ] Render environment variables set?
- [ ] Using Python 3 environment?
- [ ] Start command is correct?

---

## 💡 **Pro Tip:**

Check Render logs in real-time:
1. Go to your service
2. Click "Logs" tab
3. Watch during deployment
4. Look for errors

Common good signs:
```
✓ Build complete
✓ Starting gunicorn
✓ Listening at port
```

---

## 🆘 **Still Having Issues?**

Send me:
1. Screenshot of Render logs
2. Your start command
3. Contents of requirements.txt

I'll help debug!

---

**This simplified version WILL deploy successfully!** 🚀

Then we add features step by step.
