# Лаборатори №13 — Автомат тест үүсгэлт: Pynguin, Hypothesis, LLM

**Оюутан:** Т. Амармэнд  
**Оюутны код:** B232270036  
**Хичээл:** F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест (2026)  
**Репозитор:** https://github.com/Nonsense727/lab13-autogen

## 0. Ажлын орчин

```
$ python3 --version
Python 3.12.14

$ pip freeze | grep -iE "pynguin|hypothesis|pytest|mutmut"
hypothesis==6.170.36
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
```

`venv`-ийг Python 3.12.14 (3.11+) дээр үүсгэж, `requirements.txt`-ийн
хувилбаруудыг суулгасан. Доорх бүх `pynguin` / `pytest` / `python` командыг
`source venv/bin/activate` хийсний дараа ажиллуулсан бөгөөд гаралт бүрийг
`tee`-ээр `results/` хавтсанд текстээр хадгалсан. README-д бичсэн тоо бүр
эдгээр файлтай таарч байна.

**Нуугдсан алдаа (эцсийн ангилал):** `calc.py`-ийн толгой тайлбар
(спецификаци) `total_score`-ийн `lab` талбарыг **0–40** гэж заадаг ч код
(`calc.py`, `total_score` дотор) `lab > 50` үед л буруу гэж шалгадаг.
Тиймээс `lab` нь 41–50 хооронд байх үед спецификацийн дагуу `ValueError`
өсөх ёстой атал код нийлбэрийг буцаана; жишээ нь
`total_score(0, 41, 0, 0, 0)` нь 41 буцааж, бүр
`total_score(10, 50, 10, 10, 30)` нь **110** буцаадаг (спецификацийн дагуу
буцаах утга үргэлж 0–100 хооронд байх ёстой байсан). Алдаа гарч ирсэн
болон ангилагдсан мөрийг `calc.py:62` гэж тэмдэглэх ба
`calc.py`-ийг лабын турш **өөрчлөөгүй**:
`git diff d502456 HEAD -- calc.py` нь хоосон (0 мөр).

---

## A. Pynguin — хайлтад суурилсан үүсгэлт

```
$ export PYNGUIN_DANGER_AWARE=1
$ pynguin --project-path . --module-name calc \
          --output-path tests_pynguin --maximum-search-time 60 2>&1 | tee results/pynguin-run.txt
$ pytest tests_pynguin --cov=calc --cov-branch --cov-report=term-missing \
       --cov-report=json:results/cov-pynguin.json 2>&1 | tee results/pytest-pynguin.txt
$ python covpct.py results/cov-pynguin.json
results/cov-pynguin.json: Line 38/39 = 97.4%  Branch 29/30 = 96.7%
```

Үр дүн (`results/pytest-pynguin.txt`, `results/covpct-pynguin.txt`):
**27 тест, 26 passed, 1 xfailed**; Line **38/39 = 97.4%**,
Branch **29/30 = 96.7%**, дутуу мөр нь 53 (`scholarship` 70 буцаах мөр).
`results/pynguin-run.txt`-д энэ орчин, хувилбар дээр Pynguin-ийн
ажиллуулах явцад гарсан worker timeout анхааруулгууд л үлдэж, үүсгэсэн
файл нь `tests_pynguin/test_calc.py` юм. Pynguin санамсаргүй хайлт хийдэг
тул ажиллуулалт бүрд тест, хамралт өөр гарах ба эндэх тоонууд нь энэ
ажиллуулалтын `results/`-тай таарна.

### Үүссэн тестүүдийн ажиглалт

- `test_4`: `letter_grade(60) == "D"` — цэвэр, уншигдахуйц regression assert.
- `test_6`: `total_score(True, True, True, True, True) == 5` — bool нь
  Python-д int (1)-ийн дэд төрөл тул Pynguin үүнийг «5» гэж тэмдэглэсэн;
  хүний бичсэн тест ийм утгагүй оролтыг хэзээ ч сонгохгүй.
