# Лаб 13: Автомат тест үүсгэлт

**Овог нэр:** Э.Цэгмид

**Оюутны код:** B232270107

**Python:**

```text
Python 3.12.10
```

**pip freeze | grep -iE "pynguin|hypothesis|pytest|mutmut":**

```text
hypothesis==6.173.4
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
```

## Шинэ clone дээр ажиллуулах

Ubuntu/Linux/macOS:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest tests_pynguin tests_hypothesis tests_ai1 tests_ai2
```

Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest tests_pynguin tests_hypothesis tests_ai1 tests_ai2
```

## Хэсэг A: Pynguin

Pynguin 27 тест үүсгэж ажиллуулав: 26 нь ногоон, 1 нь xfailed.
Үүссэн тестүүдийн дотор `test_3` нь `letter_grade(30)` утгыг "F" гэж regression маягаар хадгалж буйг, `test_11` нь GPA-гийн утгыг `pytest.approx(1.0)` гэж шалгаж буйг ажив.
Мөн `test_7` нь `letter_grade(90) == "A"` баталгааг тулгаад даруй хойно `gpa(scores=lambda...)` руу дамжуулж xfail болсон; түр зуурын амжилт биш, загварын утга нь ValueError биш өөр exception төрлийг өгөх хандлагыг илэрхийлсэн тул Pynguin автоматаар `xfail(strict=True)` тавьсан.
Pynguin assertion-ууд нь тухайн боловсролын явцад ажиглагдсан одоогийн зан төлөвийг canonical test болгон тэмдэглэдэг; тэдгээр нь буруу зан төлөвийг автоматаар «зөв» гэж магадлахгүй.
Pynguin хуурамч алдааг шууд олоогүй боловч төсөөллийн оролт нөхцөлийн урсгалын дагуу lab 41-50-г ширээн дээр үндэслэн шалгаагүй: line/branch хамралт өндөр гарсан ч hidden bug-ыг заавал илрүүлдэг гэсэн үг биш.

## Хэсэг B: Hypothesis

Hypothesis-д 7 шинж чанар бичсэн: valid set болон out-of-range domain property, GPA range инвариант, scholarship-ийн шийдвэрийн огноо, total_score-ийн өргөн муж, fixed boundary example, мөн monotonicity шинж багтсан.
Эдгээр нь output valid set, range/invariant, error contract, decision table, metamorphic property гэсэн дор хаяж дөрвөн төрлийг хамарна.
`total_score` гурван хөлөг: att 0-10, lab 0-40, quiz1/2 0-10, exam 0-30 гэсэн бүх талбарыг `-5`-ээс эхлэх өргөн муж хүртэл үүсгэж алдааны гэрээ шалгахад 41-ийн lab-д ажиллуулав.
Анхны унасан сөрөг жишээ нь `att=0.0, lab=41.0, quiz1=0.0, quiz2=0.0, exam=0.0` байж, код lab-д зөвхөн 50 хүртэл шалгадаг учраас ValueError өгөх ёстой нөхцөлд өгөгдлийн анхдагч алдаа гаргаагүй.

```text
Failing test case: test_total_score_accepts_only_spec_ranges(
    att=0.0,
    lab=41.0,
    quiz1=0.0,
    quiz2=0.0,
    exam=0.0,
)
E Failed: DID NOT RAISE <class 'ValueError'>
```

Энэ жишээг `@example(att=10.0, lab=41.0, quiz1=10.0, quiz2=10.0, exam=30.0)` болгон тогтоож, хоёр тестийг `@pytest.mark.xfail(strict=True, reason=...)` тэмдэглэсэн.
strict=True нь bug засагдвал XPASS болж suite улаан болгоно.

## Хэсэг C: Copilot тестийн багцууд

`tests_ai1/` ба `tests_ai2/` багцуудыг энэ Copilot SDK ассистант үүсгэсэн; хадгалсан баримтаас тусдаа хоёр invocation байсан нь нотлогдохгүй бөгөөд эдгээр нь хоёр өөр AI хэрэгсэл биш.
Хэрэгслийн нэр нь GitHub Copilot in VS Code (Copilot SDK), OpenAI Python SDK; [ai1.md](prompts/ai1.md) болон [ai2.md](prompts/ai2.md) нь сэргээн тэмдэглэсэн prompt болохоос баталгаажсан эх transcript биш, харин тестийн файлууд болон pytest гаралт хадгалагдсан бөгөөд raw assistant response алга.


