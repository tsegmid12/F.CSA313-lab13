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

## Хэсэг C: Хоёр AI туслах

AI 1 нь Copilot SDK-д суурилсан boundary-first prompt-оор, AI 2 нь ижил орчинд coverage/decision-table prompt-оор хоёр өөр багц үүсгэсэн.
Сөрөг тестүүдийг спецификацитай тулгаж, code bug-ийг устгаагүй бөгөөд bug-detection тестүүдийг xfail(strict=True) болоод хадгалсан.

| Тест | Алдааны мөр | Аль нь буруу | Үйлдэл |
|---|---|---|---|
| AI1 lab 41/50 | `calc.py:41 lab > 50` | Код | Устгаагүй; xfail |
| AI2 lab 41/50 | `calc.py:41 lab > 50` | Код | Устгаагүй; xfail |

AI1-ийн coverage өмнө нь 38.5% line, 23.3% branch байсан; дарсны дараах 89.7% line, 86.7% branch болсон.
AI2-ийн coverage өмнө нь 84.6% line, 83.3% branch байсан; iteration-ийн дараа 92.3% line, 90.0% branch болсон.

## Нэгдсэн харьцуулалт

| Арга | Line % | Branch % | Нуугдсан алдааг олсон уу? |
|---|---:|---:|---|
| Pynguin | 97.4 | 96.7 | Үгүй |
| Hypothesis | 84.6 | 80.0 | Тийм |
| AI 1 (Copilot SDK boundary-first) | 89.7 | 86.7 | Тийм |
| AI 2 (Copilot SDK coverage/decision-table) | 92.3 | 90.0 | Тийм |

## Дүгнэлт

Pynguin нь regression regression assertion болон өндөр line/branch хамралтаар кодын олон урсгалыг хурдан гаргахад сайн.
Hypothesis нь өргөн, олон талбарт property ашигласнаар хамгийн тодорхой `lab=41.0` сөрөг жишээг shrinking-ээр олсон.
AI туслахууд нь спецификацитай харьцуулсан boundary/decision table тест бичиж, алдааг кодын өөрчлөлтөөс өмнө хурдан тусгана.
AI1 өмнө/дараа 38.5%/89.7% line хамралтаар өргөн first-pass хэлбэртэй давталтын ашигтай өсөлтийг харуулсан.
AI2 өмнө/дараа 84.6%/92.3% line хамралтаар өмнө нь дутуу мөрүүдээ зорилтот тестээр нөхсөн.
Ихэнх AI хүлээлт нь spec-ийн дагуу үнэн байсан; code нь lab 41-50-г зөвшөөрч байгаа нь бодит боломжит алдаа.
Хамралт өндөр нь алдаа олсон гэсэн нотолгоо биш: Pynguin-ийн 97.4% line/96.7% branch ч hidden bug-ын лаб хангагддаг оролтыг бүрэн автоматаар баталгаажуулахгүй.
Лекц 9/11-ийн coverage ба mutation thinking-тэй холбож үзэхэд, line/branch өндөр бол branch mutation-ыг амьд үлдээх эрсдлийг бууруулж чадна.
GPA, scholarship зэрэг ангиллын хийсвэр зан төлөвийг AI ба property test нар сайн барина.
Pynguin нь олон урсгалтай legacy module-д smoke/regression багц үүсгэхэд ашигтай.
Hypothesis нь төслийн бүх оролтын спектрийг алдааны гэрээ эсвэл property-ээр баталгаажуулах жижиг core-д тохиромжтой.
AI туслахууд нь code review, missing branches болон domain boundary-г хурдан санал болгох нөхцөлд нэмэлт давуу талтай.