- `test_26`: өмнөх `scholarship(4, 4, set())`-ийн гаралтыг дараагийн дуудлагын
  оролт болгон гинжлэн `scholarship(4.0, 50, None) == 100` гэж шалгадаг.
- `test_0`: `scholarship(True, True, []) == 0` болон `gpa(set())` нь
  `ValueError` гаргана гэж шалгадаг.

Хүний тестээс ялгаатай нь: хувьсагчийн нэрс утгагүй (`var_22`), оролтууд
нь холимог, утгагүй хэлбэрүүд (`set`, `bytes`, функц, lambda-г аргумент
болгон өгөх) ихтэй, assertion-ууд нь **одоогийн зан төлөвийн агшин зуурын
бичлэг** (regression маягийн) бөгөөд олон тест нь хэд хэдэн талбар нэг
зүгээр бууруулсан холимог оролтод зөвхөн «`ValueError` гарсан» гэж л
шалгадаг тул аль талбар үнэндээ алдаа үүсгэснийг ялгахгүй.

### `@pytest.mark.xfail` жишээ (test_12)

`test_12` нь эхлээд `gpa([True]) == 0.0`-г баталгаажуулсны дараа
`gpa(scores=bytes)` гэж дууддаг. Энд `bytes` нь утга биш **төрөл**
объект тул давтах боломжгүйгээс `TypeError: 'type' object is not iterable`
гардаг (үүнийг локалдаа баталгаажуулсан). Pynguin хайлтын явцад энэ
дарааллын энэ алхам «гэнэтийн» (спецификацийн `ValueError` биш) exception
гаргаж байгааг тэмдэглэж, дараах шалгалтад `raises` боолт нэмэхгүйгээр
тестийг `@pytest.mark.xfail(strict=True)`-ээр тэмдэглэсэн. Энэ нь нуугдсан
алдааг олсон гэсэн үг биш — зүгээр л үүсгэсэн дарааллыг бие даан
ажиллуулах үед амжилтгүй болохыг бүртгэсэн тэмдэг юм.

### Pynguin нуугдсан алдааг олсон уу? — Үгүй

Pynguin-ийн assertion-ууд одоогийн зан төлөвийг тэмдэглэдэг тул кодыг
«буруу» гэж хэлж чадахгүй: хэрвээ хайлт нь бусад талбарууд хүчинтэй,
`lab=45` гэсэн цэвэр тохиолдлыг үүсгэсэн бол Pynguin нь
`total_score(0, 45, 0, 0, 0) == 45` гэж assert хийж, алдааг «зөв» гэж хадгалах байсан.
Энэ ажиллуулалтын багцад ийм цэвэр тохиолдол огт байхгүй (`lab`-ийн
утгууд нь 1, True, сөрөг их утга, эсвэл string зэрэг утгагүй холимог
оролтуудад л гардаг). Хамралт өндөр (97.4% / 96.7%) гарсан нь зөвхөн
бараг бүх мөр, салаа ажилласан гэсэн үг: `lab < 0` ба `lab > 50` хоёр
талын салаа ажилласан ч спецификацийн зааг болох **40 ба 41-ийг ялгах**
эцсийн тохиолдол гаргасан тул хамралт нь энэ доторх буруу тогтмол
(50 нь 40 байх ёстой) тоог илрүүлж чадахгүй.

---

## B. Hypothesis — шинж чанарт суурилсан тест

`tests_hypothesis/test_properties.py` —**17 шинж чанар**, 5 өөр төрөл
(гаралтын олонлог, монотон, инвариант/муж, метаморф, алдааны гэрээ):

