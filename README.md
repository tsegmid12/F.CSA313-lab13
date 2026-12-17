# Лаб 13: Автомат тест үүсгэлт

**Овог нэр:** Э.Цэгмид  
**Оюутны код:** B232270107

## Төслийн зорилго

`calc.py` модулийн дөрвөн функцийг модуль docstring-д заасан спецификацийн дагуу автомат тестээр шалгана.

- `letter_grade(score)`
- `gpa(scores)`
- `scholarship(gpa_val, credits, has_violation)`
- `total_score(att, lab, quiz1, quiz2, exam)`

**Чухал:** `calc.py`-г зориудаар өөрчлөхгүй. Түүний `total_score` функцэд байгаа lab онооны дээд хязгаарын алдаа нь тестээр илрүүлэх ёстой defect юм.

## Файлын бүтэц

```text
F.CSA313-lab13/
├── .env.example
├── .gitignore
├── calc.py
├── requirements.txt
├── pyproject.toml
├── covpct.py
├── README.md
├── examples/
│   ├── check_sdk_evidence.py
│   ├── run_copilot_sdk.py
│   ├── run_openai_sdk.py
│   └── sdk_common.py
├── prompts/
│   ├── ai1.md
│   ├── ai2.md
│   ├── claude-run.md
│   └── gpt6-run.md
├── tests_pynguin/
│   └── test_calc.py
├── tests_hypothesis/
│   └── test_properties.py
├── tests_ai1/
│   └── test_boundary_contracts.py
├── tests_ai2/
│   └── test_spec_and_missing_branches.py
├── tests_ai_gpt6/
│   └── test_spec_contracts.py
├── tests_ai_claude/
│   └── calc.py
└── results/
    ├── pynguin-run.txt
    ├── pytest-pynguin.txt
    ├── pytest-hypothesis.txt
    ├── hypothesis-bug.txt
    ├── ai-gpt6-run.txt
    ├── ai-claude-run.txt
    ├── pytest-ai1-before.txt
    ├── pytest-ai1-after.txt
    ├── pytest-ai2-before.txt
    ├── pytest-ai2-after.txt
    ├── full-pytest.txt
    └── coverage JSON болон хувь тооцоолсон тайлангууд
```

> Claude-ийн тестийн файл анхны run-ийн нотолгоотой ижил замтай байлгахын тулд `tests_ai_claude/calc.py` нэрээр хадгалагдсан. Иймээс уг файлыг pytest-д directory discovery-оор бус, яг файлын замаар зааж ажиллуулна.

## Шинэ орчинд ажиллуулах

Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Бүх тестийн багцыг ажиллуулах:

```powershell
.\.venv\Scripts\python.exe -m pytest tests_pynguin tests_hypothesis tests_ai1 tests_ai2 tests_ai_gpt6 tests_ai_claude/calc.py -v
```

Suite бүрийг тусад нь ажиллуулах:

```powershell
.\.venv\Scripts\python.exe -m pytest tests_pynguin -v
.\.venv\Scripts\python.exe -m pytest tests_hypothesis -v
.\.venv\Scripts\python.exe -m pytest tests_ai1 -v
.\.venv\Scripts\python.exe -m pytest tests_ai2 -v
.\.venv\Scripts\python.exe -m pytest tests_ai_gpt6 -v
.\.venv\Scripts\python.exe -m pytest tests_ai_claude/calc.py -v -rxX
```

Coverage тайлан үүсгэх жишээ:

```powershell
.\.venv\Scripts\python.exe -m pytest tests_pynguin --cov=calc --cov-branch --cov-report=term --cov-report=json:results/cov-pynguin.json
.\.venv\Scripts\python.exe -m pytest tests_hypothesis --cov=calc --cov-branch --cov-report=term --cov-report=json:results/cov-hypothesis.json
.\.venv\Scripts\python.exe -m pytest tests_ai_gpt6 --cov=calc --cov-branch --cov-report=term --cov-report=json:results/cov-gpt6.json
.\.venv\Scripts\python.exe -m pytest tests_ai_claude/calc.py --cov=calc --cov-branch --cov-report=term --cov-report=json:results/cov-claude.json
```

Coverage-ийн одоогийн хадгалсан хэмжилтүүд Python-ийн өөр өөр орчинд хийгдсэн тул шинэ орчинд дахин ажиллуулахад тоон үр дүн бага зэрэг өөр байж болно. Хуучин log-ийг шинэ run-ийн үр дүн мэтээр тайлбарлаж болохгүй.

## Хэсэг A — Pynguin

Pynguin-ийн үүсгэсэн тест: `tests_pynguin/test_calc.py`.

