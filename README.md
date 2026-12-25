# Retail Performance Dashboard — توثيق المشروع الكامل

**Summary (English):** A Power BI report on 1997–1998 retail transactions: 1.76M in sales and 1.05M profit (59.7% margin) across 270K transactions, with customer and product views. The data model, Power Query cleaning steps and DAX measures are documented below in Arabic. Note: the sales files are named `Sales 2017` / `Sales 2018`, but the transactions inside are dated 1997–1998.

| Home | Main figures |
|---|---|
| ![Home](screenshots/home.jpg) | ![Main figures](screenshots/main-figures.jpg) |


**البراند:** Rokaia Rezk | **نوع البيانات:** بيانات مبيعات تجزئة تاريخية (1997–1998) | **نوع التحليل:** وصفي (Descriptive Analysis)

---

## 1) ليه البيانات دي وليه التحليل الوصفي؟

البيانات تاريخية بالكامل (1997–1998) وغنية بالتفاصيل (منتجات، عملاء، مبيعات، مرتجعات، متاجر، مناطق). بما إنها بيانات ماضية بالكامل، الاختيار المنطقي كان **تحليل وصفي** يوضح "إيه اللي حصل فعلاً" بدل أي تنبؤ مستقبلي — وده معلن صراحة في نص صفحة الـ Home: *"A descriptive dashboard built on 1997–1998 retail transaction data — what already happened, not a forecast."*

## 2) البراند

بعد تفكير بين استخدام براند تجاري جاهز (زي Adidas) أو براند شخصي، تم اختيار بناء **براند شخصي (Rokaia Rezk)** بدل تقليد شركة موجودة — ده انعكس في اللوجو، اسم التقرير "Retail Performance Dashboard"، وهوية الألوان الموحدة عبر كل الصفحات.

---

## 3) تنظيف البيانات (Power Query) — ملخص لكل جدول

**Products:**
- إزالة القيم الفارغة (Nulls) في أعمدة low_fat وrecyclable
- تحويل product_sku لنوع Text
- تحويل product_cost وproduct_retail_price لـ Decimal Number
- إزالة المسافات الزائدة (Trim) من product_name وproduct_brand

**Customers:**
- توحيد صيغ التاريخ في acct_open_date وbirthdate
- تنظيف عمود customer_postal_code من نصوص زايدة
- تحويل الأكواد المختصرة لكلمات كاملة: M/F → Male/Female، Y/N → Yes/No، S/M → Single/Married
- عمود شرطي (Conditional Column) جديد لتصنيف income_sort بناءً على yearly_income
- إزالة الصفوف المكررة

**Returns:**
- تحويل return_date لنوع Date، وquantity لـ Whole Number
- إزالة التكرارات

**Sales:**
- دمج ملفات CSV سنوية متعددة عن طريق Append Queries في جدول Fact_Sales واحد
- تنظيف التواريخ والمعرّفات (IDs) والكميات

**العلاقات (Star/Snowflake Schema):**
- `Fact_Sales[product_id] → Dim_Products[product_id]`
- `Fact_Sales[customer_id] → Dim_Customers[customer_id]`
- `Fact_Sales[store_id] → Dim_Stores[store_id]`
- `Dim_Stores[region_id] → Dim_Region[region_id]` (علاقة Snowflake إضافية)
- كل العلاقات One-to-Many

**أول Measure أساسي:**
```
Total Sales = SUMX(Fact_Sales, Fact_Sales[quantity] * RELATED(Dim_Products[product_retail_price]))
```

---

## 4) بناء وتطوير الداش بورد في Power BI

### إصلاحات الداتا موديل
- **جدول تقويم مخصص (Calendar Table)** عبر `CALENDAR(MIN(Sales[transaction_date]), MAX(Sales[transaction_date]))`، مربوط بـ `Sales[transaction_date]` باتجاه Single، عشان يبقى مصدر موحّد لكل السلايزرز والشارتات الزمنية.
- **تشخيص وحل مشكلة قياس Total Customers:** كان بيتحسب من جدول Customer مباشرة (`DISTINCTCOUNT(Customer[customer_id])`) فمكنش بيستجيب لفلتر التاريخ خالص. تم تصحيحه لـ `DISTINCTCOUNT(Sales[customer_id])` عشان يتفلتر صح مع أي تاريخ مختار.
- **تشخيص مشكلة انتشار الفلتر (Filter Propagation):** خريطة "Returns by Region" كانت بتستجيب لفلتر المنطقة بس مش لفلتر البراند، رغم إن كل الإعدادات ظاهريًا صح. السبب الحقيقي: العلاقة بين Returns وStores كانت باتجاه واحد بس، فالفلتر من Products→Returns مكنش بيوصل لجدول Stores. الحل: تفعيل Cross-filter direction = Both على علاقة Returns↔Stores تحديدًا (بدون المساس بعلاقة Sales↔Stores، تجنبًا لأي تعارض في المسارات).