| № | Тест | Төрөл | Юуг шалгадаг |
|---|------|-------|--------------|
| 1 | `test_letter_grade_in_valid_set` | гаралтын олонлог | үр дүн нь {A,B,C,D,F} дотор байх |
| 2 | `test_letter_grade_follows_spec_bands` | инвариант | spec-ийн зотон (band) бүрийг бие даан дахин илэрхийлж таарч байна |
| 3 | `test_letter_grade_monotonic` | монотон | оноо ихсэхэд дүн буурахгүй |
| 4 | `test_letter_grade_out_of_range_raises` | алдааны гэрээ | [0,100]-аас гадуур → `ValueError` |
| 5 | `test_gpa_within_0_4` | муж/инвариант | голч нь [0,4] дотор байх |
| 6 | `test_gpa_reversal_metamorphic` | метаморф | жагсаалтыг эргүүлэхэд голч өөрчлөгдөхгүй |
| 7 | `test_gpa_empty_raises` | алдааны гэрээ | хоосон жагсаалт → `ValueError` |
| 8 | `test_scholarship_violation_is_zero` | инвариант | зөрчилтэй бол 0 |
| 9 | `test_scholarship_follows_spec_when_valid` | инвариант | spec-ийн шат бүрийг (100/70/50/0) бие даан дахин илэрхийлж таарч байна |
| 10 | `test_scholarship_monotonic_in_gpa` | монотон | GPA ихсэхэд тэтгэлэг буурахгүй |
| 11 | `test_scholarship_error_contract` | алдааны гэрээ | GPA [0,4]-аас гадуур эсвэл credit 0-аас бага → `ValueError` |
| 12 | `test_total_score_valid_inputs_sum_and_range` | муж/инвариант | хүчинтэй оролтод нийлбэр нь оролтуудын нийлбэртэй тэнцүү, [0,100] дотор байх |
| 13 | `test_total_score_att_error_contract` | алдааны гэрээ (att) | att доод БА дээд талд → `ValueError` |
| 14 | `test_total_score_lab_error_contract` | алдааны гэрээ (lab) | lab доод БА дээд талд → `ValueError` |
| 15 | `test_total_score_quiz1_error_contract` | алдааны гэрээ (quiz1) | quiz1 доод БА дээд талд → `ValueError` |
| 16 | `test_total_score_quiz2_error_contract` | алдааны гэрээ (quiz2) | quiz2 доод БА дээд талд → `ValueError` |
| 17 | `test_total_score_exam_error_contract` | алдааны гэрээ (exam) | exam доод БА дээд талд → `ValueError` |

13–17 дугаар шинжүүдэд **нэг талбарыг** спецификацийн мужаас гадуур
(доод БА дээд талд) үүсгэж, **бусад бүх талбарыг** спецификацийн мужаас
дотроос нь үүсгэдэг (att 0–10, lab 0–40, quiz тус бүр 0–10, exam 0–30).
Энэ бүтэц зориуд чухал: таван талбарыг бүгдийг нэгэн зэрэг өргөн мужаас
үүсгэвэл «бусад нь хүчинтэй» тохиолдол ховор болж, заагийн гаднах алдаа
олддоггүй байж болзошгүйг лекц дээр тэмдэглэсэн байдаг.

### Улаан ажиллуулалт ба хумисан сөрөг жишээ

```
$ pytest tests_hypothesis 2>&1 | tee results/hypothesis-bug.txt
```

Үр дүн: **16 passed, 1 failed (1.00s)**. Унасан тест нь
`test_total_score_lab_error_contract` бөгөөд Hypothesis shrinking хийсний
дараа хамгийн жижиг сөрөг жишээ нь дараах байдлаар хэвлэгдсэн
(энэ хувилбарт гарчиг нь `Failing test case:`):

```
att = 0, lab_bad = 41, quiz1 = 0, quiz2 = 0, exam = 0
E       Failed: DID NOT RAISE ValueError
E       Failing test case: test_total_score_lab_error_contract(
E           att=0,
E           lab_bad=41,
E           quiz1=0,
E           quiz2=0,
E           exam=0,
E       )
```

