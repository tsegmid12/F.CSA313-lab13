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
├── tests_pynguin/
│   └── test_calc.py
├── tests_hypothesis/
│   └── test_properties.py
├── tests_ai1/
│   └── test_calc.py
├── tests_ai2/
│   └── test_calc.py
└── results/
    ├── pynguin-run.txt
    ├── pytest-pynguin.txt
    ├── pytest-hypothesis.txt
    ├── hypothesis-bug.txt
    ├── pytest-ai1-before.txt
    ├── pytest-ai1-after.txt
    ├── pytest-ai2-before.txt
    ├── pytest-ai2-after.txt
    ├── full-pytest.txt
    ├── coverage-final.txt
    ├── coverage-final.json
    ├── cov-ai1-before.json
    ├── cov-ai1-after.json
    ├── cov-ai2-before.json
    ├── cov-ai2-after.json
    ├── cov-hypothesis.json
    └── cov-pynguin.json
```

## Шинэ орчинд ажиллуулах

Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Бүх тестийн багцыг ажиллуулах:

```powershell
.\.venv\Scripts\python.exe -m pytest tests_pynguin tests_hypothesis tests_ai1 tests_ai2 -v
```

Suite бүрийг тусад нь ажиллуулах:

```powershell
.\.venv\Scripts\python.exe -m pytest tests_pynguin -v
.\.venv\Scripts\python.exe -m pytest tests_hypothesis -v
.\.venv\Scripts\python.exe -m pytest tests_ai1/test_calc.py -v -rxX
.\.venv\Scripts\python.exe -m pytest tests_ai2/test_calc.py -v -rxX
```

Coverage тайлан үүсгэх жишээ:

```powershell
.\.venv\Scripts\python.exe -m pytest tests_pynguin --cov=calc --cov-branch --cov-report=term --cov-report=json:results/cov-pynguin.json
.\.venv\Scripts\python.exe -m pytest tests_hypothesis --cov=calc --cov-branch --cov-report=term --cov-report=json:results/cov-hypothesis.json
.\.venv\Scripts\python.exe -m pytest tests_ai1/test_calc.py --cov=calc --cov-branch --cov-report=term --cov-report=json:results/cov-ai1.json
.\.venv\Scripts\python.exe -m pytest tests_ai2/test_calc.py --cov=calc --cov-branch --cov-report=term --cov-report=json:results/cov-ai2.json
```

Бүх дөрвөн suite-ийн нэгдсэн coverage:

```powershell
.\.venv\Scripts\python.exe -m pytest tests_pynguin tests_hypothesis tests_ai1 tests_ai2 --cov=calc --cov-branch --cov-report=term --cov-report=json:results/coverage-final.json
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
- Тест: `tests_ai1/test_calc.py`.
- Prompt/provenance: `prompts/ai1.md`.
- Pytest log: `results/pytest-ai1-after.txt`.
- Орчин: Python 3.14.3, pytest 8.4.2.
- Үр дүн: 34 тест цуглуулж, 32 passed, 2 xfailed, 0 failed.

Хоёр XFAIL нь lab-ийн дээд хязгаарын defect-ийг шалгана. `prompts/ai1.md` дахь орчны мэдээлэл болон ажиллуулах команд нь хадгалсан pytest log-той таарсан.

### AI 2: Anthropic Claude Sonnet 5.5

- Provider: Anthropic.
- Model: Claude Sonnet 5.5.
- Run date/time: 2026-12-17, ойролцоогоор 10:08 (UTC+08:00); хэрэглэгчийн мэдээлсэн хугацаа.
- Тест: `tests_ai2/test_calc.py`.
- Prompt/provenance: `prompts/ai2.md`.
- Pytest log: `results/pytest-ai2-after.txt`.
- Орчин: Python 3.14.3, pytest 8.4.2 (хадгалсан log-оос).
- Үр дүн: 142 тест цуглуулж, 138 passed, 4 xfailed, 0 failed.

Claude-ийн дөрвөн XFAIL нь lab-ийн 40 гэсэн дээд хязгаар ба implementation-ийн 50 гэсэн хязгаарын зөрчлийг, мөн нийт оноо 100-аас хэтрэх боломжийг шалгана. Prompt болон тестийн artifact хадгалагдсан. Raw assistant response тусдаа файл хэлбэрээр архивлагдаагүй тул `tests_ai2/test_calc.py`-г үүсгэсэн кодын artifact гэж үзэх бөгөөд хадгалагдаагүй transcript-ийг зохиомлоор нөхөөгүй.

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

## Илэрсэн defect ба тестийн тайлбар

**D1 — `total_score` функцийн lab дээд хязгаарын алдаа**

- Спецификаци: lab оноо 0–40.
- Implementation: `if lab < 0 or lab > 50` гэж шалгадаг.
- Үр дагавар: 40-өөс их, 50 хүртэлх lab оноог буруу зөвшөөрнө.
- Жишээ: `total_score(10, 50, 10, 10, 30)` нь 110 буцаана.
- Зөв хүлээгдэж буй үйлдэл: lab 40-өөс их үед `ValueError` шидэх.
- Авсан арга хэмжээ: `calc.py`-г өөрчлөөгүй; defect илрүүлэх тестүүдийг `xfail(strict=True)`-ээр тэмдэглэсэн.

XFAIL нь AI буруу зөвлөгөө өгсөн гэсэн нотолгоо биш. Энэ нь тестийн хүлээлт ба бодит implementation-ийн зөрүүг ил тод харуулж байгаа хэрэг. Одоогийн хадгалсан AI run-үүдээс AI-ийн буруу санал гэж нотлогдсон тусдаа жишээ бүртгэгдээгүй.

