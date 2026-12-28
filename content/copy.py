
# -*- coding: utf-8 -*-
WA = "https://wa.me/201012025650"

# Download gate: a Google Form in Ahmed's Drive records every request, and the
# visitor's own WhatsApp hands the same details to him if the sheet write fails.
# Nothing here contains a file link: the files stay private until he approves.
DL_GATE = {
    "action": "https://docs.google.com/forms/u/0/d/e/1FAIpQLSeUUIvV6d8hEjY0XEOeDMTvz0639SUklaOUR3OyDhE6Xp_c0A/formResponse",
    "entries": {"app": "entry.2107879947", "name": "entry.725558226", "email": "entry.722805445"},
}
GATE_COPY = {
    "en": {"button": "Request a copy", "title": "Request a copy",
           "lead": "Leave your name and email. Ahmed reviews the request, then sends you the file.",
           "name": "Name", "email": "Email", "submit": "Send request", "close": "Close",
           "done": "Your request is registered. Ahmed will review your email and send you the file.",
           "privacy": "Your name and email go to Ahmed only, to review this request and send you the file. They are not shared with anyone else.",
           "wa": "Send it on WhatsApp too",
           "waMsg": "Download request: {app}. Name: {name}. Email: {email}."},
    "ar": {"button": "اطلب نسخة", "title": "اطلب نسخة",
           "lead": "سيب اسمك وإيميلك. أحمد بيراجع الطلب وبعدها يبعتلك الملف.",
           "name": "الاسم", "email": "الإيميل", "submit": "ابعت الطلب", "close": "إغلاق",
           "done": "تم تسجيل طلبك. أحمد هيراجع إيميلك ويبعتلك الملف.",
           "privacy": "اسمك وإيميلك بيوصلوا لأحمد بس، عشان يراجع الطلب ويبعتلك الملف. مش بيتشاركوا مع أي حد تاني.",
           "wa": "ابعتها على واتساب كمان",
           "waMsg": "طلب تحميل: {app}. الاسم: {name}. الإيميل: {email}."},
}
EMAIL = "ahmedmokireldin@gmail.com"
# Where each language's intro video lives. Set a URL here and the build uses it
# instead of the file in the repo; leave it empty to serve assets/video/intro-<lang>.mp4.
# This is the only place to change when the Arabic cut is ready.
VIDEO_SRC = {"en": "", "ar": ""}

# The voice on the site has a name and a fixed framing, in both languages.
# Change it here and every voice player, note and future Arabic audio follows.
VOICE_PERSONA = {
    "en": {
        "name": "Lara",
        "line": "Voice: {name} — Ahmed's personal assistant, with a voice customised for Ahmed El Sayed.",
        "aria": "Listen to this service explained in {name}'s voice, Ahmed's assistant",
    },
    "ar": {
        "name": "لارا",
        "line": "الصوت: {name} — مساعدة أحمد الشخصية، بصوت مخصص لأحمد السيد.",
        "aria": "اسمع شرح الخدمة بصوت {name}، مساعدة أحمد",
    },
}

LINKS = {
    "linkedin": "https://www.linkedin.com/in/ahmed-mo-kireldin",
    "youtube": "https://youtube.com/@ahmedmokireldin",
    "tiktok": "https://tiktok.com/@ahmedmokireldin",
    "github": "https://github.com/ahmedmokireldinonline",
    "showcase": "https://ahmedmokireldinonline.github.io/hermes-agent/showcase/",
    "prototype": "https://ahmedmokireldinonline.github.io/hermes-agent/prototype/",
}