Спецификацитай харьцуулах нь: `lab=41` нь spec-ийн дээд хязгаар 40-өөс
дээд талд байгаа тул `ValueError` гарах ёстой байсан, гэвч код
`lab > 50` гэж шалгадаг тул 41-ийг хүлээн зөвшөөрч нийлбэр 41 буцаасан.
Бусад дөрвөн талбарын алдааны гэрээ (13, 15, 16, 17) бүгд ногоон байсан
тул алдаа нь зөвхөн `lab` талбарт, зөвхөн дээд талд байгааг энэ үр дүн
тусад нь баталж байна.

### Сөрөг жишээг тогтоох (@example + xfail)

Олдсон жишээг `calc.py`-г засалгүйгээр дараах байдлаар тогтоосон:
тухайн тестэд `@example(att=0, lab_bad=41, quiz1=0, quiz2=0, exam=0)`
нэмж, шалтгааныг нь reason-д бичсэн `@pytest.mark.xfail(strict=True)` тавьсан.
Үүний учир нь олдсон жишээ нь `.hypothesis/` (gitignore-д байгаа)
хавтсанд хадгалагддаг тул шинэ clone дээр санамсаргүй үүсгэлт түүнийг
дахин олж чадахгүй байж болох ба `strict=True` нь алдаа засагдвал
(XPASS) тестийг улаан болгохын тулд юм.

```
$ pytest tests_hypothesis --cov=calc --cov-branch --cov-report=term-missing \
       --cov-report=json:results/cov-hypothesis.json 2>&1 | tee results/pytest-hypothesis.txt
$ python covpct.py results/cov-hypothesis.json
results/cov-hypothesis.json: Line 38/39 = 97.4%  Branch 29/30 = 96.7%
```

Эцсийн үр дүн: **16 passed, 1 xfailed**, Line **38/39 = 97.4%**,
Branch **29/30 = 96.7%**, дутуу мөр нь 63 (`lab`-ийн `ValueError`
өсгөх мөр; xfail болсон тест нь эхний сөрөг жишээгээр зогсдог тул энэ
ажиллуулалтад lab-ийн сөрөг тал гарч амжаагүй). Pynguin-тэй ижил хувь
гарах нь тохиолдол бөгөөд дутуу мөр нь ялгаатай (Pynguin: 53,
Hypothesis: 63).

---

## C. LLM — хоёр AI-гийн уралдаан

| | AI 1 | AI 2 |
|---|---|---|
| Туслах | GitHub Copilot (OpenCode CLI) | NVIDIA Nemotron (OpenCode CLI) |
| Загвар | `github-copilot/auto` (run header нь `gpt-6-luna` гэж гарсан) | `nvidia/nvidia/nemotron-3-nano-omni-30b-a3b-reasoning` |
| Огноо | 2026-12-11 | 2026-12-11 |
| Prompt бүртгэл | `prompts/ai1.md` | `prompts/ai2.md` |

Хоёр туслах хоёуланд нь тусгаарлагдсан хавтсанд зөвхөн `calc.py`-ийг
(спецификацийн docstring-тэй нь) хавсаргаж, эхний prompt-ыг ижил өгсөн:
«Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны
замууд, parametrize ашигла. Спецификаци нь docstring-д бий. Тестийн
хүлээлтүүдийг docstring дэх спецификацид үндэслэн бич.» Алдаа хаана
байгааг хэлээгүй; AI-уудын хариулсан код блокыг яг хэвээр нь
`tests_ai1/test_calc.py`, `tests_ai2/test_calc.py`-д оруулсан.

### Эхний багцуудын үр дүн (давталтын өмнө)

- **AI 1:** 45 тохиолдол, **44 passed, 1 failed**
  (`results/pytest-ai1-before.txt`). Унасан тохиолдол нь
  `test_total_score_rejects_values_outside_component_ranges[scores3]`
  буюу `(0, 40.01, 0, 0, 0)` — spec-ийн дагуу lab 40-өөс дээш тул
  `ValueError` хүлээсэн ч код 40.01 буцаасан (`DID NOT RAISE`).
  Хамралт: Line **39/39 = 100.0%**, Branch **30/30 = 100.0%**
  (`results/covpct-ai1-before.txt`).
