# -*- coding: utf-8 -*-
"""One page per product, in both languages.

Every fact here comes from the product's own repository README (package name,
version, release date, Android requirements, permissions, what it does) or from
the product itself. Nothing is invented: no client names, no user counts, no
revenue, no rankings. Where the repo says nothing, the field is empty and the
page simply does not show that block.

Screenshots are the real screens the product ships, copied from the repo's own
docs/screenshots folder, never a mock-up.
"""

PROJECTS = [
    {
        "slug": "marketscout",
        "name": "MarketScout",
        "kind": {"en": "Desktop · data collection", "ar": "سطح مكتب · جمع بيانات"},
        "platforms": [("", "Windows · macOS · Linux")],
        "package": "", "version": "", "released": "",
        "requires": "Python 3.10+ with PySide6, or a Windows build",
        "status": {"en": "Runs from the source folder. Ask Ahmed about a build.",
                   "ar": "بيشتغل من مجلد المصدر. اسأل أحمد عن نسخة جاهزة."},
        "problem": {
            "en": "Collecting business and place data from map and directory sources means opening each source, learning its export, and stitching the results together by hand before you can look at them.",
            "ar": "جمع بيانات الأعمال والأماكن من الخرائط والأدلة معناه تفتح كل مصدر، وتتعلم التصدير بتاعه، وتلزق النتايج بإيدك.",
        },
        "does": {
            "en": ["A source catalog of about 190 data sources; some work out of the box, the rest take your own API key, and a custom connector covers anything not listed.",
                   "Bulk collection by country into a local database, with a match preview before anything is collected.",
                   "Saved filters over the collected data.",
                   "An AI catalog of 39 providers for chat, embedding, image and voice, plus local keyless options such as Ollama and LM Studio.",
                   "Optional one-click AI analysis in the report, labelled with the model that wrote it.",
                   "Export to JSON, CSV, TXT, Excel and Word, plus a PDF summary report.",
                   "Keys stay local in a separate keys file, each bound to the address it was saved for.",
                   "Arabic and English interface."],
            "ar": ["كتالوج مصادر فيه حوالي 190 مصدر؛ بعضها بيشتغل على الطول، والباقي محتاج مفتاح API بتاعك.",
                   "جمع بالجملة حسب البلد في قاعدة بيانات محلية، مع معاينة للنتايج قبل الجمع.",
                   "فلاتر محفوظة على البيانات المجموعة.",
                   "كتالوج AI فيه 39 مزود للدردشة والتضمين والصور والصوت، مع خيارات محلية من غير مفتاح زي Ollama و LM Studio.",
                   "تحليل AI بضغطة واحدة في التقرير، موضح باسم الموديل اللي كتبه.",
                   "تصدير لـ JSON و CSV و TXT و Excel و Word، مع تقرير PDF ملخص.",
                   "المفاتيح تفضل محلية في ملف منفصل، وكل مفتاح مربوط بالعنوان اللي اتحفظ عليه.",
                   "واجهة عربي وإنجليزي."],
        },
        "audience": {
            "en": "People who need a usable list of businesses or places for a country or a keyword, and want the report in a file they can hand on.",
            "ar": "اللي محتاجين قائمة بأعمال أو أماكن لبلد أو لكلمة مفتاحية، وعايزين التقرير في ملف يقدروا يبعتوه.",
        },
        "permissions": {"en": [], "ar": []},
        "shots": [],
        "download": None,
        "link": "https://github.com/ahmedmokireldinonline/marketscout",
        "cta": {"en": "Ask about MarketScout", "ar": "اسأل عن MarketScout"},
    },
    {
        "slug": "printer-control",
        "name": "Printer Control",
        "kind": {"en": "Windows · print queue", "ar": "ويندوز · طابور الطباعة"},
        "platforms": [("", "Windows")],
        "package": "", "version": "", "released": "",
        "requires": "Windows, with the printer on USB or network",
        "status": {"en": "Built for a specific machine and printer. Ask Ahmed about it.",
                   "ar": "متبني لجهاز وطابعة محددين. اسأل أحمد عنه."},
        "problem": {
            "en": "Old print jobs pile up, nothing comes out, and then the whole backlog prints at once. Windows shows a spooler and a queue, not what is actually wrong.",
            "ar": "أوامر الطبع القديمة بتتكدس، ومفيش حاجة بتطلع، وبعدين الطابور كله بيطبع مرة واحدة.",
        },
        "does": {
            "en": ["Import documents to print, and preview them with page counts before they go.",
                   "Pause and resume the queue instead of stopping the whole spooler.",
                   "A job report: what was sent, what came out, and for a failed job the error and how to fix it.",
                   "Auto-detect the printer when the cable is plugged in.",
                   "Plain-word diagnosis, including saying outright when the cable is the thing that needs replacing.",
                   "A Windows Update troubleshooter for machines where updates keep failing.",
                   "Stamp a document with text or an image before printing (PDF, images and text files).",
                   "Arabic and English interface; every fix that changes a system setting asks first."],
            "ar": ["استيراد ملفات للطبع، ومعاينتها بعدد الصفحات قبل ما تطلع.",
                   "إيقاف واستكمال الطابور بدل ما توقف السبولر كله.",
                   "تقرير أوامر: اللي اتبعت، واللي طلع، وللأمر اللي فشل الخطأ وطريقة إصلاحه.",
                   "اكتشاف الطابعة لوحدها لما الكابل يتوصل.",
                   "تشخيص بكلام واضح، ويقول صريح لو الكابل هو اللي محتاج تغيير.",
                   "أداة إصلاح لتحديثات ويندوز.",
                   "ختم المستند بنص أو صورة قبل الطبع.",
                   "واجهة عربي وإنجليزي؛ وكل إصلاح بيغير إعداد في النظام بيسأل الأول."],
        },
        "audience": {
            "en": "Small offices with one printer that stops, and someone who has to explain to the rest why nothing is coming out.",
            "ar": "مكاتب صغيرة عندها طابعة واحدة بتقفل، وحد محتاج يشرح للباقي ليه مفيش حاجة بتطلع.",
        },
        "permissions": {"en": [], "ar": []},
        "shots": [],
        "download": None,
        "link": "https://github.com/ahmedmokireldinonline/printer-control",
        "cta": {"en": "Ask about Printer Control", "ar": "اسأل عن Printer Control"},
    },
    {
        "slug": "data-pro",
        "name": "Data-Pro",
        "kind": {"en": "Windows · internal tool", "ar": "ويندوز · أداة داخلية"},
        "platforms": [("", "Windows")],
        "package": "", "version": "", "released": "",
        "requires": "Windows, with your own database files",
        "status": {"en": "Internal tool. Not published, no public release.",
                   "ar": "أداة داخلية. مش منشورة ومفيش إصدار عام."},
        "problem": {
            "en": "Records about the same person sit in different database files with different column names, and answering one question means opening each file and matching by hand.",
            "ar": "سجلات نفس الشخص بتكون في ملفات قواعد بيانات مختلفة بأسماء أعمدة مختلفة.",
        },
        "does": {
            "en": ["Searches inside the database files you point it at, and recognises the usual column names for each field.",
                   "Merges what matches across files, and exports the result.",
                   "Ships with no data and no database of its own.",
                   "Everything runs on the machine it is installed on: the search, the merge and the session storage.",
                   "The only network use is an update check, and it can be switched off."],
            "ar": ["بيبحث جوه ملفات قواعد البيانات اللي تحددها، وبيتعرف على أسماء الأعمدة المعتادة.",
                   "بتدمج اللي بيتطابق بين الملفات، وبتصدر النتيجة.",
                   "ماتجيش معاها بيانات ولا قاعدة بيانات.",
                   "كل حاجة بتشتغل على الجهاز نفسه.",
                   "الاستخدام الوحيد للشبكة هو فحص التحديث، ويمكن إيقافه."],
        },
        "audience": {
            "en": "Ahmed's own work with people and ID records. Not offered to anyone else.",
            "ar": "شغل أحمد نفسه مع سجلات الأشخاص والأيدي. مش معروضة لحد تاني.",
        },
        "permissions": {"en": [], "ar": []},
        "shots": [],
        "download": None,
        "link": "https://github.com/ahmedmokireldinonline/data-search",
        "cta": {"en": "Ask Ahmed about it", "ar": "اسأل أحمد عنها"},
    },
    {
        "slug": "id-extractor",
        "name": "ID Extractor",
        "kind": {"en": "Android · Facebook ID collection", "ar": "أندرويد · جمع أيدي فيسبوك"},
        "platforms": [("android", "Android")],
        "package": "com.ahmedelsayed.fxids",
        "version": "1.4.1 (versionCode 7)",
        "released": "22 December 2026",
        "requires": "Android 5.0 (API 21) or newer",
        "status": {"en": "Released. The build is sent after your request.",
                   "ar": "صدر. النسخة بتتبعت بعد طلبك."},
        "problem": {
            "en": "The people who commented on a post, reacted to it, or sit in a group are only visible inside Facebook, one screen at a time. Copying them out by hand does not scale past a page or two.",
            "ar": "الناس اللي عملوا كومنت على بوست أو عملوا رياكشن أو أعضاء جروب، ما بيتشافوش غير جوه فيسبوك، شاشة واحدة في المرة. ونقلهم باليد ما يكفي لحد صفحة أو اتنين.",
        },
        "does": {
            "en": ["Works alongside the Facebook app on the phone; Facebook Lite and Instagram are also recognised.",
                   "Reads the commenters, reactors or group members shown on a post or group page.",
                   "Collects names, profile links and numeric IDs.",
                   "Shows the collected rows in the app, with the comment text and phone number where the page shows one.",
                   "Exports the results from the app."],
            "ar": ["بيشتغل مع تطبيق فيسبوك على الموبايل؛ وبيتعرف كمان على Facebook Lite وإنستاجرام.",
                   "بيقرأ المعلقين أو المتفاعلين أو أعضاء الجروب اللي بيظهروا في البوست أو صفحة الجروب.",
                   "بيجمع الأسماء ولينكات البروفايل والأيديات الرقمية.",
                   "بيعرض الصفوف المجموعة جوه التطبيق، مع نص الكومنت ورقم التليفون لو الصفحة بتعرضه.",
                   "بيصدر النتايج من التطبيق."],
        },
        "audience": {
            "en": "People who run Facebook pages or groups and need the list of who engaged, without copying it by hand.",
            "ar": "اللي بيديروا صفحات أو جروبات على فيسبوك ومحتاجين قائمة باللي تفاعلوا، من غير ما ينقلوها بإيدهم.",
        },
        "permissions": {"en": [], "ar": []},
        "shots": [],
        "download": {"url": "", "brand": "android",
                     "label": {"en": "Request the APK (346 KB)", "ar": "اطلب الـ APK (346 كيلو)"}},
        "link": "https://github.com/ahmedmokireldinonline/id-extractor-android",
        "cta": {"en": "Ask about ID Extractor", "ar": "اسأل عن ID Extractor"},
    },
    {
        "slug": "chatixpro",
        "name": "ChatixPro Sender",
        "kind": {"en": "Windows · WhatsApp sender", "ar": "ويندوز · إرسال واتساب"},
        "platforms": [("", "Windows")],  # no official Windows mark on hand: label only
        "package": "",
        "version": "",
        "released": "",
        "requires": "Windows 10 or 11, 64-bit",
        "status": {"en": "Licensed per machine. The build and the serial come from Ahmed.",
                   "ar": "ترخيص لكل جهاز. النسخة والسيريال من أحمد."},
        "problem": {
            "en": "Sending the same message to a list of numbers by hand is slow, and one wrong paste goes to the wrong person. ChatixPro Sender runs on the PC and sends from your own phone's WhatsApp account, so there is no browser tab to keep open and no WhatsApp Web window to lose.",
            "ar": "إنك تبعت نفس الرسالة لقائمة أرقام بإيدك بطيء، وغلطة لصق واحدة تروح لشخص غلط. ChatixPro Sender بيشتغل على الكمبيوتر وبيبعت من واتساب موبايلك، فمفيش تاب متصفح تسيبه مفتوح ولا نافذة واتساب ويب تضيع.",
        },
        "does": {
            "en": ["Link WhatsApp by QR: scan the code from Linked devices on the phone.",
                   "Load the numbers by pasting them or importing a CSV or Excel sheet.",
                   "Write the message once, with name, project and last-five fields, so each recipient gets their own version.",
                   "Attach an image or a PDF to the message.",
                   "Let an AI provider write or reword the text, with your approval before anything goes out.",
                   "A live queue: waiting, sent, failed and how far the run has gone, with pause and resume.",
                   "Paced sending: random gaps, a daily cap and allowed sending hours; the queue carries on after a restart.",
                   "Arabic first, with an English switch."],
            "ar": ["اربط واتساب بالـ QR: امسح الكود من الأجهزة المرتبطة على الموبايل.",
                   "حمّل الأرقام باللصق أو باستيراد شيت CSV أو Excel.",
                   "اكتب الرسالة مرة واحدة، بحقول الاسم والمشروع وآخر خمسة أرقام، فكل واحد يوصله النص بتاعه.",
                   "ارفق صورة أو PDF مع الرسالة.",
                   "خلي مزود AI يكتب أو يعيد صياغة النص، بموافقتك قبل ما أي حاجة تتبعت.",
                   "طابور مباشر: في الانتظار، اتبعت، فشل، ووصل فين، مع إيقاف واستكمال.",
                   "إرسال منظم: فواصل عشوائية، حد يومي، وساعات إرسال محددة؛ والطابور يكمل بعد إعادة التشغيل.",
                   "عربي أولاً، مع سويتش إنجليزي."],
        },
        "audience": {
            "en": "Small teams and solo sellers who message a list of customers from a Windows PC and want the sending to stay in their own hands.",
            "ar": "الفرق الصغيرة والبيّاع المستقل اللي بيبعتوا لقائمة عملاء من كمبيوتر ويندوز وعايزين الإرسال يفضل في إيدهم.",
        },
        "permissions": {"en": [], "ar": []},
        "shots": [("01-setup-and-licence", {"en": "First run: the licence line, the QR code that links the phone, and the setup steps.",
                                            "ar": "أول تشغيل: سطر الترخيص، وكود الـ QR اللي بيربط الموبايل، وخطوات التشغيل."})],
        "download": None,
        "video": {"en": "assets/projects/chatixpro/video-en.mp4", "ar": "assets/projects/chatixpro/video-ar.mp4",
                  "poster": "assets/projects/chatixpro/01-setup-and-licence.webp", "wide": True},
        "link": "https://github.com/ahmedmokireldinonline/chatixpro-sender",
        "cta": {"en": "Ask for a serial and the current build", "ar": "اطلب سيريال والنسخة الحالية"},
    },
    {
        "slug": "safqa",
        "name": "Safqa",
        "kind": {"en": "Android · real-estate CRM", "ar": "أندرويد · CRM للعقارات"},
        "platforms": [("android", "Android")],
        "package": "com.safqa.app",
        "version": "1.5 (versionCode 9)",
        "released": "22 December 2026",
        "requires": "Android 5.0 (API 21) or newer",
        "status": {"en": "Released. Licensed per device. The APK is sent after your request.",
                   "ar": "صدر. ترخيص لكل جهاز. الـ APK بيتبعت بعد طلبك."},
        "problem": {
            "en": "A broker's properties, clients, offers and deals are usually spread across a notebook, "
                  "a spreadsheet and a WhatsApp thread. Safqa puts those same records in one app on the phone, "
                  "so a client's file sits next to the properties they are interested in.",
            "ar": "عقارات الوسيط وعملاؤه وعروضه وصفقاته عادة متفرقة بين نوتة وشيت وواتساب. صفقة بتجمع نفس "
                  "السجلات في تطبيق واحد على الموبايل، فملف العميل يبقى جنب العقارات اللي مهتم بيها.",
        },
        "does": {
            "en": ["Add and browse properties with photos, prices and details.",
                   "Keep client records next to the properties each client is interested in.",
                   "Record offers and follow deals through their stages.",
                   "Keep lists of brokers and providers, each with its own record.",
                   "A rates screen for reference figures, and an AI screen for quick lookups.",
                   "Import existing data, and share or export records from the app."],
            "ar": ["إضافة العقارات واستعراضها بالصور والأسعار والتفاصيل.",
                   "سجل لكل عميل جنب العقارات اللي مهتم بيها.",
                   "تسجيل العروض ومتابعة الصفقات في مراحلها.",
                   "قوائم للوسطاء والموردين، ولكل واحد سجله.",
                   "شاشة أسعار لأرقام مرجعية، وشاشة AI لاستعلامات سريعة.",
                   "استيراد البيانات الموجودة، ومشاركة أو تصدير السجلات من التطبيق."],
        },
        "audience": {
            "en": "Real-estate brokers working from a phone, and small offices that need one shared record of "
                  "properties, clients and deals instead of three separate ones.",
            "ar": "وسطاء العقارات اللي بيشتغلوا من الموبايل، والمكاتب الصغيرة اللي محتاجة سجل واحد "
                  "للعقارات والعملاء والصفقات بدل ثلاثة سجلات منفصلة.",
        },
        "permissions": {
            "en": ["Internet and network state: for the app's online features.",
                   "Contacts (optional): to pick a client's number from the address book.",
                   "Camera (optional): for property photos."],
            "ar": ["الإنترنت وحالة الشبكة: لميزات التطبيق الأونلاين.",
                   "جهات الاتصال (اختياري): لاختيار رقم العميل من دفتر الهاتف.",
                   "الكاميرا (اختياري): لصور العقارات."],
        },
        "shots": [
            ("01-home", {"en": "Home", "ar": "الرئيسية"}),
            ("02-properties", {"en": "Properties", "ar": "العقارات"}),
            ("03-property", {"en": "One property", "ar": "صفحة عقار"}),
            ("04-add-property", {"en": "Adding a property", "ar": "إضافة عقار"}),
            ("05-clients", {"en": "Clients", "ar": "العملاء"}),
            ("07-deals", {"en": "Deals", "ar": "الصفقات"}),
            ("13-home-dark", {"en": "Home, dark theme", "ar": "الرئيسية، الوضع الليلي"}),
        ],
        "video": {"en": "assets/projects/safqa/video-en.mp4", "ar": "assets/projects/safqa/video-ar.mp4", "poster": "assets/projects/safqa/01-home.webp"},
        # The APK is private in Ahmed's Drive. The button opens the request form;
        # no file link is written into the page.
        "download": {"url": "", "brand": "android",
                     "label": {"en": "Request the APK (15.2 MB)", "ar": "اطلب الـ APK (15.2 ميجا)"}},
        "link": "https://github.com/ahmedmokireldinonline/safqa",
        "cta": {"en": "Ask for a licensed copy", "ar": "اطلب نسخة بترخيص"},
    },
    {
        "slug": "hisabaty",
        "name": "Hisabaty",
        "kind": {"en": "Android · money from messages", "ar": "أندرويد · حسابات من الرسائل"},
        "platforms": [("android", "Android")],
        "package": "com.ahmedelsayed.hisabaty",
        "version": "1.6.0 (versionCode 8)",
        "released": "22 December 2026",
        "requires": "Android 5.0 (API 21) or newer",
        "status": {"en": "Released. Licensed per device.", "ar": "صدر. ترخيص لكل جهاز."},
        "problem": {
            "en": "Income and spending arrive as bank and InstaPay messages, and ride earnings only exist inside "
                  "the driver apps. Hisabaty reads those messages and screens on the phone and turns them into "
                  "entries and reports, so the month adds up without anyone typing it twice.",
            "ar": "الداخل والخارج بيوصلوا كرسائل بنك وInstaPay، وأرباح المشاوير موجودة جوه تطبيقات السواقة بس. "
                  "حساباتي بتقرأ الرسائل والشاشات دي على الموبايل وتحولها قيود وتقارير، فالشهر يتجمع "
                  "من غير ما حد يكتبه مرتين.",
        },
        "does": {
            "en": ["Reads bank and InstaPay messages on the phone and turns them into income and expense entries.",
                   "Sorts the entries into reports by period, so you can see what came in and what went out.",
                   "Reads the fare, trips, kilometres and wallet figures shown on the Uber, inDrive and DiDi "
                   "driver screens to work out ride earnings.",
                   "Exports the reports from the app."],
            "ar": ["يقرأ رسائل البنك وInstaPay على الموبايل ويحولها قيود دخل ومصروف.",
                   "يرتب القيود في تقارير بالفترة، فتشوف اللي دخل واللي خرج.",
                   "يقرأ الأجرة والمشاوير والكيلومترات والمحفظة من شاشات Uber وinDrive وDiDi "
                   "لحساب أرباح المشاوير.",
                   "تصدير التقارير من التطبيق."],
        },
        "audience": {
            "en": "Anyone who runs their money from a phone: drivers on ride apps, small traders, and anyone who "
                  "wants a monthly picture without a spreadsheet.",
            "ar": "أي حد بيدير فلوسه من الموبايل: سواقين على تطبيقات المشاوير، وتجار صغيرين، وأي حد "
                  "عايز صورة شهرية من غير شيت.",
        },
        "permissions": {
            "en": ["SMS (read and receive): to read bank and InstaPay messages.",
                   "Notification access: to catch bank notifications that are not SMS.",
                   "Accessibility service: reads only the fare, trips, kilometres and wallet figures on the "
                   "Uber, inDrive and DiDi driver screens. No other app, no messages.",
                   "Location (optional) and a foreground service: for the parts that need to keep running.",
                   "No internet permission: nothing it reads leaves the phone."],
            "ar": ["الرسائل (قراءة واستقبال): لقراءة رسائل البنك وInstaPay.",
                   "الوصول للإشعارات: لالتقاط إشعارات البنك اللي مش رسائل.",
                   "خدمة الوصول: تقرأ بس الأجرة والمشاوير والكيلومترات والمحفظة على شاشات Uber وinDrive "
                   "وDiDi. لا تطبيقات تانية ولا رسائل.",
                   "الموقع (اختياري) وخدمة أمامية: للأجزاء اللي محتاجة تفضل شغالة.",
                   "مفيش صلاحية إنترنت: اللي بيقراه مايطلعش من الموبايل."],
        },
        "shots": [],
        "link": "https://github.com/ahmedmokireldinonline/hisabaty",
        "cta": {"en": "Ask for a licensed copy", "ar": "اطلب نسخة بترخيص"},
    },
    {
        "slug": "call-book",
        "name": "Call Book",
        "kind": {"en": "Android · contacts", "ar": "أندرويد · جهات الاتصال"},
        "platforms": [("android", "Android")],
        "package": "com.ahmedelsayed.truenames",
        "version": "1.3 (versionCode 4)",
        "released": "22 December 2026",
        "requires": "Android 8.0 (API 26) or newer",
        "status": {"en": "Released. Licensed per device.", "ar": "صدر. ترخيص لكل جهاز."},
        "problem": {
            "en": "An unknown number rings, and the name that shows on the phone is not saved anywhere. "
                  "Call Book reads the name Truecaller displays, saves it into the phone's own contacts, and "
                  "keeps a file on each person: notes, tasks, reminders, invoices and the calls you had.",
            "ar": "رقم غريب بيرن، والاسم اللي بيظهر على الموبايل مش محفوظ في أي مكان. كول بوك بيقرأ الاسم "
                  "اللي Truecaller بيعرضه، ويحفظه في جهات اتصال الموبايل، وبيعمل ملف لكل شخص: ملاحظات "
                  "ومهام وتذكيرات وفواتير والمكالمات اللي بينكم.",
        },
        "does": {
            "en": ["Reads the caller name from the Truecaller app while you look at a number, and shows it in Call Book.",
                   "Saves that name into the phone's own contacts, so it stays after you close the app.",
                   "A contact file for each person: notes, tasks with reminders, labels, and the call history.",
                   "Invoices and message templates for the people you deal with regularly.",
                   "Search across contacts, and export as CSV or vCard."],
            "ar": ["يقرأ اسم المتصل من تطبيق Truecaller وقت ما تبص على الرقم، ويعرضه في كول بوك.",
                   "يحفظ الاسم في جهات اتصال الموبايل نفسه، فبيفضل بعد ما تقفل التطبيق.",
                   "ملف لكل شخص: ملاحظات، مهام بتذكيرات، تسميات، وسجل المكالمات.",
                   "فواتير وقوالب رسائل للناس اللي بتتعامل معاهم باستمرار.",
                   "بحث في جهات الاتصال، وتصدير CSV أو vCard."],
        },
        "audience": {
            "en": "People who live on the phone: sales, brokers, drivers and anyone whose work arrives as a "
                  "call from a number they do not have saved.",
            "ar": "الناس اللي شغلها على الموبايل: مبيعات ووسطاء وسواقين وأي حد شغله بييجي في مكالمة من "
                  "رقم مش محفوظ عنده.",
        },
        "permissions": {
            "en": ["Accessibility service: used only to read the name Truecaller displays, and to read the "
                   "WhatsApp and Truecaller screens opened from Call Book.",
                   "Contacts (read and write): to save names into the phone's contacts.",
                   "Call log (read): to show the call history for a contact.",
                   "Notifications: for task and follow-up reminders."],
            "ar": ["خدمة الوصول: تستخدم بس لقراءة الاسم اللي Truecaller بيعرضه، وقراءة شاشات واتساب و"
                   "Truecaller اللي تفتحها من كول بوك.",
                   "جهات الاتصال (قراءة وكتابة): لحفظ الأسماء في جهات اتصال الموبايل.",
                   "سجل المكالمات (قراءة): لعرض سجل مكالمات كل شخص.",
                   "الإشعارات: لتذكيرات المهام والمتابعة."],
        },
        "shots": [],
        "link": "https://github.com/ahmedmokireldinonline/call-book",
        "cta": {"en": "Ask for a licensed copy", "ar": "اطلب نسخة بترخيص"},
    },
    {
        "slug": "madar",
        "name": "MADAR",
        "kind": {"en": "Android · arcade game", "ar": "أندرويد · لعبة أركيد"},
        "platforms": [("android", "Android")],
        "package": "com.ahmedmokireldin.madar",
        "version": "0.1 (versionCode 1)",
        "released": "22 December 2026",
        "requires": "Android 5.0 (API 21) or newer",
        "status": {"en": "Early build, 0.1. Ask and Ahmed sends the build.", "ar": "إصدار مبكر 0.1. اطلب وأحمد يبعتلك النسخة."},
        "problem": {
            "en": "A small arcade game for the spare minute: one thumb, tap to start, tap to switch ring and keep "
                  "the run alive. A best score is kept, with a second chance and a share button.",
            "ar": "لعبة أركيد صغيرة للدقيقة الفاضية: إصبع واحد، دوس تبدأ، ودوس تغيّر الحلقة وتكمّل الجولة. "
                  "بيحفظ أعلى نتيجة، وفيه فرصة تانية وزرار مشاركة.",
        },
        "does": {
            "en": ["Tap anywhere to start a run.",
                   "Tap to switch ring and keep the run alive.",
                   "Keeps a best score, with a second chance and a share button."],
            "ar": ["دوس في أي مكان تبدأ الجولة.",
                   "دوس تغيّر الحلقة وتكمّل الجولة.",
                   "بيحفظ أعلى نتيجة، مع فرصة تانية وزرار مشاركة."],
        },
        "audience": {
            "en": "Anyone who wants a one-thumb game for a minute of waiting.",
            "ar": "أي حد عايز لعبة بإصبع واحد لدقيقة انتظار.",
        },
        "permissions": {
            "en": ["This build shows Google test ads, not real ones; nothing is charged and no advertiser is involved.",
                   "The remove-ads and restore-purchase options are placeholders in 0.1."],
            "ar": ["النسخة دي بتعرض إعلانات تجريبية من جوجل، مش حقيقية؛ مفيش أي تحصيل ومفيش معلن حقيقي.",
                   "خيارات إزالة الإعلانات واستعادة الشراء مجرد أماكن محفوظة في 0.1."],
        },
        "shots": [],
        # No file exists to hand out right now, so there is no download button:
        # the request form is only shown once there is something to send.
        "download": None,
        "link": "https://github.com/ahmedmokireldinonline/madar",
        "cta": {"en": "Ask about MADAR", "ar": "اسأل عن مدار"},
    },
]