### الخريطة التفاعلية الحقيقية
الخريطة كانت أول مرة معتمدة على أسماء مناطق بيع داخلية (زي "North West") مش أماكن جغرافية حقيقية، فكانت بتفشل في الـ Geocoding. تم التحول لاستخدام بيانات جغرافية حقيقية من جدول Stores (المدينة، الولاية، الدولة) مع تحديد Data Category الصحيح لكل عمود (City / State or Province / Country)، فبقت الخريطة تشتغل وترسم فعليًا وتتفاعل مع كل الفلاتر والشارتات التانية في الصفحة.

### تصميم الهوية البصرية
- **ثيم مخصص (Rokaia Pro Lavender Dashboard Theme):** لوحة ألوان بنفسجي/لافندر موحدة (#7B68EE، #4A3B5C، #F4F2F7)، مطبقة على كل الفيجوال (كروت، شارتات، سلايزرز) عبر ملف Theme JSON قابل لإعادة الاستخدام.
- **كروت KPI بلا حدود:** تصميم "flat" حديث — بدون خلفية أو بوردر أو ظل، الرقم بارز وكبير، العنوان صغير هادي فوقه.
- **Sidebar للتنقل** ثابت في كل الصفحات، فيه أزرار Page Navigation لكل صفحة (Home، Main Figures & Financials، Customer Insights، Product & Brand Insights).
- **شريط علوي لكل صفحة** يحمل اسم الصفحة + سلايزرز خاصة بموضوعها.
- **تصميم متجاوب للموبايل (Mobile Layout)** مصمم بشكل منفصل لكل صفحة، مبني على ترتيب أولوية العناصر (الأهم فوق).

### صفحات الداش بورد
1. **Home:** صفحة هبوط بالبراند، وصف مختصر لطبيعة البيانات ونوع التحليل، أزرار تنقل.
2. **Main Figures & Financials:** Total Profit، Total Cost، Profit Margin، Total Sales، Total Transactions — Sales by Top Brands (Donut)، Total Sales by Region (Bar)، Sales Trend by Month (Line).
3. **Customer Insights:** Avg Total Children، Member Cards %، Avg Yearly Income، Total Customers — Marital Status (Donut)، Elite Customers Analysis (Bar)، Sales by Education (Bar)، Customer Acquisition Over Time (Area).
4. **Product & Brand Insights:** Total Products، Total Quantity Sold، Total Returned Quantity، Return Rate % — Product Performance Matrix، Top Brands by Returns (Bar)، Returns by Region (خريطة تفاعلية حقيقية).

---

## 📸 معاينة الداشبورد (Screenshots / Preview)

*صور مصغّرة من  صفحات الداشبورد
| Home | Main Figures & Financials |
|---|---|
| ![Home Page](screenshots/home.jpg) | ![Main Figures](screenshots/main-figures.jpg) |

| Customer Insights | Product & Brand Insights |
|---|---|
| ![Customer Insights](screenshots/customer-insights.jpg) | ![Product & Brand Insights](screenshots/product-brand.jpg) |


---

## 5) أهم التحديات التقنية اللي اتحلت

| التحدي | السبب الجذري | الحل |
|---|---|---|
| شارت اتجاه العملاء الزمني ثابت (Flat) | القياس بيتحسب من جدول منفصل عن جدول التاريخ | بناء Calendar Table + تصحيح مصدر الـ Measure |
| Scatter Chart غير مفيد | محور X ثنائي القيمة (Yes/No) | تحويله لـ Bar Chart ذو معنى فعلي |
| خريطة بيضاء بالكامل | أسماء مناطق داخلية غير معروفة جغرافيًا | استخدام بيانات جغرافية حقيقية (مدينة/ولاية/دولة) |
| الخريطة لا تستجيب لفلتر البراند | علاقة Returns↔Stores باتجاه واحد فقط | تفعيل Both-direction على هذه العلاقة تحديدًا |

---

## 6) الأدوات المستخدمة
Power Query (M) · Power BI Desktop (DAX, Data Modeling, Report Design) · Bing Maps Geocoding · Custom JSON Theme Design

---

## 🚀 إزاي تشغل المشروع؟

1. حمّلي ملف Power BI **`Rokaa.pbix`** وافتحيه.
2. تأكدي من وجود ملفات البيانات داخل فولدر **`/data`** وإن الهيكلة سليمة (نفس أسماء وترتيب الملفات المستخدمة وقت البناء).
3. استمتعي باستكشاف التقرير ورؤى الأداء!

---

*مبني بالكامل يدويًا، بحث وتشخيص وحل لكل مشكلة تقنية واجهت المشروع، من التنظيف الأولي لحد التصميم النهائي.*