C = {
"en": {
 "lang": "en", "dir": "ltr", "other": "ar.html", "otherLabel": "العربية", "otherLang": "ar",
 "title": "Ahmed El Sayed Mohammed Kireldin — Growth systems & AI automation",
 "desc": "Official site of Ahmed El Sayed Mohammed Kireldin. Growth marketing, lead data, WhatsApp automation, AI models, SaaS and Android apps, company formation. Arabic and English.",
 "brandName": "Ahmed El Sayed",
 "brandRole": "Growth systems & AI automation",
 "nav": [("services","Services","#services"),("packages","Packages","#packages"),("realestate","Real estate","#realestate"),("store","Store","#store"),("work","Work","#work"),("academic","Program 2027","program-2027/"),("about","About & CV","#about"),("contact","Contact","#contact")],
 "waLabel": "WhatsApp me",
 "skip": "Skip to content",
 "menu": "Menu",
 "hero": {
   "eyebrow": "Official site · Giza, Egypt",
   "name": "Ahmed El Sayed Mohammed Kireldin",
   "role": "Growth systems & AI automation",
   "lead": "I build the systems that bring customers in, organise their data, answer them automatically and measure every pound spent — and the software that runs behind them.",
   "profile": "Growth and software builder with 13+ years across digital marketing, AI automation and product development. I build SaaS products and Android applications for small companies and startups, from the data model and the interface to the automation running behind it.",
   "cta1": "WhatsApp me",
   "cta2": "See what I do",
   "chips": ["13+ years", "Giza, Egypt", "Arabic & English"],
   # Platform badges in the hero. Set "verified" to True only for an account that
   # really carries the platform's verification; the tick renders from that flag.
   "badges": [
     {"brand": "meta", "label": "Meta Tech Provider", "verified": False},
     {"brand": "whatsapp", "label": "WhatsApp Business API", "verified": False},
     {"brand": "tiktok", "label": "TikTok", "verified": False},
   ],
   "plateRole": "Growth & software builder",
   "ticker": [
     ["meta", "Meta"], ["tiktok", "TikTok"], ["whatsapp", "WhatsApp Business API"],
     ["make", "Make"], ["n8n", "n8n"], ["clickup", "ClickUp"],
     ["img:assets/brands/sendpulse.png", "SendPulse"],
     ["google", "Google"], ["android", "Android"], ["supabase", "Supabase"],
     ["shopify", "Shopify"], ["linkedin", "LinkedIn"], ["reddit", "Reddit"],
     ["perplexity", "Perplexity"],
   ],
 },
 "what": {
   "eyebrow": "What I do",
   "title": "Four things that repeat with almost every client",
   "lead": "Bring the customers, organise the data behind them, answer them without a human in the loop, and build the product that holds it together.",
   "items": [
     ("01","Bring customers","Paid campaigns on Meta and TikTok, ad-account audits and funnel teardowns, with a plan your own team can execute."),
     ("02","Organise the data","Lead databases and market data collected, cleaned and delivered in the format your team already works in."),
     ("03","Answer automatically","WhatsApp Business API, AI assistants and workflows on Make and n8n that reply, qualify and follow up."),
     ("04","Build the product","SaaS platforms and Android apps designed, built and shipped, with the automation inside them."),
   ],
 },
 "services": {
   "eyebrow": "Services",
   "title": "What I can build for you",
   "lead": "Seven services, each delivered with clear outputs. Every service has a short voice note in English and Arabic — press play and hear it explained.",
   "voiceLabel": "Listen",
   "voiceAria": "Listen to the explanation of this service",
   "items": [
     ("ads","01","Growth marketing & paid ads",
      "Campaigns on Meta and TikTok built around one number: what a customer costs you. I audit the account, find what is wasting budget, and hand you a plan your team can run.",
      ["Ad-account audit","Campaign structure & budgets","Creative direction","Reporting plan"],
      "Consulting only — execution stays with your team."),
     ("data","02","Lead generation & data",
      "Targeted databases of companies and contacts, e-commerce catalogue data, and local-business data from maps and directories. Collected, de-duplicated, cleaned and delivered as Excel, CSV or JSON, ready for your CRM.",
      ["B2B contact data","E-commerce catalogues","Local business data","Cleaning & de-duplication"],
      None),
     ("whatsapp","03","WhatsApp & chatbots",
      "WhatsApp Business API set up end to end — account verification, template approval, multi-agent inbox — plus AI assistants that answer, qualify and hand over to a human at the right moment.",
      ["API setup & verification","Template approval","Multi-agent inbox","AI replies & handover"],
      None),
     ("automation","04","Workflow automation",
      "Make, n8n and ClickUp automations built from templates I have already run: lead follow-up, team tasks, reporting, and the handoffs between them.",
      ["Make & n8n workflows","ClickUp operations","Lead follow-up","Reporting automation"],
      None),
     ("ai","05","AI & custom models",
      "Building, training and customising language models for companies and institutions, especially in education — plus prompt engineering that turns a rough idea into a specification a model can follow.",
      ["Model selection & setup","Custom training & tuning","Prompt engineering","Internal AI tools"],
      None),
     ("software","06","SaaS & Android apps",
      "I design and build the product itself: the data model, the interface, the licensing and the automation behind it. Android apps, Windows desktop tools and web platforms.",
      ["Android apps","Windows desktop tools","Web platforms","Licensing & delivery"],
      None),
     ("company","07","Company formation & funding",
      "Setting up foreign companies (US, UK, Canada, Vietnam, Japan) for institutions and founders, so they qualify for international funding, grants and accelerator programmes.",
      ["US, UK & Canada entities","Vietnam & Japan","Grant applications","Accelerator applications"],
      None),
   ],
 },
 "data": {
   "eyebrow": "Data",
   "title": "The data I deliver",
   "lead": "Collected from the sources that actually hold it, cleaned, and delivered in a format you can use the same day.",
   "rows": [
     ("B2B lead databases","Companies, contacts and roles, verified where the source allows it."),
     ("E-commerce product data","Products, prices, categories and availability from stores and marketplaces."),
     ("Local business data","Places, categories, contact details and reviews from map and directory sources."),
     ("Market & competitor data","Pricing, offers, presence, and what competitors are actually running."),
     ("Delivery","Excel, CSV or JSON, de-duplicated and ready for your CRM or database."),
   ],
 },
 "work": {
   "eyebrow": "Work",
   "title": "What I have built",
   "lead": "Real products, all designed and built by me. The ones with a link are public on GitHub.",
   "items": [
     ("Safqa","Android · CRM","Real-estate broker CRM for Android: properties, clients, offers and deals.",None),
     ("Hisabaty","Android · Finance","Turns bank and InstaPay SMS into financial reports, plus ride earnings from driver apps.",None),
     ("Call Book","Android · Contacts","Contacts app that reads the Truecaller name for a number and keeps notes, tasks and reminders.",None),
     ("ID Extractor","Android · Chrome extension","Collects Facebook IDs from commenters, reactors and group members, with licensed copies.",None),
     ("MADAR","Android · Game","A one-thumb arcade game. APK in the releases.",None),
     ("ChatixPro Sender","Windows · WhatsApp","Sends WhatsApp messages to a list of numbers, with AI-written text and a live queue. Activated with a serial from Ahmed.",None),
     ("MarketScout","Desktop · Data","Collects business data from map and directory sources, with AI analysis and report export. Activated with a serial from Ahmed.",None),
     ("PrintControl","Windows · Utility","Controls a print queue: import documents, preview pages, pause and resume, and read what went wrong.",None),
     ("Data-Pro","Desktop · Internal","Search, merge and export across large people-and-ID databases. Internal tool, not published for download.",None),
     ("Hermes Agent","Self-hosted · AI","A multi-agent platform that runs on your own server: tasks, tools, approvals and a console.",None),
   ],
   "sitesTitle": "Sites and demos",
   "sites": [
     ("This site — Arabic and English","#top",None),
     ("Hermes console — interactive showcase",LINKS["showcase"],"Open"),
     ("Hermes console — clickable prototype",LINKS["prototype"],"Open"),
   ],
 },
 "about": {
   "eyebrow": "About & CV",
   "title": "Ahmed El Sayed Mohammed Kireldin",
   "profile": "Growth and software builder with 13+ years across digital marketing, AI automation and product development. I build SaaS products and Android applications for small companies and startups, from the data model and the interface to the automation running behind it.",
   "pathTitle": "How I got here",
   "path": "I started by entering data into websites, moved into digital marketing and media buying, then SEO, then automation and AI automation — and today I build and sell SaaS systems.",
   "skillsTitle": "Core skills",
   "skills": ["Meta & TikTok ad systems","Media buying","SEO","Marketing automation (Make, n8n)","WhatsApp automation (SendPulse)","AI / LLM training & custom models","SaaS development","Android development","Lead generation & data tooling","Competitor analysis","Company formation (UK)"],
   "cvTitle": "CV",
   "cvSlots": [
     ("Experience","Employers, roles and dates go here. Ask and I will send the full CV as a PDF."),
     ("Education","Degrees and certifications go here. Ask and I will send the full CV as a PDF."),
   ],
   "cvPill": "To be added",
   "langTitle": "Languages",
   "langs": [("Arabic","Native"),("English","Professional")],
   "factsTitle": "Details",
   "facts": [("Based in","Giza, Egypt"),("Experience","13+ years"),("Meta","Meta Tech Provider"),("Works in","Arabic & English")],
 },
 "contact": {
   "eyebrow": "Contact",
   "title": "Tell me the problem you want solved",
   "lead": "WhatsApp is the fastest way to reach me. Send a message with what you need and I will tell you what it takes.",
   "cta1": "Message me on WhatsApp",
   "cta2": "Send an email",
   "rows": [("WhatsApp","+20 101 202 5650",WA),("Email",EMAIL,"mailto:"+EMAIL),("Location","Giza, Egypt",None)],
   "linksTitle": "Elsewhere",
 },
 "footer": {
   "rights": "All rights reserved.",
   "built": "Official site — Arabic and English.",
 },
},
"ar": {
 "lang": "ar", "dir": "rtl", "other": "index.html", "otherLabel": "English", "otherLang": "en",
 "title": "أحمد السيد محمد خير الدين — أنظمة نمو وأتمتة بالذكاء الاصطناعي",
 "desc": "الموقع الرسمي لأحمد السيد محمد خير الدين: تسويق ونمو، بيانات وليدز، أتمتة واتساب، نماذج ذكاء اصطناعي، منتجات SaaS وتطبيقات أندرويد، وتأسيس شركات. عربي وإنجليزي.",
 "brandName": "أحمد السيد",
 "brandRole": "أنظمة نمو وأتمتة بالذكاء الاصطناعي",
 "nav": [("services","الخدمات","#services"),("packages","الباقات","#packages"),("realestate","العقارات","#realestate"),("store","المتجر","#store"),("work","أعمالي","#work"),("academic","برنامج 2027","program-2027/"),("about","عني والسيرة","#about"),("contact","تواصل","#contact")],
 "waLabel": "كلّمني واتساب",
 "skip": "تخطَّ إلى المحتوى",
 "menu": "القائمة",
 "hero": {
   "eyebrow": "الموقع الرسمي · الجيزة، مصر",
   "name": "أحمد السيد محمد خير الدين",
   "role": "أنظمة نمو وأتمتة بالذكاء الاصطناعي",
   "lead": "ببني الأنظمة اللي بتجيب عملاء، بتنظّم بياناتهم، بترد عليهم لوحدها، وبتقيس كل جنيه اتصرف — والبرمجيات اللي شغالة ورا كل ده.",
   "profile": "مطوّر نمو وبرمجيات، خبرة 13+ سنة بين التسويق الرقمي وأتمتة الذكاء الاصطناعي وتطوير المنتجات. ببني منتجات SaaS وتطبيقات أندرويد للشركات الصغيرة والستارتب، من تصميم البيانات والواجهة لحد الأتمتة اللي شغالة في الخلفية.",
   "cta1": "كلّمني على واتساب",
   "cta2": "شوف الخدمات",
   "chips": ["13+ سنة خبرة","الجيزة، مصر","عربي وإنجليزي"],
   "badges": [
     {"brand": "meta", "label": "Meta Tech Provider", "verified": False},
     {"brand": "whatsapp", "label": "WhatsApp Business API", "verified": False},
     {"brand": "tiktok", "label": "TikTok", "verified": False},
   ],
   "plateRole": "مطوّر نمو وبرمجيات",
   "ticker": [
     ["meta", "Meta"], ["tiktok", "TikTok"], ["whatsapp", "WhatsApp Business API"],
     ["make", "Make"], ["n8n", "n8n"], ["clickup", "ClickUp"],
     ["img:assets/brands/sendpulse.png", "SendPulse"],
     ["google", "Google"], ["android", "Android"], ["supabase", "Supabase"],
     ["shopify", "Shopify"], ["linkedin", "LinkedIn"], ["reddit", "Reddit"],
     ["perplexity", "Perplexity"],
   ],
 },
 "what": {
   "eyebrow": "شغلي مع العملاء",
   "title": "أربع حاجات بتتكرر مع كل عميل تقريبًا",
   "lead": "تجيب العملاء، تنظّم البيانات اللي وراهم، ترد عليهم من غير ما حد يتابع، وتبني المنتج اللي بيشيل كل ده.",
   "items": [
     ("01","تجيب عملاء","حملات على ميتا وتيك توك، تدقيق للحساب الإعلاني، تفكيك للفانل، وخطة فريقك يقدر يمشيها."),
     ("02","تنظّم البيانات","قواعد بيانات ليدز وبيانات سوق، بتتجمع وتتنضف وتتسلم بالشكل اللي فريقك بيشتغل بيه."),
     ("03","ترد أوتوماتيك","واتساب بزنس API، مساعدين بالذكاء الاصطناعي، وسير عمل على Make وn8n بيردوا ويفلتروا ويتابعوا."),
     ("04","تبني المنتج","منصات SaaS وتطبيقات أندرويد، من الفكرة للتصميم للتنفيذ، والأتمتة اللي جواها."),
   ],
 },
 "services": {
   "eyebrow": "الخدمات",
   "title": "إيه اللي أقدر أبنيه لك",
   "lead": "سبع خدمات، كل واحدة بتتسلم بمخرجات واضحة. وكل خدمة معاها فويس قصير بالعربي والإنجليزي — دوس واتسمع الشرح.",
   "voiceLabel": "اسمع الشرح",
   "voiceAria": "اسمع شرح الخدمة بالصوت",
   "items": [
     ("ads","01","التسويق والنمو والإعلانات المدفوعة",
      "حملات على ميتا وتيك توك مبنية على رقم واحد: تكلفة العميل. بفحص الحساب، بلاقي اللي بياكل الميزانية، وبسلمك خطة فريقك ينفذها.",
      ["تدقيق الحساب الإعلاني","هيكل الحملات والميزانيات","توجيه الكرييتف","خطة تقارير"],
      "استشارات فقط — التنفيذ بيفضل مع فريقك."),
     ("data","02","توليد الليدز والبيانات",
      "قواعد بيانات مستهدفة للشركات وجهات الاتصال، بيانات كتالوجات للمتاجر، وبيانات أنشطة محلية من الخرائط والأدلة. بتتجمع وتتنضف من غير تكرار، وتتسلم Excel أو CSV أو JSON جاهزة للـ CRM.",
      ["بيانات تواصل للشركات","كتالوجات منتجات","بيانات أنشطة محلية","تنظيف وإزالة تكرار"],
      None),
     ("whatsapp","03","واتساب وروبوتات المحادثة",
      "إعداد واتساب بزنس API من الأول للآخر — توثيق الحساب، اعتماد القوالب، صندوق وارد متعدد الوكلاء — ومساعدين بالذكاء الاصطناعي بيردوا ويفلتروا ويسلموا لإنسان في الوقت المناسب.",
      ["إعداد وتوثيق الـ API","اعتماد القوالب","صندوق وارد متعدد الوكلاء","ردود ذكية وتسليم"],
      None),
     ("automation","04","أتمتة سير العمل",
      "أتمتة على Make وn8n وClickUp من قوالب شغّلتها فعلاً: متابعة الليدز، مهام الفريق، التقارير، والربط بينهم.",
      ["سير عمل Make وn8n","تشغيل ClickUp","متابعة الليدز","أتمتة التقارير"],
      None),
     ("ai","05","الذكاء الاصطناعي والنماذج المخصصة",
      "بناء وتدريب وتخصيص نماذج لغوية للشركات والمؤسسات، وخاصة التعليمية — وهندسة برومبت بتحوّل فكرة مكتوبة بسرعة لمواصفة الموديل يقدر يمشي عليها.",
      ["اختيار وإعداد الموديل","تدريب وتخصيص","هندسة البرومبت","أدوات AI داخلية"],
      None),
     ("software","06","منتجات SaaS وتطبيقات أندرويد",
      "بصمم وببني المنتج نفسه: البيانات، الواجهة، الترخيص، والأتمتة اللي وراه. تطبيقات أندرويد، أدوات ويندوز، ومنصات ويب.",
      ["تطبيقات أندرويد","أدوات ويندوز","منصات ويب","ترخيص وتسليم"],
      None),
     ("company","07","تأسيس الشركات والتمويل",
      "تأسيس شركات أجنبية (أمريكا، بريطانيا، كندا، فيتنام، اليابان) للمؤسسات وأصحاب المشاريع، عشان يتأهلوا للتمويل الدولي والمنح والمسرعات.",
      ["كيانات أمريكا وبريطانيا وكندا","فيتنام واليابان","طلبات المنح","طلبات المسرعات"],
      None),
   ],
 },
 "data": {
   "eyebrow": "البيانات",
   "title": "البيانات اللي بسلّمها",
   "lead": "بتتجمع من المصادر اللي فيها البيانات فعلاً، وتتنضف، وتتسلم بشكل تقدر تستخدمه في نفس اليوم.",
   "rows": [
     ("قواعد بيانات تواصل للشركات","شركات وجهات اتصال ومسميات وظيفية، متحقق منها قدر ما يسمح المصدر."),
     ("بيانات منتجات وكتالوجات","منتجات وأسعار وتصنيفات وتوفر من المتاجر والأسواق."),
     ("بيانات أنشطة محلية","أماكن وتصنيفات وأرقام تواصل وتقييمات من الخرائط والأدلة."),
     ("بيانات سوق ومنافسين","أسعار وعروض وحضور، وإيه اللي المنافس شغال عليه فعلاً."),
     ("التسليم","Excel أو CSV أو JSON، من غير تكرار، وجاهزة للـ CRM أو الداتابيز."),
   ],
 },
 "work": {
   "eyebrow": "أعمالي",
   "title": "اللي بُنيته",
   "lead": "منتجات حقيقية، كلها بتصميمي وتنفيذي. اللي معاه لينك موجود على GitHub.",
   "items": [
     ("Safqa","أندرويد · CRM","CRM لسماسرة العقارات على أندرويد: عقارات، عملاء، عروض وصفقات.",None),
     ("Hisabaty","أندرويد · مالية","بيحوّل رسايل البنوك وإنستاباي لتقارير مالية، ومعاها أرباح المشاوير من تطبيقات التوصيل.",None),
     ("Call Book","أندرويد · جهات اتصال","تطبيق جهات اتصال بيقرأ اسم الرقم من Truecaller ويحفظ ملاحظاتك ومهامك وتذكيراتك.",None),
     ("ID Extractor","أندرويد · إكستنشن كروم","بيجمع آي دي المعلّقين والمتفاعلين وأعضاء الجروبات على فيسبوك، بنسخ مرخّصة.",None),
     ("MADAR","أندرويد · لعبة","لعبة أركيد بإيد واحدة. الـ APK في الإصدارات.",None),
     ("ChatixPro Sender","ويندوز · واتساب","بيبعت رسايل واتساب لقائمة أرقام، بنص رسالة بالذكاء الاصطناعي وطابور إرسال مباشر. بيتفعّل بسيريال من أحمد.",None),
     ("MarketScout","سطح مكتب · بيانات","بيجمع بيانات أنشطة من الخرائط والأدلة، مع تحليل بالذكاء الاصطناعي وتصدير تقرير. بيتفعّل بسيريال من أحمد.",None),
     ("PrintControl","ويندوز · أداة","للتحكم في طابور الطباعة: استيراد مستندات، معاينة صفحات، إيقاف واستكمال، وتشخيص المشكلة.",None),
     ("Data-Pro","سطح مكتب · داخلي","بحث ودمج وتصدير في قواعد بيانات كبيرة بالأسماء والأرقام. أداة داخلية، مش منشورة للتحميل.",None),
     ("Hermes Agent","سيرفرك · ذكاء اصطناعي","منصة إيجنت متعددة الوكلاء شغالة على سيرفرك: مهام، أدوات، موافقات، وكونسول.",None),
   ],
   "sitesTitle": "مواقع وعروض تفاعلية",
   "sites": [
     ("الموقع ده — عربي وإنجليزي","#top",None),
     ("كونسول Hermes — عرض تفاعلي",LINKS["showcase"],"افتح"),
     ("كونسول Hermes — بروتوتايب",LINKS["prototype"],"افتح"),
   ],
 },
 "about": {
   "eyebrow": "عني والسيرة",
   "title": "أحمد السيد محمد خير الدين",
   "profile": "مطوّر نمو وبرمجيات، خبرة 13+ سنة بين التسويق الرقمي وأتمتة الذكاء الاصطناعي وتطوير المنتجات. ببني منتجات SaaS وتطبيقات أندرويد للشركات الصغيرة والستارتب، من تصميم البيانات والواجهة لحد الأتمتة اللي شغالة في الخلفية.",
   "pathTitle": "المسار",
   "path": "بدأت بإدخال البيانات في المواقع، بعدها تسويق رقمي وميديا باينج، بعدها SEO، بعدها أتمتة وأتمتة بالذكاء الاصطناعي — ودلوقتي ببني أنظمة SaaS وببيعها.",
   "skillsTitle": "المهارات الأساسية",
   "skills": ["أنظمة إعلانات ميتا وتيك توك","ميديا باينج","SEO","أتمتة التسويق (Make، n8n)","أتمتة واتساب (SendPulse)","تدريب وتخصيص نماذج AI","تطوير SaaS","تطوير أندرويد","توليد ليدز وأدوات بيانات","تحليل المنافسين","تأسيس شركات (بريطانيا)"],
   "cvTitle": "السيرة الذاتية",
   "cvSlots": [
     ("الخبرة العملية","جهات العمل والمسميات والتواريخ بتتضاف هنا. اطلبها وأنا أبعتلك السيرة كاملة PDF."),
     ("التعليم","الشهادات والدورات بتتضاف هنا. اطلبها وأنا أبعتلك السيرة كاملة PDF."),
   ],
   "cvPill": "تُضاف",
   "langTitle": "اللغات",
   "langs": [("العربية","اللغة الأم"),("الإنجليزية","احترافي")],
   "factsTitle": "تفاصيل",
   "facts": [("المقر","الجيزة، مصر"),("الخبرة","13+ سنة"),("ميتا","Meta Tech Provider"),("اللغات","عربي وإنجليزي")],
 },
 "contact": {
   "eyebrow": "تواصل",
   "title": "قولي المشكلة اللي عايز تحلها",
   "lead": "واتساب أسرع طريق توصلني بيه. ابعت اللي محتاجه وأنا هقولك محتاج إيه بالظبط.",
   "cta1": "كلّمني على واتساب",
   "cta2": "ابعت إيميل",
   "rows": [("واتساب","+20 101 202 5650",WA),("الإيميل",EMAIL,"mailto:"+EMAIL),("المكان","الجيزة، مصر",None)],
   "linksTitle": "في مكان تاني",
 },
 "footer": {
   "rights": "جميع الحقوق محفوظة.",
   "built": "الموقع الرسمي — عربي وإنجليزي.",
 },
},
}