| Асуудлын төрөл | Нотолгоо | Аль нь буруу | Шалгалт ба засвар |
|---|---|---|---|
| Кодын бодит алдаа | `tests_ai1/test_boundary_contracts.py::test_total_score_lab_boundary` болон `tests_ai2/test_spec_and_missing_branches.py::test_total_score_all_field_boundaries` дээр lab=41,50 | Код: docstring-ийн спекийн дээд хязгаар 40 боловч `calc.py` нь 50-аас ихийг л хориглодог | Спек ба implementation-ийг тулгаж, хоёр кейсийг хадгалан `xfail(strict=True)`-ээр тэмдэглэсэн |
| AI-ийн буруу assertion/таамаг | Хадгалсан AI1/AI2 тест ба үр дүнгээс спекийг зөрчсөн assertion олдсонгүй | Батлагдсан AI алдаа алга | Бүх үзүүлсэн expected value болон алдааны нөхцөлийг docstring-тэй тулгахад нийцсэн; raw response хадгалагдаагүй тул байхгүй алдааг таамаглаагүй |

AI1-ийн coverage өмнө нь 38.5% line, 23.3% branch байсан; iteration-ийн дараа JSON-оор 89.7% line, 86.7% branch болсон.
AI2-ийн coverage өмнө нь 84.6% line, 83.3% branch байсан; iteration-ийн дараа JSON-оор 94.9% line, 93.3% branch болсон.
AI-ийн буруу тест олдвол бодитоор харуулахад exact prompt, тухайн AI-ийн raw response, зөрсөн тестийн улаан гаралт шаардлагатай; одоогийн хадгалсан нотолгоонд ийм тохиолдол байхгүй.

## Нэгдсэн харьцуулалт

| Арга | Line % | Branch % | Нуугдсан алдааг олсон уу? |
|---|---:|---:|---|
| Pynguin | 97.4 | 96.7 | Үгүй |
| Hypothesis | 97.4 | 96.7 | Тийм |
| Copilot suite A (boundary-focused tests) | 89.7 | 86.7 | Тийм |
| Copilot suite B (coverage/decision-table tests; same assistant) | 94.9 | 93.3 | Тийм |

## Дүгнэлт

1. Pynguin 27 тест үүсгэж, 26-г амжилттай ажиллуулан нэгийг xfail болгосон бөгөөд 97.4% line, 96.7% branch coverage авсан ч lab-ийн нууц алдааг илрүүлээгүй.
2. Pynguin-ийн өндөр coverage нь олон кодын урсгал ажилласныг харуулдаг боловч хүлээгдэж буй зан төлөв зөв эсэхийг өөрөө баталдаггүй.
3. Hypothesis өргөн оролтын мужийг шалгаж, `lab=41.0` гэсэн хамгийн жижиг сөрөг жишээг олсон нь спекийн 40 онооны дээд хязгаарыг код зөрчсөнийг харуулсан.
4. Энэ lab хязгаарын алдааг Hypothesis болон Copilot-ийн хоёр тестийн багц барьсан бөгөөд засварын өмнөх шалгалтыг `xfail(strict=True)`-ээр хадгалсан.
5. AI1 ба AI2 багц нь нэг Copilot ассистантын бүтээл бөгөөд тусдаа invocation эсвэл хоёр дахь хэрэгсэл байсан гэх нотолгоо хадгалагдаагүй.
6. Copilot suite A-ийн coverage өмнө ба дараа 38.5%/89.7% line, 23.3%/86.7% branch байсан бол suite B-ийнх 84.6%/94.9% line, 83.3%/93.3% branch байв.
7. Хадгалсан AI тестүүдээс спекийг зөрчсөн assertion нотлогдоогүй бөгөөд буруу AI таамгийг батлахад raw response ба түүнийг няцаах улаан тестийн гаралт шаардлагатай.
8. Эдгээр үр дүнгээс coverage нь кодын хамрагдлыг, харин Hypothesis болон спекийн дагуух assertions нь алдааны нөхцөл олдох эсэхийг тус тус хэмждэг нь харагдана.
9. Иймээс Pynguin-ийг regression эхлэл үүсгэхэд, Hypothesis-ийг оролтын шинж чанар ба хил шалгахад, AI тестүүдийг хүний нягталгааны нэмэлт саналд ашиглах нь зохистой бөгөөд өөр AI хэрэгслийн туршилт одоо ч дутуу байна.
