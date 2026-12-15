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

## Хоёр SDK-г бодитоор ажиллуулах

`examples/run_copilot_sdk.py` нь `microsoft-copilot-sdk`, `examples/run_openai_sdk.py` нь `openai` package ашиглана. Хоёулаа `prompts/sdk_comparison.md`-ийн ижил prompt болон ижил эх код/тестийн контекстийг ашиглана. `.env.example` нь зөвхөн placeholder; скриптүүд `.env` файлыг уншихгүй, process environment variables-ээс credential болон model-ийг авна.

Өөрийн credential-ийг нууц хадгалалтаар тохируулж, доорх хувьсагчдыг process environment-д тавина:

- `OPENAI_API_KEY`, `OPENAI_MODEL` (жишээ model: `gpt-4.1`)
- `COPILOT_MODEL` (Copilot эрхтэй, CLI-д нэвтэрсэн хэрэглэгчийн model; жишээ model: `gpt-5`)

Copilot CLI-г суулгаж, GitHub Copilot эрхтэй хэрэглэгчээр нэвтэрсэн байх шаардлагатай. Script нь SDK-ийн default logged-in user authentication ашиглана. `COPILOT_GITHUB_TOKEN` хувьсагч шаардлагагүй.

Дараа нь:

```powershell
.\.venv\Scripts\python.exe examples\run_openai_sdk.py
.\.venv\Scripts\python.exe examples\run_copilot_sdk.py
```

Амжилттай хариу авсан run бүр SDK/package, package version, model, бүтэн prompt, prompt SHA-256, хариу, UTC цагтай тусдаа `results/sdk-run-*.json` файл үүсгэнэ. Хоёр run дууссаны дараа `python examples/check_sdk_evidence.py` ажиллуулж package болон ижил prompt hash-ийг шалгана. Эдгээр response файл credential агуулахгүй боловч prompt-д эх код орсон тул `.gitignore`-д оруулсан; шалгаж баталгаажуулсны дараа шаардлагатайг нь зориуд `git add -f` ашиглан version control-д нэмнэ. Copilot SDK runtime эхний хэрэглээнд татагдаж болно. Хоёр JSON файлыг үүсгэсний дараа ижил prompt ашигласан эсэхийг SHA-256-аар шалгаж, хоёр package-ийн бодит хэрэглээг нотлохын тулд JSON файлуудыг commit хийнэ. Энэ засвар нь ажиллуулах боломжтой capture workflow нэмсэн болохоос энэ commit өөрөө SDK call амжилттай болсон гэсэн нотолгоо биш.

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

`tests_ai1/` болон `tests_ai2/` нь хадгалагдсан тестийн багцууд; `prompts/ai1.md`, `prompts/ai2.md` нь баталгаажсан transcript биш retrospective prompt record. Тестийн assertion-уудыг `calc.py`-ийн docstring specification-тай бие даан тулгасан; лабораторийн хил шалгалт нь санаатай bug-ийг илрүүлэх ёстой тул strict xfail хэвээр. Raw assistant response болон бодит SDK call-ийн үр дүн байхгүй тул өмнөх тестийг аль package/model үүсгэсэн гэдгийг одоогоор бие даан батлах боломжгүй. AI1-ийн prompt record Copilot SDK гэж тэмдэглэдэг; AI2-ийн record OpenAI Python SDK гэж тэмдэглэсэн ч өмнөх хувилбартаа Copilot run гэж зөрүүтэй тэмдэглэсэн. Иймээс аль аль package-ийн бодит хэрэглээ болон хоёр package-ийн шаардлагын биелэлтийг PASS гэж зарлаагүй.

| Тохиолдол | Ангилал | Баримт ба шалгалт |
|---|---|---|
| `lab=41` болон `lab=50` | Кодын бодит алдаа | Спецификаци `lab`-ийг 0-40 гэж заадаг боловч `calc.py` 50 хүртэл хүлээн авдаг. Hypothesis-ийн багасгасан жишээ `att=0.0, lab=41.0, quiz1=0.0, quiz2=0.0, exam=0.0`; AI test files-ийн ижил хил шалгалтууд strict xfail хэвээр үлдсэн. |
| AI-аас ирсэн буруу санал | Нотолгоо дутуу | Өмнөх raw assistant response алга. Lab-ийн алдааг илрүүлсэн тест нь implementation-ийн зөрчлийн нотолгоо болохоос AI буруу санал гаргасны нотолгоо биш. |