XFAIL тохиолдол бүрийн бүртгэл:

| AI багц | Тест / параметр | Алдаатай кодын мөр | AI буруу юу, код буруу юу? | Авсан арга хэмжээ |
|---|---|---|---|---|
| GPT-6 | `test_total_score_rejects_lab_above_specification[41]` | `calc.py:62` — `lab > 50` | Код буруу: спецификац 0–40 гэж заасан боловч 41-ийг зөвшөөрнө. | `xfail(strict=True)` хэвээр үлдээж, D1 defect гэж бүртгэсэн; `calc.py`-г өөрчлөөгүй. |
| GPT-6 | `test_total_score_rejects_lab_above_specification[50]` | `calc.py:62` — `lab > 50` | Код буруу: 50 нь спецификацийн 40 дээд хязгаараас давсан. | `xfail(strict=True)` хэвээр үлдээж, D1 defect гэж бүртгэсэн; `calc.py`-г өөрчлөөгүй. |
| Claude Sonnet 5.5 | `test_lab_just_above_40_rejected` (40.01) | `calc.py:62` — `lab > 50` | Код буруу: 40.01-ийг зөвшөөрч байна. | `xfail(strict=True)` хэвээр үлдээж, D1 defect гэж бүртгэсэн; `calc.py`-г өөрчлөөгүй. |
| Claude Sonnet 5.5 | `test_lab_41_rejected` (41) | `calc.py:62` — `lab > 50` | Код буруу: 41-ийг зөвшөөрч байна. | `xfail(strict=True)` хэвээр үлдээж, D1 defect гэж бүртгэсэн; `calc.py`-г өөрчлөөгүй. |
| Claude Sonnet 5.5 | `test_lab_50_rejected` (50) | `calc.py:62` — `lab > 50` | Код буруу: 50-ийг зөвшөөрч байна. | `xfail(strict=True)` хэвээр үлдээж, D1 defect гэж бүртгэсэн; `calc.py`-г өөрчлөөгүй. |
| Claude Sonnet 5.5 | `test_result_never_exceeds_100_for_any_accepted_input` (10, 50, 10, 10, 30) | `calc.py:62` ба `calc.py:68` — буруу хязгаар зөвшөөрснөөр нийлбэр 110 болж байна | Код буруу: зөвшөөрөгдсөн оролтын нийлбэр 100-аас хэтрэх ёсгүй гэсэн спецификац зөрчигдөнө. | `xfail(strict=True)` хэвээр үлдээж, D1-ийн үр дагавар гэж бүртгэсэн; `calc.py`-г өөрчлөөгүй. |

**Ангиллын тайлбар:** Эдгээр зургаан XFAIL нь AI-ийн буруу тест эсвэл буруу зөвлөгөө биш. Эдгээр нь docstring-ийн 0–40 хязгаарыг шалгаж, `calc.py`-ийн 0–50 шалгалтын алдааг илрүүлсэн зөв хүлээлтүүд юм. AI-ийн буруу санал гэж батлагдсан XFAIL байхгүй.


## Нэгдсэн туршилтын төлөв

`results/full-pytest.txt` нь дөрвөн suite-ийг хамтад нь ажиллуулсан шинэ нэгдсэн run-ийн бодит үр дүн:

- 220 тест цуглуулсан.
- 210 passed, 1 skipped, 9 xfailed.
- 0 failed.

`results/coverage-final.txt` болон `results/coverage-final.json` нь мөн дөрвөн suite-ийн нэгдсэн coverage хэмжилт юм:

- Line coverage: 100%.
- Branch coverage: 100%.
- `calc.py`: 39 statement, 0 missed; 30 branch, 0 partial.

Эдгээр нь Pynguin, Hypothesis, AI1, AI2 багцуудыг хамтад нь ажиллуулсан үр дүн. GPT-6 болон Claude-ийн тус тусын coverage JSON байхгүй хэвээр тул нэгдсэн 100%-ийг тухайн AI бүрийн дан coverage гэж тайлбарлаж болохгүй.

## Дүгнэлт

1. Pynguin 97.4% line, 96.7% branch coverage авсан ч lab-ийн 40–50 мужийн defect-ийг илрүүлээгүй.
2. Hypothesis property-based generation болон counterexample shrinking ашиглан lab=41 зөрчлийг илрүүлсэн.
3. GPT-6 болон Claude Sonnet 5.5-аар тус тусдаа тест үүсгэж ажиллуулсан; хоёр run хоёулаа 0 failed бөгөөд мэдэгдэж буй defect-ийг strict XFAIL хэлбэрээр ил болгосон.
4. Claude-ийн тестийн тоо GPT-6-аас их боловч тестийн тоо нь дангаараа чанарын хэмжүүр биш. Assertion-ийн спецификацитай нийцэл, boundary coverage, decision coverage, mutation үр дүнг хамтад нь үнэлэх шаардлагатай.
5. `calc.py` өөрчлөгдөөгүй үлдсэн. Тестийн зорилго нь implementation-ийг засах бус, спецификацийн зөрчлийг баримтжуулж илрүүлэх юм.
6. AI-ийн зургаан XFAIL тохиолдол бүгд нэг үндсэн implementation defect (lab-ийн 40/50 хязгаар)-тэй холбоотой; AI-ийн буруу санал гэж нотлогдсон тохиолдол байхгүй.
