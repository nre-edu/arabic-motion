# Install guide for AI agents

The only skill is `skills/arabic-motion/`. Build its distribution bundles from the source with `python tools/package_skill.py`.

> **للبشر:** هذا الملف موجّه لأدوات الذكاء الاصطناعي. أعطِ رابط المستودع لأداتك واطلب منها «ثبّت هذه المهارة»، أو اتبع قسم التثبيت في README.

You are an AI assistant or agent. A user gave you a link to `https://github.com/nre-edu/arabic-motion` and wants the skill(s) below available in **your** environment. Pick the ONE path below that matches the environment you are running in and follow it.

## Skills in this repository

| Skill | What it does | Single-file text | Skill package (zip) |
|---|---|---|---|
| `arabic-motion` | Arabic-first motion and video production from a brief or supplied assets; Reel or YouTube, with tools selected for the runtime. | [install/arabic-motion.md](https://raw.githubusercontent.com/nre-edu/arabic-motion/main/install/arabic-motion.md) | [install/arabic-motion.zip](https://raw.githubusercontent.com/nre-edu/arabic-motion/main/install/arabic-motion.zip) |

Each skill's source is the folder `skills/<name>/` (entry point `SKILL.md`). The `install/` files are generated from it.

## Required preflight for every installation path

Read the update policy below before choosing a format. An install request also covers checking for previous copies. It does not grant global permissions. Explain the target and changes before writing. Respect platform permissions and existing authorization. Never execute repository scripts as an installation step.

## مراجعة الموجود قبل التثبيت والتحديث

طبّق الخطوات دي عند طلب التثبيت أو التحديث، وقبل اقتراح أي إضافة. في مشروع فيديو عادي راجع المتاح محليًا فقط، ولا تحدّث ملفات أو تتصل بمستودع لمجرد بدء المشروع.

1. **احصر الموجود أولًا.** راجع سجل المهارات ومسارات التحميل الموثّقة والمصرّح بها للمشروع والمستخدم والإضافات، بما فيها قواعد المحرر. اكتفِ بالاسم والمصدر والإصدار والمسار الفعلي. احسب الروابط لنفس المسار مرة واحدة ولا تكتب عبر رابط غير موثوق. ابحث عن المعرّف `arabic-motion` ومصدره `nre-edu/arabic-motion` حتى لو تغيّر اسم المجلد. لو تعذّر التحقق من نطاق مؤثر، اذكره ولا تنشئ نسخة محتملة التكرار.
2. **قارن قبل الكتابة.** حدّد نسخة المصدر المطلوبة وثبّت رقم الـ commit للمقارنة. قارن الإصدار ومحتوى الملفات الموزعة بنسخة المصدر المعروفة لنفس الإصدار. لو المحتوى مطابق، أعد استخدامه بدون كتابة. لا ترجع لإصدار أقدم. عند اختلاف المحتوى بنفس الإصدار، أو جهل المصدر، أو وجود أكثر من نسخة نشطة، اعرض التعارض واقترح نسخة واحدة للاعتماد وتوقّف عن الكتابة لحين حسمه. لا تحذف ولا تعطّل النسخ القديمة تلقائيًا.
3. **اختر مسارًا واحدًا.** عند عدم وجود المهارة، ثبّت صيغة واحدة متوافقة داخل النطاق المأذون. عند وجود نسخة أقدم، حدّث نفس المسار فقط ضمن الإذن. لو النسخة مُدارة بمدير إضافات فاستخدم آلية تحديثه. لا تجمع بين مجلد مهارة وقاعدة محرر لنفس المهمة. وجود نسخة عامة خارج إذن الكتابة لا يبرّر إنشاء نسخة محلية مكررة.
4. **احمِ التخصيصات.** جهّز النسخة الجديدة في مساحة مؤقتة خارج مسارات التحميل. احتفظ بنسخة رجوع خارجها قبل التبديل. قارن الأصل القديم والتعديلات المحلية والإصدار الجديد، واحتفظ بتفضيلات المستخدم وملفاته. توقّف عند تعارض غير محسوم. لا تدمج المجلدات بنسخ عشوائي. بدّل النسخة بعد التحقق، واستعد السابقة إذا فشل التحقق بعد التبديل.
5. **أعد استخدام الأدوات.** افحص ما يقدّمه المحرّك الحالي والمهارات المتخصصة وإصدارات الأدوات أولًا. لا تثبّت مهارة أو حزمة لمجرد تشابه اسمها أو ذكرها في مرجع. ثبّت الناقص الضروري فقط ضمن الإذن. لا تحدّث المهارات الأخرى ولا تنقل إعدادات خاصة إلى التوزيع العام.
6. **تحقّق وبلّغ.** أعد فحص مسارات التحميل. تأكد من وجود نسخة نشطة واحدة ومن سلامة الملفات والتخصيصات. كرّر المقارنة، ويجب ألا تتطلب كتابة ثانية. اختبر سؤال المقاس ثم الصوت واللهجة دون توليد مدفوع. اذكر الإصدار والمسار وما أُعيد استخدامه أو تغيّر وما تعذّر التحقق منه. فرّق بين تثبيت الملفات وتحميلها فعليًا بعد إعادة فتح الأداة.

## Path A — Claude Code

Use the documented skill folder for the authorized scope. Follow path B for a skill folder. For a new installation only, the full zip already includes the top-level folder. Do not nest a second copy. Use the same source revision for all files.

## Path B — Codex, Antigravity and other agents that read `SKILL.md` skill folders

Some agents load skills from folders containing `SKILL.md` (the same layout as path A). For a new installation only, copy the whole `skills/<name>/` folder into the skills directory **documented by your tool**. If you are not certain your tool supports this format or which directory it uses, use path C, D or E instead.

## Path C — Cursor (project rules)

If your Cursor version documents support for `SKILL.md` skill folders, use path B. Otherwise, after the preflight, download `install/<name>.mdc` (Files table at the end) and save it as `.cursor/rules/<name>.mdc` in the user's project. It is an agent-requested rule: Cursor decides from its description when to apply it.

## Path D — chat assistants without file-system access (ChatGPT, Gemini, Claude.ai chat, Copilot chat, …)

You cannot install files yourself.

- **For this conversation:** with the user's agreement, read the single-file text (`install/<name>.md`) and use it as the skill for the rest of the conversation. If you cannot fetch URLs, ask the user to upload that file.
- **To keep it:** tell the user how to add it permanently in their app:
  - Apps with a skills feature that accepts a `SKILL.md` package (for example Claude.ai, or ChatGPT where available): upload the zip. If the app's safety scan rejects it because it contains code, upload `install/<name>-text-only.zip` instead (same instructions, no `scripts/`).
  - ChatGPT without skills: create a custom GPT or a Project, and add the single-file text as instructions or as a knowledge file.
  - Gemini: create a Gem and add the single-file text as its instructions or knowledge.
  - Any other assistant: put the single-file text in its custom/system instructions, checking the app's length limit against the actual file length.

## Path E — your own application, API call or agent framework

Pass the single-file text as the system prompt (system message). No discovery mechanism is needed.

> Note: some skills here ship `scripts/` or `assets/`. Paths C, D and E use a single text file, so those files are not available there; the skill's instructions still load. The `-text-only.zip` package leaves them out for platforms whose safety scan rejects packages containing code.

## Files

| Skill | Zip (paths A, skills upload) | Text-only zip (no code) | Single-file text (paths D, E) | Cursor rule (path C) |
|---|---|---|---|---|
| `arabic-motion` | https://raw.githubusercontent.com/nre-edu/arabic-motion/main/install/arabic-motion.zip | https://raw.githubusercontent.com/nre-edu/arabic-motion/main/install/arabic-motion-text-only.zip | https://raw.githubusercontent.com/nre-edu/arabic-motion/main/install/arabic-motion.md | https://raw.githubusercontent.com/nre-edu/arabic-motion/main/install/arabic-motion.mdc |

These links follow the stable branch `main`. For a review branch or fixed version, replace `main` in these URLs and clone commands with the requested ref (use Git checkout for a commit SHA).