# ---------- additions: intro video, data coverage, Academic Startup 2027 ----------
VIDEO = {
 "en": {
   "eyebrow": "Intro",
   "title": "What I do, in one video",
   "lead": "The same introduction in Arabic and English: the services, who they are for, and how to start.",
   "caption": "Services intro · English cut · 4:23",
   "other": "Arabic cut",
 },
 "ar": {
   "eyebrow": "مقدمة",
   "title": "اللي بعمله في فيديو واحد",
   "lead": "نفس المقدمة بالعربي والإنجليزي: الخدمات، ولمين، وإزاي نبدأ.",
   "caption": "مقدمة الخدمات · النسخة العربية · 3:51",
   "other": "النسخة الإنجليزية",
 },
}

DATA2 = {
 "en": {
   "eyebrow": "Data",
   "title": "The data I deliver",
   "lead": "By category and by what you use it for. Coverage runs across LinkedIn, ZoomInfo, Apollo, Facebook, Reddit, e-commerce marketplaces, Shopify and Salla.",
   "rows": [
     ("B2B contact data","Companies, decision makers, roles and work emails for outbound, account-based sales and recruiting. Coverage: LinkedIn, ZoomInfo, Apollo."),
     ("Community and demand signals","What a market asks for, complains about and recommends — for positioning, offer tests and content. Coverage: Facebook groups, Reddit."),
     ("E-commerce and catalogues","Products, prices, variants, stock and reviews, for pricing and assortment decisions. Coverage: Shopify, Salla, marketplaces."),
     ("Local business data","Places, categories, contact details and reviews from map and directory sources."),
     ("Delivery","Excel, CSV or JSON, de-duplicated and ready for your CRM or database."),
   ],
   "coverageLabel": "Coverage",
   "coverage": ["LinkedIn","ZoomInfo","Apollo","Facebook","Reddit","Shopify","Salla","E-commerce marketplaces"],
 },
 "ar": {
   "eyebrow": "البيانات",
   "title": "البيانات اللي بسلّمها",
   "lead": "بالتصنيف وبالاستخدام: البيانات اللي بتوصلها بتغطي لينكد إن، ZoomInfo، Apollo، فيسبوك، Reddit، أسواق التجارة الإلكترونية، شوبيفاي، وسلة.",
   "rows": [
     ("بيانات تواصل للشركات","شركات وصنّاع قرار ومسميات وظيفية وإيميلات شغل للبيع الخارجي والحسابات الكبيرة والتوظيف. التغطية: لينكد إن، ZoomInfo، Apollo."),
     ("إشارات السوق والطلب","السوق بيسأل عن إيه، وبيشتكي من إيه، وبيوصي بإيه — للتموضع واختبار العروض والمحتوى. التغطية: جروبات فيسبوك، Reddit."),
     ("التجارة الإلكترونية والكتالوجات","منتجات وأسعار ومتغيرات ومخزون وتقييمات، لقرارات التسعير والتشكيلة. التغطية: شوبيفاي، سلة، الأسواق."),
     ("بيانات أنشطة محلية","أماكن وتصنيفات وأرقام تواصل وتقييمات من الخرائط والأدلة."),
     ("التسليم","Excel أو CSV أو JSON، من غير تكرار، وجاهزة للـ CRM أو الداتابيز."),
   ],
   "coverageLabel": "التغطية",
   "coverage": ["لينكد إن","ZoomInfo","Apollo","فيسبوك","Reddit","شوبيفاي","سلة","أسواق التجارة الإلكترونية"],
 },
}