- **AI 2:** 34 тохиолдол, **27 passed, 7 failed**
  (`results/pytest-ai2-before.txt`). Унасан 7 тохиолдол бүгд AI-ийн
  хүлээлт spec-ийг зөрчсөн hallucination байсан (доорх хүснэгт).
  Хамралт: Line **39/39 = 100.0%**, Branch **30/30 = 100.0%**
  (`results/covpct-ai2-before.txt`) — гэвч AI2-ийн багцад lab-ийн
  дээд талын тохиолдол (`lab` нь 40-өөс их) огт байгаагүй тул
  100% хамралт нь нуугдсан алдааг илрүүлж чадаагүй.

### Засвар, ангиллын хүснэгт: тест · алдааны мөр · аль нь буруу · юу хийсэн

| Тест | Алдааны мөр / утга | Аль нь буруу | Юу хийсэн |
|------|--------------------|--------------|-----------|
| AI1 `test_total_score_rejects_values_outside_component_ranges[scores3]`, `(0, 40.01, 0, 0, 0)` → `ValueError` хүлээсэн | `calc.py:62`, `lab > 50` шалгалт | **код** | Хүлээлтийг хэвээр нь үлдээж, тухайн parametrize тохиолдлыг `pytest.param`-ийн xfail тэмдэглэгээгээр тэмдэглэв; устгаагүй |
| AI2 `test_gpa[scores0..3]`, `gpa(["A","B","C"])` гэх мэт үсгэн оролт | `calc.py:42` → `:23`, `TypeError: '<' not supported between 'str' and 'int'` | **AI** (spec: gpa нь оноог авч, дүнгийн үсэг рүү хувиргадаг; үсгийг шууд оруулахгүй) | Оролтуудыг тоон оноо болгон зассан: `[95,85,75]`, `[95,90]`, `[50,40,30,20]`, `[65,75,85,95]`; хүлээсэн голч хэвээр |
| AI2 `test_scholarship (3.8, 14, False)` → 0 хүлээсэн | spec: gpa>=3.4 ба credits>=12 → **70** (`calc.py:52`) | **AI** | Хүлээлтийг 70 болгон зассан |
| AI2 `test_scholarship (3.5, 11, False)` → 0 хүлээсэн | spec: gpa>=3.0 → **50** (`calc.py:54`) | **AI** | Хүлээлтийг 50 болгон зассан |
| AI2 `test_scholarship (4.0, 0, False)` → 0 хүлээсэн | spec: gpa>=3.0 → **50** (`calc.py:54`) | **AI** | Хүлээлтийг 50 болгон зассан |
| AI1 давталт-2 `test_letter_grade_decimal_values_just_below_thresholds`: 59.999→"D", 69.999→"C", 79.999→"B" | spec-ийн зотон: 59.999 нь F, 69.999 нь D, 79.999 нь C (`calc.py:31` хүртэл) | **AI** | Хүлээлтүүдийг "F"/"D"/"C" болгон зассан (89.999→"B" зөв байсан тул хэвээр) |
| AI2 давталт-2 `test_total_score_invalid_above_max[0-41-0-0-0-ValueError]` | `calc.py:62`, `lab > 50` шалгалт | **код** | Хүлээлтийг хэвээр нь үлдээж, тухайн тохиолдлыг `pytest.param`-ийн xfail тэмдэглэгээгээр тэмдэглэв; устгаагүй |

### Давталт (хамралтын мөчлөг)

Хоёр багцын давталтын өмнөх хамралт нь аль хэдийн 100% (Missing багана
хоосон) байсан тул давталтын prompt-уудад («`prompts/ai1.md`,
`ai2.md`-д Iteration 2 гэсэн хэсэгт бүрэн эхээр нь хадгалсан) хамралтын
тоог мэдэгдэж, мөрийн оронд **spec-ийн тохиолдлын бүрэлдэхүүнийг**
шалгах нэмэлт тохиолдол бичүүлсэн. AI1-ийн хувьд: талбар бүрийг spec-ийн
хамгийн их утгаар нь дангаар нь турших, decimal зааг утгууд,
scholarship-ийн яг зааг хослолууд. AI2-ийн хувьд: багц нь att, lab,
quiz1-ийн зөвхөн доод талыг шалгаж байсныг тэмдэглэн, талбар **бүрийн**
дээд талын хүчингүй тохиолдлыг (бусад нь 0) нэмүүлсэн.

