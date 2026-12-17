# Лаб 13: Автомат тест үүсгэлт

**Овог нэр:** Э.Цэгмид

**Оюутны код:** B232270107

**Python:** 

```text
Historical test artifacts: Python 3.12.10
Fresh-environment verification: Python 3.14.3
```

**pip freeze | grep -iE "copilot|openai|pynguin|hypothesis|pytest|mutmut":**

```text
hypothesis==6.173.4
microsoft-copilot-sdk==2.0.13
mutmut==3.10.0
openai==3.69.1
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
```

## Шинэ орчинд ажиллуулах

Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest tests_pynguin tests_hypothesis tests_ai1 tests_ai2
```

Хамрах хүрээний JSON болон тайланг шинэчлэхийн тулд suite бүрийг тусад нь ажиллуулна:

```powershell
.\.venv\Scripts\python.exe -m pytest tests_pynguin --cov=calc --cov-branch --cov-report=term --cov-report=json:results/cov-pynguin.json
.\.venv\Scripts\python.exe -m pytest tests_hypothesis --cov=calc --cov-branch --cov-report=term --cov-report=json:results/cov-hypothesis.json
.\.venv\Scripts\python.exe -m pytest tests_ai1 --cov=calc --cov-branch --cov-report=term --cov-report=json:results/cov-ai1-after.json
.\.venv\Scripts\python.exe -m pytest tests_ai2 --cov=calc --cov-branch --cov-report=term --cov-report=json:results/cov-ai2-after.json
.\.venv\Scripts\python.exe covpct.py results/cov-pynguin.json
.\.venv\Scripts\python.exe covpct.py results/cov-hypothesis.json
.\.venv\Scripts\python.exe covpct.py results/cov-ai1-before.json
.\.venv\Scripts\python.exe covpct.py results/cov-ai1-after.json
.\.venv\Scripts\python.exe covpct.py results/cov-ai2-before.json
.\.venv\Scripts\python.exe covpct.py results/cov-ai2-after.json
```

## AI тестийн багцын нотолгооны төлөв

Одоогоор `tests_ai1/` болон `tests_ai2/` доторх тестүүдийн эх үүсвэрийг батлах raw AI response, provider-ийн run log, эсвэл SDK capture хадгалагдаагүй. Иймээс эдгээрийг хоёр өөр AI бодитоор үүсгэсэн гэж тайлагнах боломжгүй. `prompts/ai1.md` болон `prompts/ai2.md` нь өмнөх туршилтын retrospective тэмдэглэл бөгөөд яг тухайн үед илгээсэн prompt, provider, model, огнооны баталгаатай transcript биш. Тэдгээрт бичсэн tool/model attribution-ийг нотолгоо гэж үзэхгүй.

Шинэ бодит AI run бүрт тухайн AI-д илгээсэн prompt-ийг яг хэвээр, AI бүтээгдэхүүн/provider, model-ийн бүрэн нэр ба хувилбар (харагдахгүй бол `Not exposed`), run огноо/цаг, raw response болон үүсгэсэн тестийн файлыг хамтад нь хадгална. Баталгаагүй хуучин тестүүдийн provenance-ийг нөхөж зохиохгүй. Хоёр өөр AI-ийн шинэ run бүрэн бүртгэгдтэл rubric-ийн хоёр-AI шаардлага `NOT VERIFIED` хэвээр байна.

## Шинэ AI run: ChatGPT GPT-6

2026-12-17-нд ChatGPT GPT-6-аар шинэ тестийн багц үүсгэж, `tests_ai_gpt6/test_spec_contracts.py` файлд хадгалсан. Яг ашигласан даалгавар болон run-ийн provenance: `prompts/gpt6-run.md`; бодит pytest гаралт: `results/ai-gpt6-run.txt`.

Локал шалгалт Python 3.13.5, pytest 9.0.2 орчинд `python -m pytest -q tests_ai_gpt6` командаар ажиллаж `32 passed, 2 xfailed` үр дүн өгсөн. Хоёр XFAIL нь docstring-ийн lab дээд хязгаар 40 гэсэн шаардлага болон хэрэгжүүлэлтийн 50 хүртэл зөвшөөрдөг нөхцөлийн зөрүүг илрүүлж байна. Код өөрчлөгдөөгүй.

Энэ бол ChatGPT GPT-6-аар хийсэн баталгаатай шинэ run. Claude (Anthropic)-ийн run хараахан хийгдээгүй тул хоёр өөр AI-ийн харьцуулалт болон rubric-ийн хоёр-AI шаардлага `NOT VERIFIED` хэвээр. Claude-ийн бодит prompt, model/version, raw response, үүсгэсэн тест, pytest гаралт бүртгэгдсэний дараа л хоёр AI-ийн үр дүнг харьцуулна.

## Хэсэг A: Pynguin

Pynguin 27 тест үүсгэж ажиллуулав: 26 нь ногоон, 1 нь xfailed.
`results/pynguin-run.txt` дахь generator log test-case execution timeout diagnostics агуулдаг; дээрх тоо нь үүссэн тестүүдийг pytest-ээр ажиллуулсан хадгалсан үр дүн.
Үүссэн тестүүдийн дотор `test_3` нь `letter_grade(30)` утгыг "F" гэж regression маягаар хадгалж буйг, `test_11` нь GPA-гийн утгыг `pytest.approx(1.0)` гэж шалгаж буйг ажив.
Мөн `test_7` нь `letter_grade(90) == "A"` баталгааг тулгаад даруй хойно `gpa(scores=lambda...)` руу дамжуулж xfail болсон; түр зуурын амжилт биш, загварын утга нь ValueError биш өөр exception төрлийг өгөх хандлагыг илэрхийлсэн тул Pynguin автоматаар `xfail(strict=True)` тавьсан.
Pynguin assertion-ууд нь тухайн боловсролын явцад ажиглагдсан одоогийн зан төлөвийг canonical test болгон тэмдэглэдэг; тэдгээр нь буруу зан төлөвийг автоматаар «зөв» гэж магадлахгүй.
Pynguin хуурамч алдааг шууд олоогүй боловч төсөөллийн оролт нөхцөлийн урсгалын дагуу lab 41-50-г ширээн дээр үндэслэн шалгаагүй: line/branch хамралт өндөр гарсан ч hidden bug-ыг заавал илрүүлдэг гэсэн үг биш.

## Хэсэг B: Hypothesis

Hypothesis-д 7 шинж чанар бичсэн: valid set болон out-of-range domain property, GPA range инвариант, scholarship-ийн шийдвэрийн огноо, total_score-ийн өргөн муж, fixed boundary example, мөн monotonicity шинж багтсан.
Эдгээр нь output valid set, range/invariant, error contract, decision table, metamorphic property гэсэн дор хаяж дөрвөн төрлийг хамарна.
Float, integer, list, boolean төрлүүд ашигласан; `@example`-ээр дүнгийн ангилал болон scholarship-ийн шийдвэрийн хилүүдийг тогтмол шалгаж, `total_score`-ийн бүх талбарын invalid утга болон хоосон GPA-ийн гэрээг нэмэлтээр параметржүүлсэн.
`total_score`-ийн att 0-10, lab 0-40, quiz1/2 0-10, exam 0-30 гэсэн бүх талбарыг `-5`-ээс эхлэх өргөн мужид үүсгэж, алдааны гэрээг шалгахад lab=41-ийн нөхцөл илэрсэн.
Анхны багасгасан сөрөг жишээ нь `att=0.0, lab=41.0, quiz1=0.0, quiz2=0.0, exam=0.0` байсан. Код lab-ийн утгыг 50 хүртэл зөвшөөрч байгаа тул спецификацийн 40 гэсэн дээд хязгаарыг зөрчсөн.
Үүнийг `@example(att=10.0, lab=41.0, quiz1=10.0, quiz2=10.0, exam=30.0)`-ээр тогтоож, хүлээгдэж буй алдааны regression тестийг `pytest.raises(ValueError)` assertion-оор шалгадаг болгосон.
`strict=True` нь bug засагдвал XPASS болж suite улаан болгоно.

## Хэсэг C: AI тестийн баримт ба харьцуулалт

`tests_ai1/` болон `tests_ai2/` нь хадгалагдсан тестийн багцууд; `prompts/ai1.md`, `prompts/ai2.md` нь баталгаажсан transcript биш retrospective prompt record. Тестийн assertion-уудыг `calc.py`-ийн docstring specification-тай бие даан тулгасан; лабораторийн хил шалгалт нь санаатай bug-ийг илрүүлэх ёстой тул strict xfail хэвээр. Raw assistant response болон бодит run log байхгүй тул өмнөх тестийг аль AI/provider/model үүсгэсэн гэдгийг батлах боломжгүй. `prompts/ai1.md` болон `prompts/ai2.md` нь retrospective тэмдэглэл бөгөөд AI/provider, model, prompt, run огноог анхны баримтаар баталгаажуулаагүй. Иймээс хоёр өөр AI ашигласан шаардлагыг PASS гэж зарлаагүй.

| Тест | Алдааны мөр | AI буруу юу, код буруу юу? | Авсан арга хэмжээ |
|---|---:|---|---|
| AI1 `test_total_score_lab_boundary[41-True]` | `calc.py:62` — `lab > 50` шалгалт | Код буруу: спецификаци 40 хүртэл зөвшөөрөх ёстой, харин хэрэгжүүлэлт 50 хүртэл зөвшөөрч байна. Тестийн AI гарал үүсэл баталгаагүй. | `xfail(strict=True)` болгож, defect-ийг regression шалгалтаар ил тод тэмдэглэсэн; implementation-ийг өөрчлөөгүй. |
| AI1 `test_total_score_lab_boundary[50-True]` | `calc.py:62` — `lab > 50` шалгалт | Код буруу: 50 нь спецификацийн 40 дээд хязгаараас давсан ч код хүлээн авна. AI attribution баталгаагүй. | `xfail(strict=True)` хэвээр; зөвшөөрөгдөх хязгаарын зөрчлийг тэмдэглэсэн. |
| AI2 `test_total_score_all_field_boundaries[lab-41]` | `calc.py:62` — `lab > 50` шалгалт | Код буруу: lab=41 нь спецификацийн дагуу ValueError өгөх ёстой. AI attribution баталгаагүй. | `xfail(strict=True)` хэвээр; бүх онооны талбарын boundary тестэд оруулсан. |
| AI2 `test_total_score_all_field_boundaries[lab-50]` | `calc.py:62` — `lab > 50` шалгалт | Код буруу: lab=50 нь зөвшөөрөгдөх 0-40 мужийн гадна. AI attribution баталгаагүй. | `xfail(strict=True)` хэвээр; field-by-field шалгалтаар баримтжуулсан. |

Эдгээр улаан (XFAIL) шалгалт нь AI буруу зөвлөгөө өгснийг нотлохгүй. Эдгээр нь `calc.py`-ийн хэрэгжүүлэлт docstring спецификацитай зөрж байгааг нотолно. AI-ийн буруу санал гэж бүртгэхийн тулд тухайн шинэ AI run-ийн raw response доторх яг буруу мөрийг эшилж, түүнд харгалзах тест болон бодит pytest үр дүнг холбох шаардлагатай.

Хамрах хүрээний хүснэгтэд JSON-ийн `percent_statements_covered` болон `percent_branches_covered` талбаруудыг ашиглав; эдгээр нь `covpct.py`-ийн `covered_lines / num_statements` болон `covered_branches / num_branches` тооцоотой таарна. AI1 ба AI2-ийн өмнөх/дараах утгууд:

| Suite | Өмнөх Line % | Өмнөх Branch % | Дараах Line % | Дараах Branch % |
|---|---:|---:|---:|---:|
| AI1 | 38.5 | 23.3 | 89.7 | 86.7 |
| AI2 | 84.6 | 83.3 | 94.9 | 93.3 |

Hypothesis-ийн нэмсэн тогтмол decision/field хил шалгалтын дараах одоогийн JSON coverage 100.0% line, 100.0% branch; өмнөх 97.4%/96.7% JSON-ийг шинэ хэмжилтээр сольсон.

## Нэгдсэн харьцуулалт

Coverage-ийн утгуудыг тухайн аргын `results/cov-*.json` файлын `percent_statements_covered` болон `percent_branches_covered` талбараас авсан. Өмнөх README хүснэгтийн Hypothesis 84.6%/80.0% нь тухайн үеийн JSON-той таарахгүй, JSON 97.4%/96.7% гэж зааж байсан тул залруулсан. Энэ аудитад нэмсэн explicit field/decision boundaries-ийн дараах одоогийн JSON coverage 100.0%/100.0% болсон.

| Арга | Line % | Branch % | Нуугдсан алдааг олсон уу? |
|---|---:|---:|---|
| Pynguin | 97.4 | 96.7 | Үгүй |
| Hypothesis | 100.0 | 100.0 | Тийм |
| AI1 (boundary-focused suite; package attribution unverified) | 89.7 | 86.7 | Тийм |
| AI2 (decision-table suite; AI attribution unverified) | 94.9 | 93.3 | Тийм |

Нэгдсэн pytest-ийн цэвэр Python 3.14.3 орчин дахь хамгийн сүүлийн баталгаажуулалт: `83 passed, 1 skipped, 7 xfailed`; suite бүрийн өмнөх хадгалсан гаралт `results/` дотор байна. Эдгээр нь тестийн багцуудыг шалгасны нотолгоо болохоос AI package-аар тест үүсгэсэн нотолгоо биш.

## Дүгнэлт

1. Pynguin 27 тестийн 26-г амжилттай, нэгийг xfail болгосон бөгөөд 97.4% line ба 96.7% branch coverage авсан ч lab-ийн алдааг илрүүлээгүй.
2. Hypothesis-ийн долоон property болон explicit boundary cases нь float, int, list, bool утгуудыг хамарч, lab=41 гэсэн багасгасан сөрөг жишээг илрүүлсэн.
3. Спецификаци lab-ийн дээд хязгаарыг 40 гэж заадаг бол зориудаар өөрчлөхгүй үлдээсэн `calc.py` 50 хүртэл хүлээн авдаг.
4. Lab-ийн regression шалгалтууд `pytest.raises(ValueError)` болон `xfail(strict=True)` ашиглан энэ зөрчлийг арилгалгүйгээр ил тод хадгалсан.
5. AI1 ба AI2 тестийн багцуудыг спецификацитай бие даан тулгасан боловч тэдгээрийн үүсгэгч package/model-ийг raw response байхгүйгээс баталж чадахгүй.
6. AI1-ийн coverage 38.5%/23.3%-аас 89.7%/86.7%, AI2-ийн coverage 84.6%/83.3%-аас 94.9%/93.3% болсон.
7. Lab-ийн алдаа нь кодын бодит defect бөгөөд үүнийг AI-аас гарсан буруу санал гэж үзэх нотолгоо одоогоор алга.
8. Pynguin нь уламжлалт генераторын аргаар executable test case үүсгэдэг; Hypothesis нь property болон strategy-д тулгуурлан олон оролт үүсгэж, зөрчлийг багасгасан counterexample болгон харуулдаг. Энэ лабораторид Hypothesis lab=41 зөрчлийг илрүүлсэн.
9. AI-гаар үүсгэсэн тестийн багцууд coverage болон decision/boundary шалгалтаар нэмэлт үнэ цэн өгсөн боловч хадгалагдсан provenance байхгүй тул хоёр өөр AI ашигласан, эсвэл AI буруу зөвлөгөө өгсөн гэж дүгнэх боломжгүй. Иймд аргуудын бодит ялгаа нь тест үүсгэх стратеги, илрүүлсэн зөрчил, хамрах хүрээ; AI-ийн нэр/загварын харьцуулалт биш.