ACAD = {
 "en": {
   "eyebrow": "Program · 2027",
   "title": "Academic Startup 2027",
   "lead": "My founder programme: a verified program catalog, a stage-by-stage learning path, and the material to actually apply. Built for students and early founders in Egypt and the region.",
   "facts": [("38","verified programs"),("7","stages"),("2","access tiers"),("2027","programme year")],
   "rows": [
     ("01","Program directory","Grants, cloud credits, accelerators and discounts, each with its official source and the date it was last verified."),
     ("02","Learning path","Seven stages from finding the wedge to fundraising — each with the action, the deliverable and the metric that says it worked."),
     ("03","Investor directory","Investor platforms, pitch references and the data-room checklist."),
     ("04","Book library","Business models, SaaS and marketing libraries, mapped to the stage you are in."),
     ("05","SaaS toolkit","Cash-flow planning, lead-generation tools and investor lists, ready as spreadsheets."),
     ("06","Pitch and financial model","A deck structure and a financial model you fill in, rather than a blank page."),
     ("07","Community and consultation","A WhatsApp channel for programme updates, and consultation access on the paid tiers."),
   ],
   "cta1": "Ask about the programme",
   "cta2": "Join the WhatsApp channel",
   "note": "Access tiers and pricing are quoted on request.",
 },
 "ar": {
   "eyebrow": "برنامج · 2027",
   "title": "Academic Startup 2027",
   "lead": "برنامجي للمؤسسين: كتالوج برامج متحقق منه، مسار تعلم على مراحل، والمواد اللي تخليك تقدّم فعلاً. معمول للطلبة والمؤسسين في أول الطريق في مصر والمنطقة.",
   "facts": [("38","برنامج متحقق منه"),("7","مراحل"),("2","مستويات وصول"),("2027","سنة البرنامج")],
   "rows": [
     ("01","دليل البرامج","منح وكرِدت سحابية ومسرعات وخصومات، وكل واحدة بمصدرها الرسمي وتاريخ آخر تحقق."),
     ("02","مسار التعلم","سبع مراحل من تحديد الفكرة لحد جمع التمويل — كل مرحلة بالخطوة والمخرج والمقياس اللي يقول نجحت."),
     ("03","دليل المستثمرين","منصات المستثمرين ومراجع العروض وقائمة غرفة البيانات."),
     ("04","مكتبة الكتب","مكتبات نماذج العمل وSaaS والتسويق، مربوطة بالمرحلة اللي انت فيها."),
     ("05","أدوات SaaS","تخطيط التدفق النقدي وأدوات توليد الليدز وقوائم المستثمرين، جاهزة كملفات شيت."),
     ("06","العرض والنموذج المالي","هيكل عرض استثماري ونموذج مالي تكمّله، بدل ما تبدأ من صفحة بيضاء."),
     ("07","مجتمع واستشارات","قناة واتساب لتحديثات البرنامج، ووصول للاستشارات في المستويات المدفوعة."),
   ],
   "cta1": "اسأل عن البرنامج",
   "cta2": "انضم لقناة واتساب",
   "note": "مستويات الوصول والأسعار بتتقال عند الطلب.",
 },
}