Хадгалсан pytest үр дүн:

- 27 тест цуглуулсан.
- 26 passed, 1 xfailed.
- Line coverage: 97.4%.
- Branch coverage: 96.7%.

Pynguin нь одоогийн хэрэгжүүлэлтийн зан төлөвт тулгуурлан тест үүсгэдэг. Өндөр coverage авсан нь спецификацийн бүх алдааг заавал илрүүлнэ гэсэн үг биш. Энэ туршилтаар lab-ийн 40–50 мужийн зөрчлийг илрүүлээгүй.

Нотолгоо: `results/pynguin-run.txt`, `results/pytest-pynguin.txt`, `results/cov-pynguin.json`.

## Хэсэг B — Hypothesis

Hypothesis property-based тестүүд: `tests_hypothesis/test_properties.py`.

Тестүүд valid/invalid domain, GPA-ийн муж, scholarship-ийн шийдвэрийн нөхцөл, total_score-ийн онооны талбарууд, boundary болон invariant шинжүүдийг шалгана.

Хадгалсан pytest үр дүн:

- 17 тест цуглуулсан.
- 14 passed, 1 skipped, 2 xfailed.
- Line coverage: 100.0%.
- Branch coverage: 100.0%.

Hypothesis нь `total_score`-ийн lab онооны алдааг багасгасан counterexample-ээр илрүүлсэн: lab=41 нь docstring-ийн 0–40 хязгаараас давсан ч implementation зөвшөөрдөг.

Нотолгоо: `results/hypothesis-bug.txt`, `results/pytest-hypothesis.txt`, `results/cov-hypothesis.json`.

## Хэсэг C — Хоёр өөр AI-ийн тест үүсгэлт

### AI 1: OpenAI ChatGPT GPT-6

- Model: GPT-6.
- Run date: 2026-12-17.
- Тест: `tests_ai_gpt6/test_spec_contracts.py`.
- Prompt/provenance: `prompts/gpt6-run.md`.
- Pytest log: `results/ai-gpt6-run.txt`.
- Орчин: Python 3.14.3, pytest 8.4.2.
- Үр дүн: 34 тест цуглуулж, 32 passed, 2 xfailed, 0 failed.

Хоёр XFAIL нь lab-ийн дээд хязгаарын defect-ийг шалгана. `prompts/gpt6-run.md` дахь орчны мэдээлэл нь хадгалсан pytest log-той тааруулсан.

### AI 2: Anthropic Claude Sonnet 5.5

- Provider: Anthropic.
- Model: Claude Sonnet 5.5.
- Run date/time: 2026-12-17, ойролцоогоор 10:08 (UTC+08:00); хэрэглэгчийн мэдээлсэн хугацаа.
- Тест: `tests_ai_claude/calc.py`.
- Prompt/provenance: `prompts/claude-run.md`.
- Pytest log: `results/ai-claude-run.txt`.
- Орчин: Python 3.14.3, pytest 8.4.2 (хадгалсан log-оос).
- Үр дүн: 142 тест цуглуулж, 138 passed, 4 xfailed, 0 failed.

Claude-ийн дөрвөн XFAIL нь lab-ийн 40 гэсэн дээд хязгаар ба implementation-ийн 50 гэсэн хязгаарын зөрчлийг, мөн нийт оноо 100-аас хэтрэх боломжийг шалгана. Prompt болон тестийн artifact хадгалагдсан. Raw assistant response тусдаа файл хэлбэрээр архивлагдаагүй тул `tests_ai_claude/calc.py`-г үүсгэсэн кодын artifact гэж үзэх бөгөөд хадгалагдаагүй transcript-ийг зохиомлоор нөхөөгүй.

### AI-ийн үр дүнгийн харьцуулалт

| Үзүүлэлт | GPT-6 | Claude Sonnet 5.5 |
|---|---:|---:|
| Цуглуулсан тест | 34 | 142 |
| Passed | 32 | 138 |
| Xfailed | 2 | 4 |
| Failed | 0 | 0 |
| Илрүүлсэн нийтлэг defect | lab 40/50 зөрүү | lab 40/50 зөрүү |
| Coverage | Шинэ run-ийн JSON одоогоор хадгалагдаагүй | Шинэ run-ийн JSON одоогоор хадгалагдаагүй |

Тестийн тоо олон байх нь дангаараа тестийн чанар өндөр гэсэн үг биш. Хоёр багцын assertion-уудыг docstring спецификацитай тулгаж, XFAIL шалтгааныг шалгах хэрэгтэй. GPT-6 болон Claude-ийн coverage JSON одоогоор байхгүй тул тэдгээрийн line/branch coverage-ийг хооронд нь тоогоор харьцуулаагүй.

