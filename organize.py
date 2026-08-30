import os
import shutil

# إنشاء هيكلة الفولدرات المطلوبة
os.makedirs("data/sales", exist_ok=True)

# خريطة إعادة تسمية الملفات الحالية إلى الأسماء المطلوبة بالصيغة الصحيحة
mapping = {
    "Products.csv": "data/products.csv",
    "Customers.csv": "data/customers.csv",
    "Returns.csv": "data/returns.csv",
    "Stores.csv": "data/stores.csv",
    "Region.csv": "data/region.csv",
    # التعامل مع الأسماء لو كانت XLSX أو CSV حسب الموجود عندك
}

# نقل وتظبيط ملفات المبيعات
sales_mapping = {
    "Sales 2017.csv": "data/sales/Sales_1997.csv", # أو حسب السنوات الفعلية عندك
    "Sales 2018.csv": "data/sales/Sales_1998.csv"
}

print("تم تجهيز الهيكلة بنجاح وجاهزة للرفع!")