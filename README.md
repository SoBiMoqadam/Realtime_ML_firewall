# Real-Time ML Firewall (PoC)

این یک PoC از فایروال زمان-واقع مبتنی بر یادگیری ماشین است.  
شامل:
- یک listener ساده با NetfilterQueue و Scapy (`poc_fw.py`)
- یک مدل ML ساده (RandomForest) برای نمونه (`model.pkl`)
- اسکریپت‌های نمونه برای مسیردهی iptables
- Dockerfile و requirements.txt
- مستندات سریع برای اجرا

**هشدار:** این پروژه برای استفاده آزمایشی و آموزشی است. اجرای آن نیاز به دسترسی root و نصب بسته‌های سیستمی دارد (libnetfilter-queue-dev). از آن در محیط‌های production بدون بررسی کامل استفاده نکنید.