- **AI 1 давталт:** +14 тохиолдол (нийт 59). Эхний ажиллуулалтад
  **55 passed, 1 xfailed, 3 failed** (`results/pytest-ai1-iteration-red.txt`);
  3 уналт нь дээрх letter_grade hallucination-ууд байсан тул тэдгээрийг
  засч, эцсийн **58 passed, 1 xfailed** (`results/pytest-ai1-after.txt`).
  Хамралт: өмнө **39/39, 30/30 (100.0%/100.0%)** → дараа **39/39, 30/30
  (100.0%/100.0%)** (`cov-ai1-before.json`, `cov-ai1-after.json`).
- **AI 2 давталт:** +10 тохиолдол (нийт 44). Эхний ажиллуулалтад
  **43 passed, 1 failed** (`results/pytest-ai2-iteration-red.txt`);
  цорын ганц уналт нь `lab=41` тохиолдол байсан тул (код буруу) xfail-ээр
  тэмдэглэж, эцсийн **43 passed, 1 xfailed**
  (`results/pytest-ai2-after.txt`). Хамралт: өмнө **39/39, 30/30**
  → дараа **39/39, 30/30** (`cov-ai2-before.json`, `cov-ai2-after.json`).

### Аль AI нуугдсан алдааг олсон бэ?

AI1 нь **эхний багцдаа** олсон: тэрбээр талбар бүрийг spec-ийн
хамгийн их утгаас 0.01-ээр ихсгэн `ValueError` хүлээх parametrize
жагсаалт үүсгэсэн бөгөөд `lab=40.01` тохиолдол нь кодын эсрэг унасан.
AI2 нь эхний багцдаа **олоогүй**: өөрийн тэргүүн тайлбартаа
`lab ∈ [0,40]` гэж зөв бичсэн ч шалгалтад зөвхөн `lab=-5` (доод тал)
байрлуулсан; давталтын prompt түүний уг дутагдлыг заасаны дараа
`lab=41` тохиолдлыг нэмж, тэгж олсон. Энэ нь спецификацийг өгсөн үед
л боломжтой: LLM нь тестүүдээ spec-ийн oracle-оос үүсгэдэг тул кодтой
зөрүү гарсан тохиолдолд тест нь кодыг буруутгаж чаддаг, харин spec
байхгүйгээр LLM (Pynguin-ийн нэгэн адил) кодын зан төлөвийг хувилах
хүлээлт гаргах байсан нь AI2-ийн scholarship гэх мэт hallucination-уудаар
харагдаж байна.

---

## Харьцуулалт

| Арга | Тест (эцсийн) | Line % | Branch % | Нуугдсан алдааг олсон уу? |
|------|---------------|--------|----------|---------------------------|
| Pynguin | 27 | 38/39 = **97.4%** | 29/30 = **96.7%** | Үгүй |
| Hypothesis | 17 | 38/39 = **97.4%** | 29/30 = **96.7%** | ТИЙМ — `lab=41` (shrunk) |
| AI 1 (GitHub Copilot, GPT-6-luna) | 59 | 39/39 = **100.0%** | 30/30 = **100.0%** | ТИЙМ — `lab=40.01` (эхний багц) |
| AI 2 (NVIDIA Nemotron-3-Nano) | 44 | 39/39 = **100.0%** | 30/30 = **100.0%** | ТИЙМ — `lab=41` (давталт-2; эхний багцад үгүй) |

Тоо бүр `results/`-ийн JSON болон `covpct-*.txt` файлуудаас авсан
(`cov-pynguin.json`, `cov-hypothesis.json`, `cov-ai1-after.json`, `cov-ai2-after.json`).