### Өмнөх AI1/AI2 багцын coverage туршилт

`tests_ai1/` болон `tests_ai2/` нь өмнөх coverage-before/after туршилтад ашигласан тестийн багцууд. `prompts/ai1.md`, `prompts/ai2.md` нь retrospective тэмдэглэл бөгөөд эх prompt/raw response болон provider/model attribution баталгаажаагүй. Иймээс эдгээрийг GPT-6, Claude-ийн баталгаатай run гэж тооцохгүй. Харин хадгалагдсан coverage хэмжилтийг дараах байдлаар тайлагнана.

| Suite | Өмнөх line % | Дараах line % | Өмнөх branch % | Дараах branch % |
|---|---:|---:|---:|---:|
| AI1 legacy | 38.5 | 89.7 | 23.3 | 86.7 |
| AI2 legacy | 84.6 | 94.9 | 83.3 | 93.3 |

Эдгээр хувь нь `results/cov-ai1-before.json`, `cov-ai1-after.json`, `cov-ai2-before.json`, `cov-ai2-after.json` файлуудын хэмжилттэй таарна. AI1/AI2-ийн хуучин suite-ийн үр дүн нь GPT-6/Claude-ийн шинэ run-үүдийн coverage биш юм.

## Илэрсэн defect ба тестийн тайлбар

**D1 — `total_score` функцийн lab дээд хязгаарын алдаа**

- Спецификаци: lab оноо 0–40.
- Implementation: `if lab < 0 or lab > 50` гэж шалгадаг.
- Үр дагавар: 40-өөс их, 50 хүртэлх lab оноог буруу зөвшөөрнө.
- Жишээ: `total_score(10, 50, 10, 10, 30)` нь 110 буцаана.
- Зөв хүлээгдэж буй үйлдэл: lab 40-өөс их үед `ValueError` шидэх.
- Авсан арга хэмжээ: `calc.py`-г өөрчлөөгүй; defect илрүүлэх тестүүдийг `xfail(strict=True)`-ээр тэмдэглэсэн.

XFAIL нь AI буруу зөвлөгөө өгсөн гэсэн нотолгоо биш. Энэ нь тестийн хүлээлт ба бодит implementation-ийн зөрүүг ил тод харуулж байгаа хэрэг. Одоогийн хадгалсан AI run-үүдээс AI-ийн буруу санал гэж нотлогдсон тусдаа жишээ бүртгэгдээгүй.

## Нэгдсэн туршилтын төлөв

`results/full-pytest.txt` нь GPT-6 болон Claude-ийн шинэ тестүүдийг нэмэхээс өмнөх хуучин нэгдсэн run юм:

- 91 тест цуглуулсан.
- 83 passed, 1 skipped, 7 xfailed.

Энэ log-ийг шинэ бүх suite-ийн эцсийн баталгаажуулалт гэж үзэхгүй. Шинэ бүх багцыг нэг дор шалгахын тулд дээрх **Бүх тестийн багцыг ажиллуулах** командыг ажиллуулж, шинэ output-ийг `results/full-pytest.txt` болгон хадгална. Одоогоор GPT-6 ба Claude-ийн үр дүн тус тусдаа хадгалагдсан; тэдгээрийг хамтад нь ажиллуулсан шинэ log байхгүй.

## Дүгнэлт

1. Pynguin 97.4% line, 96.7% branch coverage авсан ч lab-ийн 40–50 мужийн defect-ийг илрүүлээгүй.
2. Hypothesis property-based generation болон counterexample shrinking ашиглан lab=41 зөрчлийг илрүүлсэн.
3. GPT-6 болон Claude Sonnet 5.5-аар тус тусдаа тест үүсгэж ажиллуулсан; хоёр run хоёулаа 0 failed бөгөөд мэдэгдэж буй defect-ийг strict XFAIL хэлбэрээр ил болгосон.
4. Claude-ийн тестийн тоо GPT-6-аас их боловч тестийн тоо нь дангаараа чанарын хэмжүүр биш. Assertion-ийн спецификацитай нийцэл, boundary coverage, decision coverage, mutation үр дүнг хамтад нь үнэлэх шаардлагатай.
5. `calc.py` өөрчлөгдөөгүй үлдсэн. Тестийн зорилго нь implementation-ийг засах бус, спецификацийн зөрчлийг баримтжуулж илрүүлэх юм.
6. AI1/AI2 legacy suite-ийн coverage-before/after хэмжилт хадгалагдсан боловч тэдгээрийн AI provider/model provenance баталгаажаагүй тул хоёр AI-ийн шаардлагыг хангах нотолгоонд тооцоогүй.
