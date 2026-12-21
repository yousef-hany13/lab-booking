# دليل تشغيل مشروع Lab Booking

## قبل ما تبدأ

المشروع Flask + PostgreSQL. محتاج Git و Docker Desktop (ولازم يكون مفتوح). أوامر الخطوات من 1 لـ 7 تنفع في PowerShell أو Git Bash.

```bash
git --version
docker --version
docker compose version
```

## تنبيه مهم

ملف app/app.py اللي في الريبو نسخة قديمة: بيدور على جدول equipment، والـ schema الحالي فيه resources، فالصفحة الرئيسية بتطلع error 500. النسخة الصح موجودة جوه lab-booking-1.0.tar. عشان كده متستخدمش docker/run-stage2.sh ولا up --build قبل الخطوة 4.

## 1) نزّل المشروع

```bash
git clone https://github.com/yousef-hany13/lab-booking
cd lab-booking
```

## 2) اعمل ملف الإعدادات

افتح .env وغيّر القيم التلاتة: DB_PASSWORD و ADMIN_PASSWORD و SECRET_KEY. استخدم حروف وأرقام بس.

```bash
cp .env.example .env
notepad .env
```

## 3) حمّل الـ image الجاهزة

```bash
docker load -i lab-booking-1.0.tar
```

## 4) صلّح كود الريبو من الـ image

الأمر ده بيستبدل محتوى فولدر app بالنسخة الصح. لو عندك تعديلات فيه خد منها نسخة الأول.

```bash
docker create --name tmp lab-booking:1.0
docker cp tmp:/app/. ./app/
docker rm tmp
```

## 5) شغّل المشروع

لو شغّلت المشروع قبل كده، شوف خطوة "لو فيه داتا قديمة" تحت.

```bash
docker compose up -d --no-build
```

## 6) اتأكد إنه شغال

المفروض db و web يكونوا Up، والـ health يرد ok. بعدها افتح http://localhost:8080

```bash
docker compose ps
curl.exe http://localhost:8080/health
```

## 7) جرّب التطبيق

ادخل بيوزر admin والباسورد اللي كتبته في ADMIN_PASSWORD. للطالب: اعمل Register، سجّل دخول، واحجز. لو حجزت نفس المكان والميعاد تاني هيرفض.

## أوامر يومية

```bash
docker compose logs -f web
docker compose stop
docker compose start
docker compose down
```

## لو فيه داتا قديمة

الأوامر دي بتمسح الحجوزات والحسابات كلها. استخدمها بس لو الداتا مش مهمة. أول سطر ممكن يقول إن الكونتينر مش موجود، وده عادي.

```bash
docker rm -f web db
docker compose down -v
docker compose up -d --no-build
```

## مشاكل شائعة

Port 8080 مشغول: اقفل البرنامج اللي مستخدمه. باسورد غلط بعد تغييره: الداتابيز القديمة لسه محتفظة بالقديم (شوف الخطوة اللي فاتت). أي error تاني: شوف الـ logs.

```bash
docker compose logs db
docker compose logs web
```

## طريقة VM (1): الداتابيز

بديل لـ Docker على Ubuntu أو Kali. نفّذ من جوه فولدر lab-booking، وغيّر YourDbPass.

```bash
sudo apt update
sudo apt install -y nginx postgresql python3-venv
sudo systemctl enable --now postgresql nginx
sudo -u postgres psql -c "CREATE USER appuser WITH PASSWORD 'YourDbPass';"
sudo -u postgres psql -c "CREATE DATABASE appdb OWNER appuser;"
PGPASSWORD=YourDbPass psql -h localhost -U appuser -d appdb -f db/schema.sql
```

## طريقة VM (2): الكود

لو عملت الخطوة 4 ونقلت نفس الفولدر، تخطّى أول 3 أوامر.

```bash
mkdir -p /tmp/img
tar -xf lab-booking-1.0.tar -C /tmp/img
tar -xf /tmp/img/blobs/sha256/cd7e919aa17b* app
python3 -m venv app/venv
app/venv/bin/pip install -r app/requirements.txt
```

## طريقة VM (3): الخدمة و Nginx

غيّر القيم التلاتة في أول 3 أسطر. لو Apache شغال على port 80 وقّفه: sudo systemctl disable --now apache2. بعدها افتح http://<VM-IP>

```bash
DBP=YourDbPass
ADP=YourAdminPass
KEY=YourLongRandomKey
sed -e "s|/home/kali/project|$PWD|g" -e "s|^User=kali|User=$USER|" -e "s|^Environment=DB_PASSWORD=.*|Environment=DB_PASSWORD=$DBP\nEnvironment=ADMIN_PASSWORD=$ADP\nEnvironment=SECRET_KEY=$KEY|" vm/app.service | sudo tee /etc/systemd/system/app.service >/dev/null
sudo systemctl daemon-reload
sudo systemctl enable --now app
sudo cp vm/nginx-app.conf /etc/nginx/sites-available/app
sudo rm -f /etc/nginx/sites-enabled/default
sudo ln -sf /etc/nginx/sites-available/app /etc/nginx/sites-enabled/app
sudo nginx -t && sudo systemctl reload nginx
```

## ملاحظات للفريق

ارفعوا النسخة الصح من فولدر app على GitHub. ملف docs/vm-setup.md فيه باسوردات و SECRET_KEY مكشوفين، فغيّروهم. فولدرات k8s و hybrid المذكورة في README مش موجودة في الريبو.

