# AI-use log

## 1. Tool, tier, date
- Tool: Claude (Anthropic), chat interface (claude.ai)
- Tier: <fill in: free / Pro>
- Date: 2 December 2026 (one continuous chat session)

## 2. Prompts (verbatim)

All my messages in the chat, in order. (The first message has the assignment text, a screenshot and uploaded files are mentioned where I attached them.)

**Prompt 1** (pasted the assignment text)

~~~text
Tomorrow's practical (Thursday, 26 November) is dedicated to a new homework assignment. It is MANDATORY for everyone. It was introduced in the lecture on 23 November as a bonus; it is now a regular homework assignment that counts towards your grade. Also, tomorrow you can work at home or in class. It's your own time to work on it. You don't have to be in the classroom or on Zoom. Please take your time to work on the assignment. You can come to the room and work there if you wish.

HOMEWORK: "Religion in Europe, 2036" (individual)

Question: what will religion in Europe look like in 2036 — who will believe, who will belong, and who will practise?

Data: the joint EVS/WVS file (free after registering with GESIS or WVSA). Choose one European country other than Poland with at least three survey waves.

What you build:
1. A small system (code or notebook) that calculates believing, belonging and practice by birth cohort and by wave.
2. A forecast of each of the three dimensions to 2036, with a range (not a single number).
3. A self-test: use your system to "predict" a past wave you already have (a back-cast) and show how close it gets.
4. A one-page scenario for a general reader: what religion in your country will look like in 2036, and why.
5. YOUR OWN FORECAST — AT THE END. After you have finished the analysis, write in your own words your forecast for 2036 for the three dimensions (believing, belonging, practice): 5–7 lines, with your reasons. Save it as MY_FORECAST.md and commit it to your repository as your last step.

AI-use log (required), with four elements:
- tool, tier and date;
- your exact prompts, verbatim;
- what you did with the AI's output, and why;
- at least one claim checked against a named source.
The free version of Gemini is sufficient.

Timing:
- Start: Thursday, 26 November, 9:00 (the practical that day is independent work on this assignment).
- Deadline: Thursday, 3 December, 12:00 (noon), Kyiv time.
- Late work: up to 3 days late with a 50% penalty, as in the syllabus.

