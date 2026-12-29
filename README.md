# MaharaTech software testing — test plan and Selenium flow

## English

**Course:** MaharaTech: Introduction to Software Testing Concepts & Techniques, ISTQB Foundation Level, and Test Automation Guidelines with Selenium and TestNG (certificates 28–29 December 2026).

**What was built:** A test plan for a three-step checkout (scope, risks, five test cases with expected results, entry/exit criteria, defect template) and a Selenium unittest suite that automates the three highest-risk cases.

**How to run it:**
```bash
pip install -r requirements.txt, set BASE_URL to a running environment, then python3 -m unittest tests.test_checkout_flow -v. Without BASE_URL the tests skip so CI stays green.
```

**What was tested:** The suite runs and skips cleanly without a browser (3 skipped); with BASE_URL set it drives Chrome through TC-01 to TC-03.

## العربية

**الكورس:** مهارة-تك: مقدمة لمفاهيم وتقنيات اختبار البرمجيات، ISTQB Foundation Level، وTest Automation Guidelines with Selenium and TestNG (شهادات ٢٨–٢٩ ديسمبر ٢٠٢٦).

**اللي اتبني:** خطة اختبار لمسار شراء من ثلاث خطوات (النطاق، المخاطر، خمس حالات بنتايج متوقعة، شروط الدخول والخروج، قالب تقرير عيب) مع مجموعة Selenium بلغة unittest تؤتمت أخطر ثلاث حالات.

**طريقة التشغيل:**
```bash
ثبّت المتطلبات، اضبط BASE_URL على بيئة شغالة، وشغّل python3 -m unittest tests.test_checkout_flow -v. من غير BASE_URL الاختبارات بتتخطى عشان الـCI يفضل أخضر.
```

**اللي اتجرب:** المجموعة بتتخطى بنظافة من غير متصفح (٣ متخطاة)، ومع BASE_URL بتشغّل Chrome على TC-01 لـTC-03.