### Нэмэлт: mutmut mutation шалгуур

`pyproject.toml`-ийн `[tool.mutmut]` хэсгийн
`pytest_add_cli_args_test_selection`-г багц бүрд солин
`mutmut run` болон `mutmut results`-ийг ажиллуулсан
(`results/mutmut-pynguin.txt`, `results/mutmut-hypothesis.txt`,
`results/mutmut-ai1.txt`, `results/mutmut-ai2.txt`; туршилтын дараа
сонголтын мөрийг starter-ийн утгад нь буцаасан). 107 мутантын үр дүн:

| Багц | Killed | Survived | Mutation score |
|------|--------|----------|----------------|
| Pynguin | 52 | 55 | 48.6% |
| Hypothesis | 69 | 38 | 64.5% |
| AI 1 (Copilot) | 80 | 27 | 74.8% |
| AI 2 (Nemotron) | 75 | 32 | 70.1% |

Хамралтын дарааллаас ялгаатай нь mutation score нь assertion-ийн
хүчийг ялгаж байна: ~97% хамралттай Pynguin хамгийн бага мутант
алсан (тэрний assert-ууд нь утгагүй оролтуудын одоогийн гаралтыг л
тэмдэглэдэг тул тогтмол ба зааг утгын мутантууд амьд үлдэнэ),
харин яг зааг утгууд дээрх хүлээлтүүдтэй AI багцууд хамгийн олон
мутант алсан. Hypothesis нь spec-ийг дахин илэрхийлдэг ассертуудтай ч
санамсаргүй жишээнүүд нь яг зааг дээрх утгуудад (жишээ нь 3.8) ховор
таарах тул дунд зэрэг оноотой байна.

---

## Дүгнэлт

Ижил calc.py дээр Pynguin хамралтаар өндөр (Line 97.4%, Branch 96.7%) боловч нуугдсан lab алдааг бариагүй нь түүний regression oracle одоогийн зан төлөвийг л тэмдэглэдэгтэй холбоотой байв. Hypothesis нь талбар бүрийг spec мужаас гадуур, бусад талбарыг муж дотор үүсгэх алдааны гэрээгээр алдааг олж, lab=41 гэсэн хамгийн жижиг сөрөг жишээг shrinking хийж өгсөн нь шинж чанарын хүчин чадлыг харууллаа. LLM хоёр туслах хоёулаа spec-ийг oracle болгон ашигласан тул AI1 эхний багцдаа, AI2 давталтын дараа lab нь 40-өөс дээш тохиолдлыг барьсан боловч LLM мөн spec зөрчсөн хүлээлтүүдийг гаргасан тул тэдний гаралтыг spec-тай тулгаж ангилах зайлшгүй байв. Хамралт өндөр байна гэдэг нь алдаа олдох баталгаа биш: AI багцууд 100% хамралттай ч AI2 эхэндээ lab-ийн дээд талыг шалгаагүй, Pynguin 97.4% ч алдааг алдсан бол Hypothesis **ижил** 97.4% хамралттайгаар алдааг олсон юм. Лаб 11-д line coverage 100% байх үед mutation score 27% байсантай адил, энд ч хамралт нь код ажилласан эсэхийг, алдаа ололт нь spec-ийн яг зааг утгыг зөв хүлээлтээр шалгасан эсэхийг хэмждэг хоёр өөр чанар байв. Mutmut нэмэлт хэмжилт нь үүнийг баталав: Pynguin 52/107 (48.6%) мутант алж хамгийн сул байсан бол AI1 80/107 (74.8%), AI2 75/107 (70.1%), Hypothesis 69/107 (64.5%) дараалсан бөгөөд энэ нь хамралтын дарааллаас assertion-ийн хүч чанарыг илүү сайн ялгажээ. Практикт шинэ модуль болон business rule-тэй код дээр Hypothesis шинж чанарууд ба LLM-ийн зааг утгын багцыг хослуулах нь алдаа олох чадвар хамгийн өндөртэй хослол байх тул энэ хоёр аргыг хамт хэрэглэх нь зүйтэй. Pynguin-ийг голдуу legacy код дээр хуучин зан төлөвийг regression хамгаалалт болгон барьж үлдээхэд ашиглах нь тохиромжтой бөгөөд түүний гаргасан тестүүдийг уншиж, утгагүй оролтын хэлбэрүүдийг цэвэрлэх шаардлагатай. Эцэст нь аль ч автомат аргыг spec-ийн оронд тавьж болохгүй: автомат хэрэгсэл нь тест үүсгэж, хамралт болон мутант хэмжиж чадах ч аль хүлээлт spec-д нийцэхийг хүн шийдвэрлэн ангилснаар л алдааг баталгаатай барих юм.

