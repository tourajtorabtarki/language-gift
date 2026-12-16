# بسته‌های زبان / Language packs

استاندارد بستهٔ زبان تینا — «هلو بپر تو گلو»: دانلود ← ترجمه ← وارد کردن.
Tina Language Pack Standard: download → translate → import.

## فایل‌ها / Files

- `fa.json` — فارسی (RTL)، بازبینی‌شده
- `en.json` — English (LTR), reference language
- `template.json` — قالب خالی برای زبان تازه / blank template for a new language
- `manifest.json` — فهرست بسته‌ها و سیاست / pack list and policy
- `pack-tools.js` — بررسی، ادغام با بازگشت به انگلیسی، قالب خالی / validate, merge with English fallback, blank template
- `packs.js` — ساخته‌شده با `tools/build-locales.py`؛ دستی ویرایش نکن / generated; do not edit by hand

## زبان تازه بساز / Make a new language

۱. `template.json` را دانلود کن یا در ویرایشگر برنامه ترجمه کن.
۲. `meta.code` (مثل `tr`)، `meta.name` و `meta.dir` (`rtl`/`ltr`) را پر کن.
۳. جمله‌ها را ترجمه کن؛ کلید خالی انگلیسی می‌ماند.
۴. جمله‌های ایمنی (`safety`) فقط پس از بازبینی نفر دوم؛ آن وقت `meta.safetyReviewed: true`.
۵. فایل را وارد برنامه کن و پیش‌نمایش بگیر؛ بعد برای همه در همین پوشه پیشنهاد بده (Pull Request)، نام فایل کد زبان باشد مثل `tr.json`.

1. Download `template.json` or translate in the app editor.
2. Fill `meta.code` (like `tr`), `meta.name`, and `meta.dir` (`rtl`/`ltr`).
3. Translate the sentences; blank keys stay English.
4. Safety sentences only after second-person review; then set `meta.safetyReviewed: true`.
5. Import the file into the app and preview; then propose it for everyone in this folder (Pull Request), named by language code like `tr.json`.

رمز و کلید هرگز در بستهٔ زبان نوشته نمی‌شود.
Passwords and keys are never written in a language pack.