for _l in ("en", "ar"):
    C[_l]["video"] = VIDEO[_l]
    C[_l]["data"] = DATA2[_l]
    C[_l]["academic"] = ACAD[_l]

# ---------- per-service WhatsApp deep links ----------
# Leave a price as "" until Ahmed confirms it; the message then just names the service.
PRICES = {
    "ads": "",
    "data": "",
    "whatsapp": "",
    "automation": "",
    "ai": "",
    "software": "",
    "company": "",
}

WA_NUMBER = "201012025650"

import urllib.parse as _up

def _svc_msg(lang, title, sid):
    price = PRICES.get(sid, "")
    if lang == "ar":
        msg = f"مرحباً أحمد، عايز أعرف أكتر عن خدمة {title}."
        if price:
            msg += f" السعر: {price}."
        msg += " ابعتلي التفاصيل والخطوات."
    else:
        msg = f"Hi Ahmed, I'd like to know more about {title}."
        if price:
            msg += f" Price: {price}."
        msg += " Please send me the details and the next steps."
    return "https://wa.me/" + WA_NUMBER + "?text=" + _up.quote(msg, safe="")

def service_links(lang):
    out = {}
    for sid, num, title, body, feats, note in C[lang]["services"]["items"]:
        out[sid] = _svc_msg(lang, title, sid)
    return out