Бодит AI алдааг батлахын тулд хоёр SDK script-ийг credential-тэй орчинд ажиллуулж, үүссэн JSON-оос package/model болон буруу саналыг яг эшилнэ; уг саналыг спецификацитай тулгаж, focused тестээр нотолж, тестийн үр дүн ба зөв шалгах арга/засварыг тэмдэглэнэ. Тэр баримт үүсэхээс өмнө AI-ийн алдааны жишээ эсвэл SDK хэрэглээг хийсвэрээр тайлагнахгүй.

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
| AI2 (decision-table suite; package attribution conflicting) | 94.9 | 93.3 | Тийм |

Нэгдсэн pytest-ийн цэвэр Python 3.14.3 орчин дахь хамгийн сүүлийн баталгаажуулалт: `83 passed, 1 skipped, 7 xfailed`; suite бүрийн өмнөх хадгалсан гаралт `results/` дотор байна. Эдгээр нь тестийн багцуудыг шалгасны нотолгоо болохоос AI package-аар тест үүсгэсэн нотолгоо биш.

## Дүгнэлт

1. Pynguin 27 тестийн 26-г амжилттай, нэгийг xfail болгосон бөгөөд 97.4% line ба 96.7% branch coverage авсан ч lab-ийн алдааг илрүүлээгүй.
2. Hypothesis-ийн долоон property болон explicit boundary cases нь float, int, list, bool утгуудыг хамарч, lab=41 гэсэн багасгасан сөрөг жишээг илрүүлсэн.
3. Спецификаци lab-ийн дээд хязгаарыг 40 гэж заадаг бол зориудаар өөрчлөхгүй үлдээсэн `calc.py` 50 хүртэл хүлээн авдаг.
4. Lab-ийн regression шалгалтууд `pytest.raises(ValueError)` болон `xfail(strict=True)` ашиглан энэ зөрчлийг арилгалгүйгээр ил тод хадгалсан.
5. AI1 ба AI2 тестийн багцуудыг спецификацитай бие даан тулгасан боловч тэдгээрийн үүсгэгч package/model-ийг raw response байхгүйгээс баталж чадахгүй.
6. AI1-ийн coverage 38.5%/23.3%-аас 89.7%/86.7%, AI2-ийн coverage 84.6%/83.3%-аас 94.9%/93.3% болсон.
7. Lab-ийн алдаа нь кодын бодит defect бөгөөд үүнийг AI-аас гарсан буруу санал гэж үзэх нотолгоо одоогоор алга.
8. Хоёр SDK-д зориулсан ижил prompt-оор response JSON хадгалах script нэмсэн ч энэ орчинд credentials байгаагүй тул API дуудлага хийгдээгүй.
9. Rubric-ийн хоёр package болон AI-ийн бодит алдааны шаардлагыг дуусгахад хэрэглэгч хоёр script-ийг эрхтэй credential-тэй орчинд ажиллуулж, жинхэнэ response-уудыг шинжлэх шаардлагатай.


### AI SDK-ийн бодит хэрэглээг шалгах

Хоёр script-ийг ажиллуулсны дараа амжилттай response JSON-ууд үүссэн эсэхийг шалгана. Хоёр JSON файлд бодит хариу, SDK/package нэр, model, хувилбар, timestamp, ижил prompt hash байх ёстой. Энэ нь package ашигласныг нотлоно; AI буруу санал гаргасныг дангаараа нотлохгүй.

Бодит AI буруу саналын нотолгоо бүрдүүлэхдээ response JSON-оос AI-ийн яг хэлсэн буруу зөвлөмжийг сонгож, `results/ai-mistake-review.md`-д үгчлэн хуулна. Дараа нь docstring specification болон тухайн зөвлөмжийг няцаах тестийг заана. Хэрэв хоёр response-д буруу санал байхгүй бол энэ шаардлагыг FAIL хэвээр үлдээнэ; зориудаар зохиомол санал нэмэхгүй.