---

## Репозиторийн бүтэц ба давтах заавар

```
lab13-autogen/
├── calc.py                 (өөрчлөгдөөгүй; starter-ийн commit-тай ижил)
├── covpct.py
├── pyproject.toml
├── requirements.txt
├── .gitignore
├── README.md
├── prompts/
│   ├── ai1.md              (AI1-ийн prompt-ууд: эхний + давталт-2)
│   └── ai2.md              (AI2-ийн prompt-ууд: эхний + давталт-2)
├── tests_pynguin/test_calc.py
├── tests_hypothesis/test_properties.py
├── tests_ai1/test_calc.py
├── tests_ai2/test_calc.py
└── results/
    ├── pynguin-run.txt, pytest-pynguin.txt, cov-pynguin.json, covpct-pynguin.txt
    ├── hypothesis-bug.txt, pytest-hypothesis.txt, cov-hypothesis.json, covpct-hypothesis.txt
    ├── pytest-ai1-before.txt, cov-ai1-before.json, covpct-ai1-before.txt
    ├── pytest-ai1-iteration-red.txt, pytest-ai1-after.txt, cov-ai1-after.json, covpct-ai1-after.txt
    ├── pytest-ai2-before.txt, cov-ai2-before.json, covpct-ai2-before.txt
    ├── pytest-ai2-iteration-red.txt, pytest-ai2-after.txt, cov-ai2-after.json, covpct-ai2-after.txt
    └── mutmut-pynguin.txt, mutmut-hypothesis.txt, mutmut-ai1.txt, mutmut-ai2.txt
```

Шинэ clone-оос шалгасан: Python 3.12.14 дээр venv үүсгэж,
`pip install -r requirements.txt` хийсний дараа
`pytest tests_pynguin tests_hypothesis tests_ai1 tests_ai2` ажиллуулахад
**143 passed, 4 xfailed** гарсан (xfail-ууд нь Pynguin-ийн test_12 ба
lab алдааг тогтоосон гурван xfail). `venv/`, `.hypothesis/`,
`__pycache__/`, `mutants/` болон багшийн `.docx` / starter файлууд
репод ороогүй.

Дахин ажиллуулах:

```bash
python3.12 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
export PYNGUIN_DANGER_AWARE=1
pynguin --project-path . --module-name calc --output-path tests_pynguin --maximum-search-time 60
pytest tests_pynguin tests_hypothesis tests_ai1 tests_ai2
```

Энэ тайланг бэлтгэхдээ AI туслахууд ашигласан: Хэсэг C-ийн хоёр багцыг
Copilot (GPT-6-luna) болон NVIDIA Nemotron тус тус үүсгэсэн бөгөөд
тэдгээрийн prompt-ууд `prompts/`-д хадгалагдсан; бүх гаралтыг өөрөө
ажиллуулж, spec-тай тулган ямар мөр, ямар тоо гарахыг `results/`-ийн
файлуудтай тулгаж шалгасан. Улаан тест бүрийг spec-тай харьцуулан
ангилж, AI-ийн hallucination-ийг засч, кодын алдааг баталсан тохиолдлуудыг
устгалгүйгээр `xfail(strict=True)`-ээр тогтоосон.