# ---------- FAQ + CTA ----------
FAQ = {
 "en": [
   ("What does a project cost?",
    "It depends on the service. Setup work can be a fixed price; consulting is quoted after the audit. Send me what you need on WhatsApp and you get one number, not a range."),
   ("How long does a project take?",
    "The timeline comes with the plan, before anything starts. Small setups and automations are quick; a custom app or platform is measured in weeks."),
   ("Do you work outside Egypt?",
    "Yes. I work remotely with clients in the Gulf and internationally, in Arabic and English."),
   ("Do you run the ads for me?",
    "I audit the ad account, build the structure and the plan, and hand it to your team to execute. Execution stays with your team."),
   ("What do I get at the end?",
    "A working system and a handover: accounts, templates, workflows and documentation are yours."),
   ("Can you work with the tools we already use?",
    "Yes. Make, n8n, ClickUp, the WhatsApp Business API, Shopify, Salla and Zid are all part of the stack I work in."),
 ],
 "ar": [
   ("تكلفة المشروع بتبقى كام؟",
    "على حسب الخدمة: الإعداد ممكن يكون بسعر ثابت، والاستشارات بتتسعّر بعد التدقيق. ابعتلي اللي محتاجه على واتساب وتاخد رقم واحد، مش رينج."),
   ("المشروع بياخد وقت قد إيه؟",
    "المدة بتيجي مع الخطة، قبل ما أي حاجة تبدأ. الإعدادات والأتمتة الصغيرة سريعة، والتطبيق أو المنصة المخصصة بتتقاس بالأسابيع."),
   ("بتشتغل بره مصر؟",
    "أيوه. بشتغل عن بعد مع عملاء في الخليج وخارجها، بالعربي والإنجليزي."),
   ("انت اللي بتنفذ الإعلانات؟",
    "أنا بفحص الحساب الإعلاني، وببني الهيكل والخطة، وبسلمها لفريقك ينفذها. التنفيذ بيفضل مع فريقك."),
   ("باخد إيه في الآخر؟",
    "نظام شغال وتسليم كامل: الحسابات والقوالب وسير العمل والتوثيق بتاعتك."),
   ("تقدر تشتغل على الأدوات اللي بنستخدمها؟",
    "أيوه. Make وn8n وClickUp وواتساب بزنس API وشوبيفاي وسلة وZid كلهم من ضمن الأدوات اللي بشتغل بيها."),
 ],
}

CTA = {
 "en": {
   "title": "Not sure which one you need?",
   "lead": "Send one message describing the problem. I will tell you which service fits, and what it takes.",
   "button": "Message me on WhatsApp",
   "servicesCta": "Ask about this service",
 },
 "ar": {
   "title": "مش عارف محتاج إيه؟",
   "lead": "ابعت رسالة واحدة توصف فيها المشكلة. أنا أقولك الخدمة المناسبة، ومحتاجة إيه.",
   "button": "كلّمني على واتساب",
   "servicesCta": "اسأل عن الخدمة دي",
 },
}
for _l in ("en", "ar"):
    C[_l]["faq"] = FAQ[_l]
    C[_l]["cta"] = CTA[_l]
for _l, _e, _t in (("en", "Questions", "What clients ask before we start"), ("ar", "أسئلة", "اللي بيتسأل قبل ما نبدأ")):
    C[_l]["faq_eyebrow"] = _e
    C[_l]["faq_title"] = _t

# ---------- packages (from the Dec 7 build; prices withheld until confirmed) ----------
PKG = {
 "en": {
   "eyebrow": "Packages",
   "title": "Fixed-scope packages",
   "lead": "The same work, sold as a package instead of an open project. Ask for the current price of any of them on WhatsApp.",
   "items": [
     ("WhatsApp Business API setup", "Full API integration for your business, ready to use."),
     ("AI chatbot development", "An AI-powered chatbot for customer service and qualification."),
     ("Automation package", "Automate the process from the first lead to the sale."),
     ("Security audit", "A security assessment of your systems with a written report and recommendations."),
     ("24/7 technical support", "Round-the-clock technical help for any system you run."),
     ("Premium consultation", "A focused consultation on growth, ads or the automation stack."),
   ],
   "cta": "Ask for the price",
 },
 "ar": {
   "eyebrow": "الباقات",
   "title": "باقات بنطاق ثابت",
   "lead": "نفس الشغل، بس كباقة بسعر واضح بدل مشروع مفتوح. اطلب سعر أي باقة على واتساب.",
   "items": [
     ("إعداد واتساب بزنس API", "تكامل كامل لواجهة واتساب بزنس لعملك، جاهز للاستخدام."),
     ("تطوير روبوت دردشة ذكي", "روبوت مدعوم بالذكاء الاصطناعي لخدمة العملاء وفلترة الاستفسارات."),
     ("باقة الأتمتة", "أتمتة العملية من أول ليد لحد البيع."),
     ("تدقيق أمني", "تقييم أمني لأنظمتك مع تقرير مكتوب وتوصيات."),
     ("دعم فني 24/7", "مساعدة تقنية على مدار الساعة لأي نظام شغال عندك."),
     ("استشارة متميزة", "جلسة مركزة على النمو أو الإعلانات أو منظومة الأتمتة."),
   ],
   "cta": "اطلب السعر",
 },
}
for _l in ("en", "ar"):
    C[_l]["pkg"] = PKG[_l]