HOW TO SUBMIT — IMPORTANT, please follow exactly:
1. Create your OWN GitHub repository (personal, not your group's). Make it public so that I can open it without an invitation.
2. Put everything in it: the code/notebook, the results (tables and charts), the one-page scenario, MY_FORECAST.md, and the AI-use log (for example, as AI_log.md).
3. Send me a separate email (a new message, not a reply to this one) to [tbrik@kse.org.ua](mailto:tbrik@kse.org.ua) with:
- Subject: Sociology HW Religion 2036 – First name Last name
- Body: the link to your repository.
Submissions are collected automatically from these emails. A repository I have not received by email, or an email without a link, will not be counted що тут треба робити
~~~

**Prompt 2**

~~~text
https://www.worldvaluessurvey.org/WVSEVStrend.jsp я обрала ось цей сайт щоб закачати дані, я не рощумію які дані мені треба
~~~

**Prompt 3** (with a screenshot of the GESIS download page)

~~~text
що нажимати
~~~

**Prompt 4**

~~~text
суть в тому що я повинна зробити своє завдання за допомогою тебе, зрозуміло?
~~~

**Prompt 5** (with the uploaded ZA7503 .dta zip and codebook PDF)

~~~text
Я хочу францію
~~~

**Prompt 6**

~~~text
я вирішила взяти Німеччину все-таки. Тільки час не роби сам все завдання я буду поетапно писати щоб точно все правильно було
~~~

**Prompt 7**

~~~text
ні це все завдання повинен робити ти а я буду казати що саме крок за кроком
~~~

**Prompt 8**

~~~text
про Францію взагалі не треба
~~~

**Prompt 9**

~~~text
Побудуй свою систему аналізу даних
Найважливіша технічна частина
Викладач пише:

* A small system (code or notebook) that calculates believing, belonging and practice by birth cohort and by wave.*

Що це означає?

Тобі потрібно створити код або notebook, який автоматично обчислює рівень релігійності для різних поколінь і різних років опитування.

Розберімо кожен елемент.

4.1. Birth cohort — покоління за роком народження

Ти не просто порівнюєш усіх респондентів країни. Ти порівнюєш людей, народжених у різні періоди.

Наприклад, можна створити такі групи:
Покоління	Роки народження
Cohort 1	1940–1959
Cohort 2	1960–1979
Cohort 3	1980–1999
Cohort 4	2000–2010

Це приклад поділу, який потрібно буде обґрунтувати з урахуванням віку респондентів і наявних даних.

Ти маєш з'ясувати, наприклад:
- Чи частіше старші покоління вірять у Бога?
- Чи молодші покоління рідше ідентифікують себе з релігією?
- Чи відрізняється відвідування церкви між поколіннями?
~~~

**Prompt 10**

~~~text
Що саме має рахувати код?
Для кожного покоління та кожної хвилі:

* % людей, які вірять у Бога (Believing);
* % людей, які ідентифікують себе з релігією (Belonging);
* % людей, які відвідують релігійні служби (Practising).
~~~

**Prompt 11**

~~~text
Побудуй прогноз на 2036 рік
Обов'язкова частина
Тепер, коли ти знаєш, як змінювалася релігійність у минулому, потрібно спрогнозувати її майбутнє.

І тут є важлива деталь:

Викладач не хоче бачити лише одне число. Він хоче range — діапазон прогнозу.

Наприклад, замість:
In 2036, 40% of the population will believe in God.

Ти маєш написати:
In 2036, approximately 35–45% of the population is expected to believe in God.

Тобто ти маєш спрогнозувати три показники:
Dimension	Forecast for 2036
Believing	35–45%
Belonging	30–40%
Practising	15–25%

Це лише приклад формату, а не справжній прогноз.

Як отримати ці цифри?

Можна використати просту статистичну модель:
1. Взяти історичні показники з усіх хвиль.
2. Побудувати графік зміни кожного показника.
3. Визначити тенденцію (наприклад, зниження на певну кількість відсоткових пунктів).
4. Використати цю тенденцію для екстраполяції до 2036 року.
5. Побудувати діапазон, який відображатиме невизначеність прогнозу.
Для початку достатньо лінійної регресії, якщо вона доречна для твоїх даних. Але потрібно пам'ятати, що прогноз на 2036 рік — це не гарантія майбутнього.

Для кращої роботи я рекомендую побудувати три сценарії:
Optimistic / slower secularisation

Релігійність зменшується повільніше, ніж показували попередні тенденції.

Baseline / continuation of current trends

Поточна тенденція продовжується.

Pessimistic / faster secularisation

Релігійність зменшується швидше, ніж очікувалося.

Це допоможе обґрунтувати діапазон, а не просто взяти випадкові числа.

Важливо: якщо ти робиш три сценарії, поясни, як саме отримала їхні межі. Можна використовувати інтервали прогнозу статистичної моделі або прозорі припущення про темпи змін. Не видавай довільні межі за статистично розрахований confidence interval.
~~~

**Prompt 12**

~~~text
Зроби Self-test — перевір свою систему
Це дуже цікава частина завдання.

Викладач хоче переконатися, що твоя система не просто створює красиві графіки, а справді здатна прогнозувати.

Тому потрібно провести back-cast.

Що це таке?

Back-cast — це прогноз у минуле.

Наприклад, у тебе є дані за 2008, 2017 та 2022 роки.

Ти можеш зробити наступне:
1. Взяти дані за 2008 і 2017 роки.
2. Побудувати на їх основі прогноз для 2022 року.
3. Порівняти свій прогноз із реальними результатами опитування 2022 року.
4. Показати, наскільки близько твоя модель спрогнозувала реальність.
Приклад:
Indicator	Actual 2022	Predicted 2022	Error
Believing	55%	58%	3 pp
Belonging	50%	47%	3 pp
Practising	25%	30%	5 pp

pp = percentage points (відсоткові пункти).

У цьому прикладі модель помилилася на 3, 3 та 5 відсоткових пунктів відповідно.

Після цього напиши короткий висновок:
- Який показник вдалося спрогнозувати найточніше?
- Який мав найбільшу похибку?
- Чому модель могла помилитися?
- Чи можна довіряти такому прогнозу на 2036 рік?
Це дуже важливо: навіть якщо прогноз виявився неточним, це не означає, що робота погана. Навпаки, чесна оцінка обмежень моделі показує, що ти розумієш методологію.
~~~

**Prompt 13**

~~~text
Напиши One-page scenario
Тут потрібно написати приблизно одну сторінку тексту для звичайного читача, не для викладача-статистика.
Тобто ти маєш пояснити, якою буде релігія у твоїй країні у 2036 році.
Це не має бути просто таблиця з числами. Це має бути невеликий аналітичний текст, який розповідає історію майбутніх змін.
Я рекомендую таку структуру:
Paragraph 1. Introduction

* Яку країну ти досліджувала?
* Чому цікаво дослідити її релігійне майбутнє?
* Яке головне питання твого дослідження?

Paragraph 2. What the data tells us

* Що показують попередні хвилі опитувань?
* Як відрізняються покоління?
* Які тенденції можна побачити?

Paragraph 3. The future of believing, belonging and practising

* Який рівень віри очікується у 2036 році?
* Скільки людей будуть ідентифікувати себе з релігією?
* Як зміниться відвідування релігійних служб?

Тут обов'язково використай результати власного прогнозу.
Paragraph 4. Why might this happen?
Поясни причини можливих змін:

* зміна цінностей молодих поколінь;
* секуляризація;
* освіта;
* урбанізація;
* сімейні традиції;
* міграція;
* соціальні та політичні зміни.

Не потрібно стверджувати, що всі ці фактори доведено впливають на твої результати. Розрізняй те, що безпосередньо показують дані, та те, що є можливим поясненням.
Paragraph 5. Conclusion
Якою ти бачиш релігію у 2036 році? Чи зникатиме вона, трансформуватиметься, чи просто змінюватиме форму?
~~~

**Prompt 14**

~~~text
отже надішли все що у нас вийшло
~~~

**Prompt 15**

~~~text
з репозиторієм
~~~

**Prompt 16**

~~~text
`AI_log.md` заповни цей файл спираючись на нашу розмову
~~~

**Prompt 17**

~~~text
на скільки ти оціниш цю роботу, якщо б ти був професором з соціології
~~~

**Prompt 18**

~~~text
передивись щодо діапазонів, можливо можна покращити
~~~

**Prompt 19**

~~~text
а як зробити notebook чи можеш ти його зробити
~~~

**Prompt 20**

~~~text
заповни AI_log.md за схемою яку я надавала по всій нашій розмові
~~~

## 3. What I did with the AI's output, and why

I used Claude to carry out the analysis and directed it step by step (prompts 6-7 and 9-13, 18-19). The code, tables, charts, the notebook and the first draft of the scenario text were produced by Claude, not written by me. What happened with each part:

- **Data download (prompts 1-3).** I asked which data I need. Claude explained the EVS/WVS files and told me to take the EVS Trend File (ZA7503, Stata .dta) and its codebook, because it covers Europe, has five waves and needs no merging with the WVS data. I downloaded both from GESIS and uploaded them to the chat.
- **Role of the AI (prompts 4, 6, 7).** I told Claude that the assignment is to be done with its help and that it should do the work while I give the steps. Claude pointed out that the AI use must be logged and that MY_FORECAST.md has to be in my own words; I am writing that file myself.
- **Country (prompts 5, 6, 8).** I first asked for France, then switched to Germany. All results in this repository are for Germany only.
- **East and West Germany.** Claude checked how Germany is coded in the file and reported that East Germany appears only from 1990 and is far less religious than the West (for example, belonging in 2017: West 72%, East 27%), so a single German series would mix generational change with a change in the sample. It proposed analysing West and East separately and dropping Berlin (mixed, small samples). I continued with this approach, because it avoids that distortion.
- **Measures (prompt 10).** Believing = believes in God (F050), belonging = belongs to a denomination (F024), practising = attends services at least monthly (F028 codes 1-3). Claude explained that F024 (formal belonging) is the standard measure of belonging, whereas F034 (religious person) is closer to self-identification, and that a monthly threshold gives stable percentages (a weekly threshold would be 2-5% in the East).
- **Cohorts (prompt 9).** Claude used 10-year birth cohorts (before 1930 up to 1980+) instead of the 2000-2010 cohort in my example, because respondents are adults and the last wave is 2017, so nobody was born after about 1999; cells with fewer than 30 answers are left empty.
- **Forecast (prompt 11).** Claude fitted a logistic model with birth year and survey year, applied it to the expected adult population in 2027 and 2036, and compared it with a simple linear trend of the wave averages as a sanity check. It gave three scenarios: baseline = central estimate, optimistic and pessimistic = upper and lower end of the range. It explained that the range is not a confidence interval.
- **Back-cast (prompt 12).** Claude "predicted" West 2008 (from 1981-1999), West 2017 (from 1981-2008) and East 2017 (from 1990-2008). The mean absolute error was 5.2 pp for the model against 5.3 pp for a naive "no change" baseline; the largest errors were West belonging 2017 (+11.1 pp), East believing 2017 (-12.1 pp) and West practice 2008 (+10.0 pp). The model predicts West belief well (about 1.2 pp) but not the sharp drops in belonging and practice.
- **One-page scenario (prompt 13).** Claude wrote it in English from the results and separated what the data show from possible explanations (values, education, urbanisation, migration, church tax and others), which are not tested in this analysis.
- **Assessment (prompt 17).** I asked how Claude would grade the work as a sociology professor. It estimated about 85-90 out of 100 for the technical part, and named as weaknesses: ranges narrower than the back-cast errors, the unexplained drop in 2017, only five waves with a linear period effect, the small East sample in 2017, and the assumed 19% East share.
- **Ranges (prompt 18).** After I asked to reconsider the ranges, Claude noticed that they were narrower than the back-cast errors and added a second, wider range that includes the back-cast model error (RMSE per dimension, scaled by the forecast horizon). Both ranges are now reported (for Germany in 2036: believing 54-60% core / 41-75% full, belonging 49-66% / 34-71%, practising 14-18% / 2-30%) and described as assumption-based, not confidence intervals. The scenario text, README and charts were updated.
- **Notebook (prompt 19).** Claude generated a Jupyter notebook from the same code with the results and charts included (religion2036_germany.ipynb), alongside the script analysis.py. In Claude's environment the notebook code was run from the same data and gave the same numbers as the script; opening the notebook in Jupyter itself was not tested there.
- **Submission files (prompts 14, 15, 20).** Claude packaged the code, results, scenario, README and this log, and explained how to create the public GitHub repository and send the email.
- **MY_FORECAST.md.** Not written by AI. I write it myself, in my own words, after the analysis, as the last commit.

## 4. Claim checked against a named source

- **Claim from the AI:** in the EVS Trend File, F050 is "Believe in: God" (1 = yes), F024 is "Belong to religious denomination" (1 = yes), F028 is "How often do you attend religious services" (categories 1-3 = more than once a week, once a week, once a month), and German respondents in the West and East can be told apart by the regional codes (X048_EVS 276001-276010 and 276017-276019 = West; 276012-276016 and 276020-276034 = East; in later waves via NUTS-1 codes).
- **Source:** EVS Trend File 1981-2017, GESIS Data Archive, ZA7503, version 3.0.0: the codebook (ZA7503_cdb.pdf, entries F050, F024, F028, X048_EVS) and the variable labels in the .dta file, https://doi.org/10.4232/1.14021.
- **How it was checked:** during the session, with my uploaded codebook and data file, Claude read the variable labels from the .dta file and compared the value codes and German regional codes with the codebook text.
- **Result:** the labels, the 0/1 coding of F024 and F050, the attendance categories of F028 and the West/East regional codes matched what Claude had stated.
- **Limitation of the check:** the claim was verified in the same session by the AI against my codebook, so it is not an independent check of the survey itself.
