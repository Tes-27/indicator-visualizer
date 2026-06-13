# 📈 Indicator Visualizer

เครื่องมือสอน technical indicator สำหรับนักลงทุนมือใหม่ — อธิบายที่มา หลักการ การคำนวณทีละขั้น
พร้อมกราฟ candlestick แบบ interactive และวิดีโออธิบาย (สไตล์ 3Blue1Brown ทำด้วย Manim)

รองรับ 5 indicator: **SMA · EMA · EMA Crossover · RSI · MACD**

## โครงสร้างโปรเจกต์

```
indicator-app/
├── public/                     # ← Firebase Hosting เสิร์ฟโฟลเดอร์นี้
│   ├── index.html              # หน้าเว็บหลัก (เปิดได้ตรงๆ ในเบราว์เซอร์)
│   └── indicator-videos/       # วิดีโอ Manim 5 ไฟล์ (.mp4)
├── manim/                      # ซอร์ส Manim (สร้างวิดีโอใหม่ได้)
│   ├── sma.py ema.py cross.py rsi.py macd.py
│   ├── indikit.py              # helper ร่วม (calc + วาด)
│   └── theme_v2.py             # ธีมสี 3Blue1Brown
├── firebase.json               # ตั้งค่า Firebase Hosting
├── .firebaserc                 # ใส่ project id ตรงนี้
└── .gitignore
```

## เปิดดูแบบ local

```bash
cd public && python3 -m http.server 8123
# เปิด http://localhost:8123
```
(เปิดผ่าน server เพราะวิดีโอ/ฟอนต์ต้องโหลดแบบ http ไม่ใช่ file://)

## Deploy ขึ้น Firebase Hosting

```bash
# 1) ติดตั้ง Firebase CLI (ครั้งเดียว)
npm install -g firebase-tools

# 2) ล็อกอิน (เปิดเบราว์เซอร์)
firebase login

# 3) ผูกกับ Firebase project ของคุณ
firebase use --add          # เลือก project แล้วตั้ง alias เป็น default
#   หรือแก้ "default" ใน .firebaserc ให้เป็น project id เอง

# 4) deploy
firebase deploy --only hosting
```
เสร็จแล้วจะได้ URL `https://<project-id>.web.app`

## สร้างวิดีโอใหม่ (ถ้าแก้สคริปต์ Manim)

```bash
cd manim
python3 -m manim -qh sma.py SMAExplainer      # render 1080p60
# คัดลอกผลไป public:
cp media/videos/sma/1080p60/SMAExplainer.mp4 ../public/indicator-videos/sma.mp4
```
(ตัวอื่น: ema.py/EMAExplainer · cross.py/CrossExplainer · rsi.py/RSIExplainer · macd.py/MACDExplainer)

## หมายเหตุ

- ฟอนต์ไทย **Sarabun** โหลดจาก Google Fonts (ต้องมีเน็ต) — เว็บที่ deploy แล้วออนไลน์อยู่แล้วจึงไม่มีปัญหา
- ข้อมูลราคาในกราฟเป็นข้อมูลสุ่มในตัว (random walk) ไม่ได้ต่อ API จริง