# ---------- real estate, digital store, property submission ----------
RE = {
 "en": {
   "eyebrow": "For real estate",
   "title": "Real estate, with the follow-up automated",
   "lead": "For brokers, owners and agencies: the enquiries come in on WhatsApp, and the system answers, qualifies and follows up while you are out showing a property.",
   "items": [
     ("Lead capture and qualification", "Enquiries from WhatsApp and the listing pages are captured, qualified by budget, area and intent, then routed to the right agent."),
     ("Follow-up sequences", "Automated follow-up that keeps a buyer warm for weeks without anyone remembering to send the message."),
     ("Listing broadcasts", "New listings go out to the buyers whose criteria match, instead of to everyone on the list."),
     ("CRM and calendar", "Properties, clients, offers and viewings in one place, with reminders so a viewing is never missed."),
   ],
   "note": "The CRM behind this is Safqa, an Android app I built for real-estate brokers.",
   "cta": "Talk about real estate",
 },
 "ar": {
   "eyebrow": "للعقارات",
   "title": "العقارات، والمتابعة شغالة لوحدها",
   "lead": "للسامسة والمالكين والشركات: الاستفسارات بتيجي على واتساب، والنظام بيرد ويفلتر ويتابع وانت بره بتوري وحدة.",
   "items": [
     ("استقبال وتأهيل الليدز", "الاستفسارات من واتساب وصفحات العرض بتتسجل وتتأهل حسب الميزانية والمنطقة والجدية، وتتحول للمسؤول المناسب."),
     ("سلاسل متابعة", "متابعة أوتوماتيك بتخلي المشتري ساخن لأسابيع من غير ما حد يفتكر يبعت رسالة."),
     ("بث العروض الجديدة", "العروض الجديدة بتوصل للمشترين اللي مواصفاتهم مطابقة، مش لكل القائمة."),
     ("CRM وتقويم", "عقارات وعملاء وعروض ومعاينات في مكان واحد، مع تنبيهات عشان ما تفوتش معاينة."),
   ],
   "note": "الـ CRM اللي ورا ده اسمه Safqa، تطبيق أندرويد بنيته لسماسرة العقارات.",
   "cta": "كلّمني عن العقارات",
 },
}

STORE = {
 "en": {
   "eyebrow": "Store",
   "title": "Digital products",
   "lead": "Guides, templates and tools I sell on their own, for people who want to run the work themselves.",
   "items": [
     ("Business models library", "The super guides and the business-model almanac, in one library."),
     ("Audit templates", "The checks I run on an ad account or a funnel, written as a template you fill in."),
     ("Content calendar", "A planning sheet for a month of posts, with the angles already mapped."),
     ("ChatixPro Sender", "The Windows app that sends WhatsApp messages to a list. It asks for a serial the first time it runs, and the serial comes from Ahmed."),
     ("ID Extractor", "The browser extension and Android app that collect comment and member IDs."),
     ("Setup templates", "WhatsApp API, chatbot and automation setups, documented step by step."),
   ],
   "cta": "Ask what is available",
 },
 "ar": {
   "eyebrow": "المتجر",
   "title": "منتجات رقمية",
   "lead": "أدلة وقوالب وأدوات ببيعها لوحدها، للناس اللي عايزة تنفذ الشغل بنفسها.",
   "items": [
     ("مكتبة نماذج العمل", "الأدلة الكبيرة وموسوعة نماذج العمل في مكتبة واحدة."),
     ("قوالب التدقيق", "الفحوصات اللي بعملها على حساب إعلاني أو فانل، مكتوبة كقالب تكمله."),
     ("تقويم المحتوى", "شيت تخطيط لشهر من البوستات، والزوايا متحددة مقدماً."),
     ("ChatixPro Sender", "برنامج ويندوز بيبعت رسايل واتساب لقائمة أرقام. بيطلب سيريال أول مرة يشتغل، والسيريال من أحمد."),
     ("ID Extractor", "إكستنشن كروم وتطبيق أندرويد بيجمعوا آي دي المعلّقين والأعضاء."),
     ("قوالب الإعداد", "إعدادات واتساب API والروبوتات والأتمتة، موثقة خطوة بخطوة."),
   ],
   "cta": "اسأل المتاح إيه",
 },
}

FORM = {
 "en": {
   "eyebrow": "List a property",
   "title": "Send me a property",
   "lead": "Fill this in and it opens WhatsApp with everything written out — you only press send. Photos and documents can be attached in the same chat.",
   "fields": [("ptype","Property type"),("area","Area (m²)"),("price","Asking price"),("beds","Bedrooms"),("baths","Bathrooms"),("loc","Location"),("contact","Your name and number"),("notes","Anything else")],
   "types": ["Apartment","Villa","Office","Commercial","Land"],
   "button": "Send on WhatsApp",
   "note": "Nothing is stored on this site; the message goes straight to his WhatsApp.",
 },
 "ar": {
   "eyebrow": "اعرض عقار",
   "title": "ابعتلي عقار",
   "lead": "املا البيانات وهيفتح واتساب وكل حاجة مكتوبة — انت بس تدوس إرسال. الصور والمستندات تبعتها في نفس المحادثة.",
   "fields": [("ptype","نوع العقار"),("area","المساحة (م²)"),("price","السعر المطلوب"),("beds","غرف النوم"),("baths","الحمامات"),("loc","الموقع"),("contact","اسمك ورقمك"),("notes","أي تفاصيل تانية")],
   "types": ["شقة","فيلا","مكتب","تجاري","أرض"],
   "button": "ابعت على واتساب",
   "note": "مفيش أي بيانات بتتخزن على الموقع؛ الرسالة بتروح على واتساب بتاعه مباشرة.",
 },
}
for _l in ("en", "ar"):
    C[_l]["re"] = RE[_l]
    C[_l]["store"] = STORE[_l]
    C[_l]["form"] = FORM[_l]

# ---------- social row (verified flag controls what renders) ----------
SOCIAL = [
    ("LinkedIn",  "https://www.linkedin.com/in/ahmed-mo-kireldin", True),
    ("YouTube",   "https://youtube.com/@ahmedmokireldin", True),
    ("TikTok",    "https://tiktok.com/@ahmedmokireldin", True),
    ("WhatsApp",  "https://wa.me/201012025650", True),
    ("WhatsApp channel", "https://whatsapp.com/channel/0029VbDooCVB4hdLbJFCgW0L", True),
    # awaiting his confirmed URLs before these go live
    ("Facebook",  "https://www.facebook.com/ahmedmokireldin", True),
    ("Instagram", "https://www.instagram.com/ahmedmokireldin", True),
    ("Threads",   "https://www.threads.net/@ahmedmokireldin", True),
    ("Telegram",  "https://t.me/ahmedmokireldin", True),
]

