# README — FLUXAI_V1/Readme/README.md

**المسار:** `FLUXAI_V1/Readme/README.md`  
**النوع:** `.md`

## الهدف العام
مستند Markdown.

## محتويات
```markdown
# FLUXAI_V1 - دليل التشغيل السريع

> هذا المستند يختصر طريقة تشغيل المشروع على ويندوز باستخدام **بيئة خارجية** (C:\\venvs\\flux) وسكربتات جاهزة بالنقر المزدوج.

## ماذا سأستخدم؟
- **Start.bat** - يشغّل الـAPI والـUI تلقائيًا ويفتح المتصفح.
- **Stop.bat** - يوقّف الخدمات (API/UI).
- **Test.bat** - يشغّل كل الاختبارات.
- **scripts/flux.ps1** - المشغّل الرئيسي (للاستخدام المتقدم).
- **scripts/start_core.ps1** - منسّق الإقلاع (يستخدم منافذ ثابتة).
- **scripts/stop.ps1** - يوقف أي عملية ماسكة المنافذ.

> المنافذ الثابتة الافتراضية: **API = 8020** ، **UI = 8502**.

## المتطلبات
- Windows 10/11
- Python 3.11+ (ننصح 3.13) مع أمر: `python -m venv`
- بيئة خارجية في: `C:\\venvs\\flux` (متغير اختياري: `VENV_FLUX`)
- تثبيت الاعتمادات يتم تلقائيًا من خلال `scripts/flux.ps1` عند أول تشغيل.

## التشغيل اليومي (أبسط طريقة)
1. انقر مزدوجًا على **Start.bat**.
2. ستُفتح نافذتان (API & UI) مصغّرتان، وسيفتح المتصفح على:
 - Streamlit: `http://127.0.0.1:8502`
 - FastAPI Docs: `http://127.0.0.1:8020/docs`
3. للإيقاف: انقر مزدوجًا على **Stop.bat**.

## الاختبارات
- انقر مزدوجًا على **Test.bat** لتشغيل جميع اختبارات `pytest` داخل البيئة الخارجية.

## تغيـير المنافذ (اختياري)
- عدّل القيم داخل `scripts/start_core.ps1`:
 ```powershell
 $apiPort = 8020
 $uiPort = 8502
 ```
- أو شغّل يدويًا:
 ```powershell
 powershell -ExecutionPolicy Bypass -File .\scripts\flux.ps1 all -apiPort 8030 -uiPort 8530
 ```

## ضبط عنوان الـAPI للواجهة (اختياري)
اجعل Streamlit يوجّه الطلبات دائمًا لمنفذ الـAPI (8020):
```powershell
[Environment]::SetEnvironmentVariable("EXTRACT_API_URL","http://127.0.0.1:8020","User")
```

## استكشاف الأخطاء الشائعة
- **المنفذ مشغول (WinError 10048)**: استخدم **Stop.bat**، أو غيّر الأرقام كما أعلاه.
- **UI فاتح تبويبين؟**: تم ضبط Streamlit للعمل بوضع headless وفتح تبويب واحد فقط من `start_core.ps1`.
- **لم يتم العثور على البيئة**: تأكد من وجود `C:\\venvs\\flux\\Scripts\\python.exe` أو حدّد `VENV_FLUX`.

---

للمزيد من التفاصيل عن كل سكربت، راجع **scripts/SCRIPTS_GUIDE.med** أو جدول **s
```