# ---------- programs / accelerators ----------
PROG = {
 "en": {
   "eyebrow": "Programs & funding",
   "creditsLabel": "Credits these programs give",
   "creditsNote": "Each amount is the figure the program publishes on its own page, checked on 23 December 2026. Tap a card to open that page.",
   "title": "Programs worth applying to",
   "lead": "Cloud credits, grants, accelerators and discounts — filtered by what they give and who they take. Open any one to see the facts, then ask me about it on WhatsApp.",
   "filters": ["All", "Credits", "Grants", "Accelerators"],
   "all": "All programs",
   "detail": {"provider": "Provider", "funding": "What you get", "deadline": "Deadline / status", "stage": "Who it is for", "verified": "Last verified"},
   "cta": "Ask about this program",
   "close": "Close",
   "count": "programs",
   "note": "Compiled from each program's own official page. Ask me which one fits your stage.",
 },
 "ar": {
   "eyebrow": "برامج وتمويل",
   "creditsLabel": "الاعتمادات اللي بتقدمها البرامج دي",
   "creditsNote": "كل رقم هنا هو اللي البرنامج بينشره على صفحته، اتأكدت منه يوم 23 ديسمبر 2026. دوس على أي بطاقة تفتح صفحة البرنامج.",
   "title": "برامج تستاهل التقديم",
   "lead": "كرِدت سحابية ومنح ومسرعات وخصومات — مفلترة باللي بتقدمه ولمين. افتح أي برنامج تشوف الحقائق، وبعدها اسألني عنه على واتساب.",
   "filters": ["الكل", "كرِدت", "منح", "مسرعات"],
   "all": "كل البرامج",
   "detail": {"provider": "الجهة", "funding": "اللي بتاخده", "deadline": "الموعد / الحالة", "stage": "لمين", "verified": "آخر تحقق"},
   "cta": "اسأل عن البرنامج",
   "close": "إغلاق",
   "count": "برنامج",
   "note": "مجموعة من الصفحة الرسمية لكل برنامج. اسألني أنهي واحد يناسب مرحلتك.",
 },
}
TESTIMONIALS = {"en": {"eyebrow": "Clients", "title": "What clients say"}, "ar": {"eyebrow": "عملاء", "title": "العملاء بيقولوا إيه"}}
for _l in ("en", "ar"):
    C[_l]["prog"] = PROG[_l]
    C[_l]["testi"] = TESTIMONIALS[_l]

# ---------- proof band (only verifiable items) ----------
PROOF = {
 "en": {
   "eyebrow": "Why me",
   "title": "What you can check",
   "lead": "No client counts and no percentages. These are things you can verify yourself.",
   "items": [
     ("Meta Tech Provider", "Meta Tech Provider status for several client accounts and for the company, stated by Ahmed."),
     ("13+ years", "Growth marketing, media buying, SEO, automation and software, in that order."),
     ("Software I built", "PrintControl (Windows), MarketScout (desktop), Data-Pro (internal), Call Book (Android), the Hermes console (self-hosted)."),
     ("Platforms I work on", "Meta and TikTok ads, WhatsApp Business API, LinkedIn and ZoomInfo data, Shopify and Salla stores, Make and n8n."),
   ],
   "platformsLabel": "Official marks of the platforms in the work",
   "toolsLabel": "The platforms I build on",
   "row1": [("meta", "Meta"), ("tiktok", "TikTok"), ("linkedin", "LinkedIn"), ("whatsapp", "WhatsApp Business API"), ("shopify", "Shopify")],
   "row2": [("meta", "Meta Developer"), ("linkedin", "LinkedIn Developer"), ("reddit", "Reddit Developer"), ("supabase", "Supabase"), ("img:assets/brands/sendpulse.png", "SendPulse"), ("make", "Make"), ("n8n", "n8n"), ("clickup", "ClickUp"), ("perplexity", "Perplexity")],
 },
 "ar": {
   "eyebrow": "ليه أنا",
   "title": "حاجات تقدر تتأكد منها",
   "lead": "مفيش أعداد عملاء ولا نسب مئوية. دي حاجات تقدر تتحقق منها بنفسك.",
   "items": [
     ("Meta Tech Provider", "صفة Meta Tech Provider لعدة حسابات عملاء وللشركة، بكلام أحمد نفسه."),
     ("13+ سنة", "تسويق نمو وميديا باينج وSEO وأتمتة وبرمجيات، بالترتيب ده."),
     ("برمجيات بنيتها", "PrintControl (ويندوز)، MarketScout (سطح مكتب)، Data-Pro (داخلي)، Call Book (أندرويد)، وكونسول Hermes (على سيرفرك)."),
     ("منصات بشتغل عليها", "إعلانات ميتا وتيك توك، واتساب بزنس API، بيانات لينكد إن وZoomInfo، متاجر شوبيفاي وسلة، وMake وn8n."),
   ],
   "platformsLabel": "العلامات الرسمية للمنصات اللي بشتغل عليها",
   "toolsLabel": "المنصات اللي ببني عليها",
   "row1": [("meta", "ميتا"), ("tiktok", "تيك توك"), ("linkedin", "لينكد إن"), ("whatsapp", "واتساب بزنس API"), ("shopify", "شوبيفاي")],
   "row2": [("meta", "Meta Developer"), ("linkedin", "LinkedIn Developer"), ("reddit", "Reddit Developer"), ("supabase", "Supabase"), ("img:assets/brands/sendpulse.png", "SendPulse"), ("make", "Make"), ("n8n", "n8n"), ("clickup", "ClickUp"), ("perplexity", "Perplexity")],
 },
}
for _l in ("en", "ar"):
    C[_l]["proof"] = PROOF[_l]

PROJ_PAGE = {
    "en": {
        "allWork": "Work", "home": "Home", "workLead": "One page per product: what it is for, what it does, and how to get it. Everything here comes from the product itself.",
        "problem": "What it is for", "audience": "Who it is for", "does": "What it does",
        "screens": "Screens", "permissions": "Permissions it asks for",
        "package": "Package", "version": "Version", "released": "Released", "requires": "Requires",
        "repo": "Open the repository",
        "videoTitle": "Watch it", "videoLead": "A walk through the app, on its own screens.",
    },
    "ar": {
        "allWork": "أعمالي", "home": "الرئيسية", "workLead": "صفحة لكل منتج: ليه معمول، بيعمل إيه، وإزاي تحصل عليه. كل حاجة هنا من المنتج نفسه.",
        "problem": "معمول ليه", "audience": "لمين", "does": "بيعمل إيه",
        "screens": "شاشات", "permissions": "الصلاحيات اللي بيطلبها",
        "package": "اسم الحزمة", "version": "الإصدار", "released": "تاريخ الإصدار", "requires": "بيحتاج",
        "repo": "افتح المستودع",
        "videoTitle": "شاهده", "videoLead": "جولة في التطبيق على شاشاته الحقيقية.",
    },
}
for _l in ("en", "ar"):
    C[_l]["proj_page"] = PROJ_PAGE[_l]
