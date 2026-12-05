#!/usr/bin/env python3
"""
IS 4487 - Business Analytics Exam Trainer  (Midterm + Final)
============================================================
One self-contained file.  Python 3.8+ with tkinter (ships with Python).

    python IS4487_Trainer.py

When it opens you pick MIDTERM or FINAL.  The two are kept completely separate: each has its own questions,
short answers, flashcards, skills, cheat sheets, exam simulation and saved progress, and nothing from one ever
shows up in the other.  "Switch exam" on the home screen takes you back to the choice.

The quizzes need nothing else.  The CODE LAB (dev mode) and the live cheat-sheet results run real pandas /
scikit-learn code, so for those install the course libraries once:

    pip install pandas matplotlib seaborn scikit-learn

WHO WROTE WHAT  (every question is tagged on screen)
  MIDTERM  (155 questions)
  * YOUR PROFESSOR'S: only the Canvas practice exam (PM1-PM22; Q21 is the essay E1) and the review-page
    samples (RP1-RP5), 26 questions plus 1 essay.  Canvas never showed the answer key, so the keys for these
    were worked out from the readings and labs.  Some PM answer choices are shortened from the Canvas
    wording, and the code shown with PM3, PM7, PM8, RP2, RP4 and RP5 was added so the Code Lab can run it.
  * PRACTICE QUESTIONS: everything else (75 concept drills, 37 code-reading questions, 17 business cases,
    essays E2-E9, the model answers and all 64 flashcards).  They are practice questions meant to match
    your professor's style, not actual exam questions.
  FINAL  (172 questions)
  * YOUR PROFESSOR'S: only the Canvas practice final (FP1-FP15; Q11 is the short answer FE1) and the one sample
    question on the Week 15 review page (FR1): 15 questions plus 1 short answer, in his wording.  Canvas never
    showed an answer key, so the keys were worked out from the course material.  The code shown with FP8 and
    FP9 was added so the Code Lab can run it; the fraud-detection code and output (FP12-FP15) are the ones on
    the practice exam.
  * PRACTICE QUESTIONS: everything else (111 concept drills, 22 code questions, 24 case-study questions in
    6 sets, short answers FE2-FE15, the model answers and all 91 flashcards), written from the review page's
    topic list and the Week 9-14 demos, labs and assignments.  Practice questions, not actual exam questions.
    The case studies use small made-up datasets with the course's column names, and their printed output is
    what the code really prints.

What's inside (for each exam)
  * The professor's practice exam (+ review-page samples), Professor's Questions Only, Concept Drills by
    week / topic, code questions, case questions, and an EXAM SIMULATION
      - Midterm: 40 questions + 2 essays on a 60-minute clock
      - Final: 35 items shaped like the Week 15 review page describes (8 case-study questions in 2 sets,
        2 "which code works?" questions, 2-3 select-all / matching questions, other multiple choice and
        4 short answers) on a 70-minute clock
  * CODE LAB (press F2 on any question): runs the question's code ONE STATEMENT AT A TIME and shows exactly
    what each line changed - rows, columns, types, missing values, new variables, printed output and charts -
    with an optional "predict first" mode.  The Final's scikit-learn code (trees, forests, K-Means, SVM,
    Naive Bayes, regression, neural nets) runs here too
  * When you miss a question: why the right answer is right, why YOUR pick isn't (hand-written notes on
    the tricky options), what the code really outputs, the code narrated in words, and the key terms to review
  * CHEAT SHEETS (F3) with calculators and a Try-it box
      - Midterm: pandas toolkit with live results, formulas, CRISP-DM, data types & prep, business
        understanding; IQR fences, z-score, min-max, describe-my-numbers
      - Final: how each model works, building & tuning, confusion matrix & metrics, clustering, regression &
        K-NN, text analytics & LLMs, code patterns, first-half recap; confusion-matrix metrics, profit,
        information gain, regression errors, sigmoid
    (The real final allows one sheet of HANDWRITTEN notes only: these sheets are for studying.)
  * Short essays (Midterm) / 2-3 sentence short answers (Final) with a live word count and a key-point
    checker, flashcards you can mark as known, Weak Spots (your accuracy by topic and skill, saved between
    sessions), colored code, light / dark mode

Safety notes
  * Everything runs locally: no network access.  The one file this trainer writes is your progress,
    ~/.is4487_trainer_progress.json (accuracy per question + known flashcards, Midterm and Final side by
    side).  Weak Spots can erase the progress of the exam that is open.
  * Code that runs in the Code Lab / Playground / Try-it box (including the built-in questions) is limited:
    8-second time limit, imports restricted to pandas / numpy / matplotlib / seaborn / scikit-learn / math-style
    modules, no open(), no exec/eval, no writing files, no network, no subprocesses, and read_csv only knows
    the embedded course datasets.  This is a safety net, not a security sandbox, so only paste code you trust.
  * The datasets are small embedded SAMPLES of the real lab files, so some counts differ from the full files.
"""
import ast
import base64
import builtins
import contextlib
import csv
import io
import json
import keyword
import os
import random
import re
import sys
import textwrap
import time
import tokenize
import warnings

import textwrap

# ===========================================================================
# Embedded datasets (small samples of the real lab files)
# ===========================================================================
DATA = {}

# Lab 6/7 - megatelco_leave_survey_data_cleaning_v2.csv (40 real rows, chosen
# so the sample still has the missing values, outliers and duplicate the full
# file has)
DATA["megatelco"] = """college,income,data_overage_mb,data_leftover_mb,data_mb_used,text_message_count,house,handset_price,over_15mins_calls_per_month,average_call_duration,reported_satisfaction,reported_usage_level,considering_change_of_plan,leave,id,operating_system
one,370398.0,232,80.0,6981.0,173,1288667,1222.0,4.0,16.0,low,low,no,STAY,14432,IOS
one,385283.0,237,39.0,2700.0,134,992299,-200.0,15.0,18.0,low,low,,STAY,488,IOS
zero,140516.0,0,0.0,2040.0,83,484244,1313.0,,10.0,low,low,yes,LEAVE,13391,IOS
one,112549.0,61,0.0,2678.0,155,650876,271.0,3.0,10.0,low,low,no,LEAVE,789,Android
zero,430430.0,0,89.0,,83,1312382,766.0,0.0,1.0,low,low,yes,STAY,9,Android
one,269289.0,161,52.0,949.0,136,1125604,1261.0,4.0,5000.0,low,low,yes,STAY,743,IOS
one,112128.0,217,0.0,3615.0,141,1185468,432.0,23.0,9.0,low,low,yes,LEAVE,15422,Android
zero,74302.0,0,0.0,7951.0,135,1220756,455.0,0.0,8.0,high,low,no,STAY,10765,Android
one,279209.0,0,10.0,3317.0,96,1070968,125000.0,1.0,1.0,high,low,no,STAY,5395,Android
zero,323277.0,177,7.0,3797.0,128,848675,363.0,20.0,6.0,high,high,yes,STAY,7417,Android
zero,338040.0,0,54.0,1164.0,215,860666,857.0,0.0,2.0,low,low,yes,STAY,3669,IOS
one,65967.0,0,0.0,5880.0,94,702787,518.0,0.0,,high,high,yes,LEAVE,9356,Android
zero,413235.0,213,55.0,7896.0,191,1043633,759.0,13.0,7.0,low,low,yes,STAY,8315,Android
one,87425.0,128,24.0,2500.0,126,362948,761.0,0.0,5.0,low,low,yes,LEAVE,16080,Android
one,177897.0,69,16.0,3542.0,114,920016,1339.0,5.0,9.0,low,high,,STAY,7954,IOS
one,170684.0,263,56.0,6851.0,141,507359,312.0,0.0,13.0,low,low,no,LEAVE,22256,Android
zero,231332.0,255,82.0,2883.0,200,612489,1130.0,17.0,7.0,low,low,no,STAY,13108,IOS
zero,101978.0,179,46.0,5281.0,116,1204092,396.0,14.0,8.0,low,low,,STAY,10186,Android
zero,360737.0,71,27.0,,90,522645,1060.0,5.0,2.0,low,high,yes,LEAVE,8470,IOS
one,,0,0.0,7091.0,125,524422,850.0,1.0,14.0,high,low,,LEAVE,17243,IOS
zero,119105.0,112,60.0,7825.0,92,1366352,999.0,34.0,13.0,avg,low,yes,STAY,7741,IOS
one,58967.0,0,,4456.0,62,413376,431.0,1.0,1.0,high,high,yes,LEAVE,17643,Android
one,109552.0,73,62.0,621.0,130,1219203,648.0,3.0,2.0,low,high,yes,STAY,19922,Android
one,138785.0,303,11.0,6371.0,5000,1101434,1149.0,22.0,10.0,high,low,no,STAY,12638,IOS
zero,-65000.0,0,0.0,6444.0,160,542857,993.0,0.0,11.0,low,high,no,STAY,467,IOS
one,368308.0,187,0.0,6922.0,126,582124,,13.0,11.0,avg,high,yes,STAY,16231,Android
zero,230792.0,169,0.0,7653.0,196,496113,1281.0,10.0,14.0,low,low,,LEAVE,16771,IOS
one,324903.0,129,5.0,4056.0,204,368142,705.0,21.0,6.0,low,low,no,LEAVE,13678,Android
one,343617.0,289,72.0,5471.0,84,991036,347.0,3.0,13.0,high,high,yes,LEAVE,19997,Android
zero,315761.0,199,0.0,2975.0,54,951428,,14.0,11.0,low,low,yes,LEAVE,2738,Android
zero,145400.0,171,55.0,1931.0,89,696987,693.0,6.0,9.0,low,low,yes,STAY,19826,Android
one,212173.0,293,5.0,4437.0,101,826252,530.0,5.0,15.0,avg,high,yes,LEAVE,19656,Android
zero,299921.0,143,9.0,4306.0,209,1225172,823.0,10.0,7.0,high,low,yes,STAY,16168,IOS
zero,280581.0,0,0.0,1275.0,98,349262,359.0,1.0,,high,high,yes,LEAVE,13884,Android
zero,72590.0,0,34.0,2142.0,106,-463,469.0,0.0,1.0,low,low,no,LEAVE,3419,Android
one,324903.0,129,5.0,4056.0,204,368142,705.0,21.0,6.0,low,low,no,LEAVE,13678,Android
one,,210,18.0,1299.0,128,1409759,280.0,29.0,6.0,low,low,no,STAY,18206,Android
one,67952.0,263,13.0,4544.0,183,378271,308.0,,4.0,avg,high,yes,LEAVE,7774,Android
one,343653.0,59,,5073.0,105,894148,887.0,5.0,9.0,low,low,yes,STAY,6852,IOS
one,57164.0,177,70.0,2792.0,157,1157502,569.0,0.0,9.0,high,low,yes,STAY,12359,Android
"""

# Practice Midterm - Spotifool dataset (the 22 rows shown in the exam image)
DATA["spotifool"] = """song_id,artist_popularity,song_duration,danceability,energy,loudness,speechiness,acousticness,instrumentalness,tempo,valence,downloads
1,52,195,0.482893,0.623953,-14.923,0.907195,0.595132,0.913788,113,0.699641,43043
2,93,273,0.556849,0.411295,-18.0401,0.670732,0.009924,0.952815,174,0.989952,15059
3,15,263,0.318169,0.658824,-25.6088,0.560441,0.464095,0.326743,198,0.303155,33639
4,72,298,0.203353,0.141168,-18.974,0.110989,0.963499,0.354425,147,0.45091,9302
5,61,205,0.649558,0.884383,-27.9548,0.447056,0.519032,0.505634,108,0.532043,74343
6,21,148,0.359767,0.97614,-29.2256,0.460358,0.677542,0.941121,174,0.224214,40705
7,83,188,0.623114,0.97199,-25.945,0.864564,0.311864,0.876319,122,0.172935,99250
8,87,166,0.238926,0.774687,-1.10655,0.546648,0.773991,0.102568,163,0.846751,34659
9,75,213,0.533026,0.217078,-13.5141,0.380401,0.772921,0.392731,142,0.979115,12016
10,75,263,0.57933,0.782437,-1.02534,0.9768,0.521296,0.553371,162,0.464253,50992
11,88,295,0.146641,0.122128,-17.0251,0.110721,0.976014,0.503132,76,0.178885,29586
12,100,204,0.402944,0.119911,-20.6455,0.422548,0.12555,0.193863,65,0.159231,30980
13,24,158,0.220973,0.391249,-14.8157,0.042025,0.016948,0.858817,87,0.902186,52591
14,3,219,0.157037,0.539779,-16.8146,0.739904,0.770158,0.676941,97,0.517433,48266
15,22,152,0.990964,0.793367,-26.8301,0.918077,0.807156,0.837908,178,0.388025,39237
16,53,220,0.390118,0.714966,-10.7752,0.280037,0.120207,0.858764,96,0.528815,9765
17,2,142,0.828887,0.501312,-23.5189,0.858342,0.265583,0.748356,174,0.386474,71490
18,88,129,0.329177,0.346264,-11.4124,0.292218,0.017552,0.439211,127,0.540132,92217
19,30,188,0.713352,0.997412,-10.494,0.91077,0.293309,0.610547,102,0.873601,15886
20,38,219,0.784205,0.483563,-25.4393,0.753962,0.773142,0.160365,117,0.633071,37925
21,2,153,0.636075,0.506248,-28.1595,0.804907,0.517961,0.673645,72,0.725188,43754
22,64,299,0.524419,0.247261,-6.57715,0.018007,0.348096,0.179253,111,0.428204,90363
"""

# Labs 4/5 - rent.csv (30 real San Francisco listings, text columns removed)
DATA["rent"] = """post_id,year,nhood,city,price,beds,baths,sqft,room_in_apt
pre2013_66045,2012,san francisco,san francisco,590,1,,895,0
pre2013_145191,2006,outer sunset,san francisco,1250,2,,,0
pre2013_39815,2011,civic / van ness,san francisco,1225,0,,,0
pre2013_94140,2004,lower pac hts,san francisco,2650,2,,,0
pre2013_145680,2006,nob hill,san francisco,2400,1,,,0
pre2013_100405,2004,mission district,san francisco,1425,1,,,0
4262676260,2013,nob hill,san francisco,2650,1,,950,0
pre2013_142749,2005,inner richmond,san francisco,1450,2,1,,0
pre2013_93496,2004,mission district,san francisco,2400,3,,,0
pre2013_94203,2004,marina / cow hollow,san francisco,1414,2,,,0
pre2013_158237,2006,san francisco,san francisco,1325,1,1,,0
pre2013_1028,2006,castro,san francisco,2900,2,,,0
5461285625,2016,bernal,san francisco,2995,2,,900,0
pre2013_99561,2004,USF / anza vista,san francisco,1090,0,,,0
4771972949,2014,pacific heights,san francisco,2850,0,1,,0
pre2013_97644,2004,outer richmond,san francisco,1200,2,,,0
3562468438,2013,inner sunset,san francisco,2523,1,,644,0
pre2013_89605,2004,mission district,san francisco,900,0,,,0
pre2013_96457,2004,presidio hts / laurel hts / lake st,san francisco,1350,1,,,0
pre2013_55240,2012,financial district,san francisco,2800,3,2,1500,0
5280403483,2015,nob hill,san francisco,4445,1,,,0
pre2013_69936,2012,mission district,san francisco,2550,2,,,0
pre2013_58752,2012,SOMA / south beach,san francisco,3880,2,,1500,0
pre2013_127749,2004,mission district,san francisco,1950,3,,,0
pre2013_130191,2004,haight ashbury,san francisco,2500,2,,,0
5493725126,2016,haight ashbury,san francisco,5250,3,,1700,0
pre2013_125474,2004,presidio hts / laurel hts / lake st,san francisco,1250,1,1,,0
pre2013_136802,2005,marina / cow hollow,san francisco,2500,2,,,0
pre2013_137339,2005,nob hill,san francisco,33000,2,,,0
pre2013_69003,2012,SOMA / south beach,san francisco,4200,2,,14500,0
"""

# Week 5 case - fintrust_loans.csv (30 real rows)
DATA["fintrust"] = """Loan_ID,Gender,Age,Married,Education,EmploymentStatus,ApplicantIncome,LoanAmount,LoanTerm,CreditScore,HasPreviousDefaults,LoanStatus
LN1004,Male,50,No,Not Graduate,Employed,2129,215788.0,,795.0,0,Paid
LN1008,Male,35,No,Not Graduate,Employed,4457,,360.0,604.0,0,Paid
LN1009,Female,63,No,Not Graduate,Unemployed,4642,41506.0,240.0,,0,Paid
LN1012,Male,33,No,Not Graduate,Unemployed,4427,,180.0,686.0,0,Paid
LN1028,Female,45,Yes,Graduate,Self-Employed,6399,,60.0,,1,Paid
LN1164,Female,50,No,Not Graduate,Self-Employed,8854,-24040.0,60.0,657.0,0,Paid
LN1058,Male,22,Yes,Not Graduate,Unemployed,4108,158992.0,120.0,559.0,0,Paid
LN1040,Male,29,Yes,Not Graduate,Employed,9175,73799.0,120.0,753.0,0,Paid
LN1034,Female,61,Yes,Graduate,Unemployed,4312,169180.0,120.0,725.0,0,Paid
LN1102,Female,38,No,Graduate,Employed,6445,82526.0,360.0,636.0,0,Defaulted
LN1184,Male,49,No,Not Graduate,Employed,3943,131483.0,36.0,607.0,0,Paid
LN1198,Male,23,No,Graduate,Self-Employed,4014,224756.0,360.0,600.0,1,Defaulted
LN1095,Female,40,Yes,Not Graduate,Employed,5603,,180.0,640.0,0,Defaulted
LN1029,Female,59,No,Not Graduate,Employed,3857,,60.0,547.0,0,Defaulted
LN1168,Male,47,No,Graduate,Employed,1882,216193.0,240.0,531.0,0,Defaulted
LN1171,Male,41,Yes,Not Graduate,Employed,5305,173127.0,240.0,572.0,1,Paid
LN1018,Female,62,No,Graduate,Unemployed,5585,118857.0,36.0,652.0,0,Defaulted
LN1011,Male,56,Yes,Graduate,Employed,4061,122753.0,360.0,679.0,0,Paid
LN1089,Female,40,No,Graduate,Self-Employed,5123,194325.0,36.0,510.0,0,Paid
LN1110,Female,50,No,Graduate,Employed,5255,195991.0,60.0,664.0,0,Paid
LN1118,Female,32,Yes,Graduate,Self-Employed,7673,99694.0,,671.0,0,Paid
LN1159,Female,37,Yes,Not Graduate,Unemployed,5223,102465.0,36.0,689.0,1,Paid
LN1035,Male,23,No,Not Graduate,Employed,4539,31513.0,120.0,647.0,1,Paid
LN1136,Male,60,Yes,Not Graduate,Self-Employed,6278,125201.0,360.0,637.0,0,Defaulted
LN1059,Male,48,Yes,Graduate,Employed,5882,133257.0,180.0,731.0,0,Defaulted
LN1051,Female,32,Yes,Not Graduate,Unemployed,3451,,180.0,624.0,0,Paid
LN1016,Female,48,Yes,Graduate,Unemployed,1245,257761.0,180.0,770.0,0,Defaulted
LN1044,Female,64,Yes,Not Graduate,Unemployed,4097,178698.0,120.0,684.0,0,Defaulted
LN1094,Female,39,Yes,Not Graduate,Self-Employed,7264,,120.0,796.0,0,Paid
LN1031,Male,21,No,Not Graduate,Employed,3496,175514.0,,723.0,0,Paid
"""

# Week 6 demo/case - streamflow_customer_churn.csv (30 real rows, IDs shortened)
DATA["streamflow"] = """customer_id,signup_date,age,gender,region,monthly_fee,total_streaming_hours,num_devices,plan_type,support_tickets_last_6mo,churned
C001,2025-07-22,28.0,Male,North,10.89,106.2,4,,0,0
C002,2025-04-24,,Non-binary,North,15.52,125.2,2,Premium,2,1
C003,2023-11-20,39.0,,East,13.39,87.6,4,Premium,2,0
C004,2025-04-21,,Female,North,19.68,49.0,3,Premium,0,0
C005,2023-11-10,,Male,East,9.53,167.3,5,Basic,2,0
C006,2025-05-16,33.0,,North,15.73,152.6,3,Standard,1,0
C007,2024-12-20,-10.0,Male,West,13.96,105.4,3,Standard,1,1
C008,2024-01-26,150.0,Non-binary,South,6.44,92.0,2,Basic,3,0
C009,2025-06-24,71.0,Non-binary,East,6.51,102.4,1,Basic,0,0
C010,2024-03-24,21.0,Non-binary,North,6.18,156.7,1,Standard,1,0
C011,2024-05-13,45.0,Female,East,14.5,166.8,5,Basic,1,0
C012,2025-06-22,62.0,Female,South,17.26,41.4,3,Standard,0,0
C013,2024-04-19,79.0,,West,19.95,107.4,1,Standard,3,0
C014,2023-12-19,75.0,Non-binary,East,11.1,173.6,3,Standard,1,0
C015,2024-08-10,50.0,Male,North,11.59,30.3,4,Basic,2,1
C016,2023-10-03,61.0,Male,South,17.22,198.3,1,Premium,2,0
C017,2024-11-09,41.0,Male,North,13.32,88.8,1,Premium,0,0
C018,2025-01-29,36.0,Male,East,9.3,144.4,5,Premium,1,0
C019,2025-06-25,25.0,Non-binary,East,17.48,181.1,2,Standard,0,0
C020,2024-06-08,64.0,Non-binary,North,10.49,65.9,5,Premium,0,1
C021,2025-03-31,47.0,Female,South,19.06,75.6,2,Standard,0,0
C022,2024-08-21,62.0,Female,South,14.5,69.2,4,Basic,1,0
C023,2022-13-01,32.0,Male,East,18.48,169.3,2,Basic,2,0
C024,2025-08-01,43.0,Non-binary,East,8.19,104.4,1,Premium,4,0
C025,not a date,78.0,Non-binary,North,17.81,106.0,2,Standard,0,0
C026,2024-04-15,45.0,Female,North,18.59,73.8,1,Basic,1,0
C027,2025-03-07,23.0,Male,West,6.88,112.6,3,Basic,0,0
C028,2024-07-05,53.0,Female,West,19.78,29.6,2,Standard,1,0
C029,2025-02-04,26.0,Non-binary,South,16.16,151.4,3,Premium,1,0
C030,2024-03-23,32.0,Male,West,13.5,180.5,4,Basic,3,0
"""

DATASET_INFO = {
    "megatelco": "Megatelco churn survey (Labs 6 & 7) - 40 real rows incl. missing values, outliers, 1 duplicate",
    "spotifool": "Spotifool song downloads (Practice Midterm) - the 22 rows shown on the exam",
    "rent": "SF rentals (Labs 4 & 5) - 30 real San Francisco listings",
    "fintrust": "FinTrust Bank loans (Week 5 case) - 30 real rows",
    "streamflow": "StreamFlow streaming churn (Week 6 demo/case) - 30 real rows incl. bad ages & dates",
}

# "Lab 6 cleaning steps" used as hidden setup for some questions
LAB6_CLEAN = """\
df['handset_price'] = df['handset_price'].fillna(df['handset_price'].median())
df = df.dropna(subset=['income']).copy()
df.loc[:, 'data_leftover_mb'] = df['data_leftover_mb'].fillna(0)
df.loc[:, 'average_call_duration'] = df['average_call_duration'].fillna(df['average_call_duration'].median())
df.loc[:, 'data_mb_used'] = df['data_mb_used'].fillna(df['data_mb_used'].median())
df = df.drop_duplicates()
"""

MESSY_COLUMNS = """\
df.columns = [' College', 'Income ', 'Data Overage Mb', 'Data Leftover Mb', 'Data Mb Used',
              'Text Message Count', 'House', 'Handset Price', 'Over 15mins Calls Per Month',
              'Average Call Duration', 'Reported Satisfaction', 'Reported Usage Level',
              'Considering Change Of Plan', 'Leave', 'ID', 'Operating System']
"""

SPOTIFOOL_CONTEXT = """\
SPOTIFOOL (music download app) - 500 songs. Key variables:
  artist_popularity (1-100) | song_duration (120-300 sec) | danceability, energy,
  valence (0.1-1.0) | loudness (-30 to 0 dB) | speechiness, acousticness,
  instrumentalness (0-1) | tempo (60-200 BPM)
  downloads (560-100,000)  <-- "This is the TARGET VARIABLE for prediction."
  (type  t  at the answer prompt to see the data table)"""

MEGATELCO_CONTEXT = """\
MEGATELCO (Labs 6 & 7) - telecom customer churn. Columns: college, income, house,
data_overage_mb, data_leftover_mb, data_mb_used, text_message_count,
over_15mins_calls_per_month, average_call_duration, operating_system,
handset_price, reported_satisfaction, reported_usage_level,
considering_change_of_plan, leave (LEAVE/STAY = the target), id (customer id)"""


# ===========================================================================
# Question bank
# ===========================================================================
def code(s):
    return textwrap.dedent(s).strip("\n") if s else None


def Q(qid, group, topic, prompt, choices, answer, why, kind="mc", src=None,
      data=None, setup=None, context=None, source=""):
    """
    group  : "Practice Midterm", "Review Page", "Concepts", "Code Reading", "Business Cases"
    topic  : week/topic tag used for drills and weak-spot tracking
    kind   : "mc" one answer | "multi" select all that apply | "tf" true/false
    src    : pandas code shown in the question (runs in the Code Lab)
    data   : dataset loaded as df before the code runs
    setup  : code that runs first, hidden (shown as 'already ran' in the Code Lab)
    source : where in the course material this comes from
    """
    if kind == "tf":
        choices = ["True", "False"]
    return {"id": qid, "group": group, "topic": topic, "prompt": prompt.strip(),
            "choices": choices, "answer": answer if isinstance(answer, list) else [answer],
            "why": why, "kind": kind, "code": code(src), "data": data,
            "setup": code(setup), "context": context, "source": source}


TOPICS = {
    "W1": "Week 1 - Intro to Business Analytics, CRISP-DM, types of analytics",
    "W2": "Week 2 - Analytical models: supervised/unsupervised, classification/regression",
    "W3": "Week 3 - Business Understanding: objectives, RACI, charter, stakeholders",
    "W4": "Week 4 - Data Understanding: data types, structures, sampling, big data",
    "W5": "Week 5 - EDA: descriptive stats, charts, outliers, ethics",
    "W6": "Week 6 - Data Preparation I: cleaning, validation, leakage",
    "W7": "Week 7 - Data Preparation II: transformation, encoding, scaling, PCA",
    "PY": "Python/pandas code reading (Labs 2-7)",
}

BANK = []


# ---------------------------------------------------------------------------
# PRACTICE MIDTERM (Canvas) - answer key worked out from the readings
# ---------------------------------------------------------------------------
BANK += [
    Q("PM1", "Practice Midterm", "W5",
      "Which of the following best describes Exploratory Data Analysis (EDA)?",
      ["A process used to clean and prepare data for machine learning models.",
       "A technique to summarize and visualize data to identify patterns, trends, and anomalies.",
       "A method of applying deep learning algorithms to understand data relationships.",
       "A process used only for feature engineering in predictive modeling."],
      "A technique to summarize and visualize data to identify patterns, trends, and anomalies.",
      "Week 5 reading: EDA = 'analyzing data sets to summarize their main characteristics using "
      "both visual methods and quantitative techniques.' Cleaning/preparing is the Data "
      "Preparation phase (Week 6), not EDA itself.", source="Week 5 reading - Intro to EDA"),

    Q("PM2", "Practice Midterm", "W5",
      "Which of the following is NOT a typical step in Exploratory Data Analysis?",
      ["Visualizing data relationships using histograms, scatter plots, and box plots.",
       "Training a machine learning model to make predictions.",
       "Summarizing numerical and categorical variables using descriptive statistics.",
       "Checking for missing values and handling them appropriately."],
      "Training a machine learning model to make predictions.",
      "Training models is the MODELING phase of CRISP-DM. EDA comes before that: stats, "
      "charts, and data-quality checks (missing values, duplicates, outliers).",
      source="Week 5 reading - EDA in the CRISP-DM Framework"),

    Q("PM3", "Practice Midterm", "W5",
      "Which of the following EDA techniques would be the best way to understand the "
      "distribution of song downloads?",
      ["Box Plot", "Histogram", "Line Chart", "Scatter Plot"],
      "Histogram",
      "Histograms show the DISTRIBUTION of one numeric variable (how values spread out, "
      "skew, peaks). A box plot summarizes spread but hides the shape; scatter plots need "
      "TWO variables; line charts are for trends over time.",
      context=SPOTIFOOL_CONTEXT, data="spotifool",
      src="""
        plt.hist(df['downloads'], bins=10)
        plt.title("Distribution of Song Downloads")
        plt.show()
      """, source="Week 5 reading - Univariate Visualizations"),

    Q("PM4", "Practice Midterm", "W2",
      "In the context of predictive modeling, what does the target variable represent?",
      ["The variable that is used to normalize other features in the dataset.",
       "The variable that contains missing values and needs imputation.",
       "The variable that the model is trying to predict or explain.",
       "The variable with the highest correlation in the dataset."],
      "The variable that the model is trying to predict or explain.",
      "Target = dependent variable = what you predict (here: downloads). The other "
      "columns are attributes/features/independent variables.",
      context=SPOTIFOOL_CONTEXT, data="spotifool",
      source="Week 2 reading - Supervised Modeling; Week 4 - terminology"),

    Q("PM5", "Practice Midterm", "W2",
      "Based on the given Spotify dataset, what is the main analytical problem we are trying to solve?",
      ["Finding the song with the highest tempo and loudness.",
       "Predicting the number of downloads a song will receive based on its features.",
       "Determining whether a song is instrumental or vocal-based.",
       "Identifying the most popular artist in the dataset."],
      "Predicting the number of downloads a song will receive based on its features.",
      "The dataset description literally says downloads is 'the target variable for "
      "prediction.' Downloads is numeric, so it's a supervised REGRESSION problem.",
      context=SPOTIFOOL_CONTEXT, data="spotifool", source="Practice Midterm dataset description"),

    Q("PM6", "Practice Midterm", "W2",
      "Given that the goal is to predict the number of downloads a song will receive based on "
      "its features, which of the following analytical methods is the most appropriate?",
      ["Association Rule Mining - To find relationships between different song features.",
       "K-Means Clustering - To group similar songs based on their characteristics.",
       "Principal Component Analysis (PCA) - To reduce the dimensionality of the dataset.",
       "Linear Regression - To model the relationship between numerical features and downloads."],
      "Linear Regression - To model the relationship between numerical features and downloads.",
      "Numeric target + known historical values = supervised regression. K-Means and PCA "
      "are unsupervised (no target). Association rules = market-basket analysis.",
      context=SPOTIFOOL_CONTEXT, source="Week 2 reading - Regression; Week 7 - PCA is unsupervised"),

    Q("PM7", "Practice Midterm", "PY",
      "If you wanted to check whether there are any missing values in the dataset, which "
      "Pandas function would you use?",
      ["df.groupby()", "df.corr()", "df.isnull().sum()", "df.describe()"],
      "df.isnull().sum()",
      ".isnull() marks every missing cell True; .sum() counts the Trues per column. "
      "This exact line is in Labs 4, 6 and the Week 5 reading.",
      data="megatelco", src="df.isnull().sum()", source="Lab 4 / Lab 6 / Week 5 reading"),

    Q("PM8", "Practice Midterm", "W5",
      "Which of the following visualizations is best for understanding the relationship "
      "between energy and danceability?",
      ["Bar Chart", "Histogram", "Pie Chart", "Scatter Plot"],
      "Scatter Plot",
      "Relationship between TWO numeric variables -> scatterplot (bivariate). Histograms "
      "are one variable; bar/pie charts are for categories.",
      context=SPOTIFOOL_CONTEXT, data="spotifool",
      src="""
        sns.scatterplot(x='energy', y='danceability', data=df)
        plt.title("Energy vs Danceability")
        plt.show()
      """, source="Week 5 reading - Bivariate Visualizations"),

    Q("PM9", "Practice Midterm", "W3",
      "SoundWave is introducing an AI playlist feature. Stakeholders: Premium Subscribers "
      "(loyal paying customers), Record Labels (supply the music), Government Regulators "
      "(oversee digital music licensing), Freemium Users (free version).\n\nAccording to "
      "Mendelow's Stakeholder Matrix, which group falls in the 'Keep Satisfied' quadrant "
      "(HIGH power, LOW interest)?",
      ["Premium Subscribers, because they demand better features.",
       "Record Labels, because they control the content but are not directly interested in feature updates.",
       "Government Regulators, because they create policies but are not concerned with product features.",
       "Freemium Users, because they use the service the most."],
      "Government Regulators, because they create policies but are not concerned with product features.",
      "Mendelow's matrix = Power x Interest:\n"
      "   High power + high interest = MANAGE CLOSELY (key players)\n"
      "   High power + low interest  = KEEP SATISFIED\n"
      "   Low power  + high interest = KEEP INFORMED\n"
      "   Low power  + low interest  = MONITOR\n"
      "Regulators can shut you down (huge power) but don't care about playlist features "
      "(low interest). Record labels are high power AND high interest (their music is the "
      "product) -> manage closely. NOTE: this matrix wasn't in the Week 1-7 handouts I "
      "could read, so it likely came from lecture.",
      source="Business Understanding - stakeholder analysis"),

    Q("PM10", "Practice Midterm", "W3",
      "A retail company sees declining online sales and drafts a business problem statement. "
      "Which should be included? (Select all that apply)",
      ["List of all variables, including target variable", "Detailed Python code for analysis",
       "Key Performance Indicators (KPIs)", "Project timeline and deliverables",
       "Description of the root problem"],
      ["Key Performance Indicators (KPIs)", "Project timeline and deliverables",
       "Description of the root problem"],
      "Week 3: the problem statement 'clearly and concisely articulates the core challenge' "
      "and avoids technical jargon. It leads to objectives, success criteria (KPIs) and a "
      "plan with timeline and deliverables (see the MegaTelCo sample charter in the slides). "
      "Python code obviously isn't part of it, and a full variable list is a "
      "data-understanding detail, not a business statement. (Canvas didn't show the "
      "official key, so this is my best reading of the material.)",
      kind="multi", source="Week 3 reading - Deliverables; Week 3 slides - sample charter"),

    Q("PM11", "Practice Midterm", "W2",
      "A financial institution wants (1) a Credit Approval System that decides Approved/Denied "
      "and (2) Customer Segmentation that groups customers by spending behavior. Which "
      "learning types/models apply? (Select all that apply)",
      ["Supervised Learning - Classification", "Supervised Learning - Regression",
       "All of the above", "Unsupervised Learning - Clustering",
       "Unsupervised Learning - Neural Networks"],
      ["Supervised Learning - Classification", "Unsupervised Learning - Clustering"],
      "Approved/Denied is a known CATEGORY label -> supervised classification. Grouping "
      "customers with no label -> unsupervised clustering. Nothing predicts a number, so "
      "regression doesn't apply.",
      kind="multi", source="Week 2 reading - Machine Learning Approaches"),

    Q("PM12", "Practice Midterm", "W1",
      "A hospital analyzes 5 years of admissions to identify seasonal trends (flu in winter, "
      "ER spikes on weekends). Which type of analytics is this?",
      ["None of the above", "Predictive Analytics", "Prescriptive Analytics", "Descriptive Analytics"],
      "Descriptive Analytics",
      "Understanding HISTORICAL patterns = descriptive ('What happened?'). Predictive would "
      "forecast next winter; prescriptive would recommend staffing levels.",
      source="Week 1 & 2 readings - Types of Analytics"),

    Q("PM13", "Practice Midterm", "W4",
      "A bank dataset has: Customer Age (years), Credit Score (300-850), Loan Approval Status "
      "(Approved/Denied), Customer ZIP Code (true/false, indicating if a code exists). Which "
      "correctly categorizes the data types?",
      ["Age - Numerical, Credit Score - Categorical, Approval - Categorical, ZIP - Numerical",
       "Age - Categorical, Credit Score - Categorical, Approval - Numerical, ZIP - Numerical",
       "Age - Numerical, Credit Score - Numerical, Approval - Categorical, ZIP - Categorical",
       "Age - Categorical, Credit Score - Numerical, Approval - Numerical, ZIP - Categorical"],
      "Age - Numerical, Credit Score - Numerical, Approval - Categorical, ZIP - Categorical",
      "Age and credit score are measured quantities (subtracting them is meaningful). "
      "Approved/Denied is a label (binary = a kind of nominal). Here the ZIP field is "
      "true/false, so it's binary/categorical. (Even a real ZIP code is categorical: "
      "84112 - 84101 means nothing.)",
      source="Week 4 reading & slides - Types of Variables"),

    Q("PM14", "Practice Midterm", "W2",
      "A car rental company predicts whether a customer will rent a car. Data: Customer Age, "
      "Income Level (Low/Medium/High), Previous Rentals (count), Rental Decision (Yes/No). "
      "Which is the target variable and its data type?",
      ["Rental Decision - Target Variable, Categorical", "Income Level - Target Variable, Categorical",
       "Previous Rentals - Target Variable, Numerical", "Customer Age - Target Variable, Numerical"],
      "Rental Decision - Target Variable, Categorical",
      "The question says 'predict WHETHER a customer will rent', which is the Yes/No Rental "
      "Decision. Yes/No is categorical (binary), so this is a classification problem.",
      source="Week 2 - target variable; Week 4 - binary data"),

    Q("PM15", "Practice Midterm", "W3",
      "A financial services company is in the Business Understanding phase of a fraud project. "
      "Challenges: limited fraud data (privacy rules), departments with differing goals, "
      "regulators requiring explainable models, fast-changing fraud patterns. What is the "
      "most appropriate FIRST step in the Business Understanding phase?",
      ["Determine analytical goals, such as reducing false positives in fraud detection models.",
       "Assess the situation, analyzing internal and external constraints, available data, and stakeholder concerns.",
       "Produce the project plan, ensuring timelines align with compliance and risk management expectations.",
       "Determine business objectives, focusing on reducing fraud loss while maintaining regulatory compliance."],
      "Determine business objectives, focusing on reducing fraud loss while maintaining regulatory compliance.",
      "The 4 steps go in order: (1) Determine business objectives, (2) Assess the situation, "
      "(3) Determine data mining goals, (4) Produce the project plan. The list of challenges "
      "is bait to make 'assess the situation' look right, but the question asks for the "
      "FIRST step. Notice the correct option already folds in the regulatory constraint. "
      "(Canvas didn't reveal the key. I'm basing this on the step order in the reading.)",
      source="Week 3 reading & slides - Business Understanding steps 1-4"),

    Q("PM16", "Practice Midterm", "W3",
      "A government agency wants a 'low-hanging fruit' project first.\n"
      "  Project A - Traffic Optimization: data readily available (sensors, GPS), structured "
      "solutions (signal timing, congestion pricing), measurable results in 6-12 months.\n"
      "  Project B - Climate Change Policy: many stakeholders, no single solution, unintended "
      "consequences, impact takes years.\nWhich should be prioritized first?",
      ["Project B - Climate Change Policy, because long-term sustainability is more important than short-term gains.",
       "Neither project is a low-hanging fruit, because all government initiatives require long-term investment.",
       "Both projects should be prioritized equally, to balance short-term and long-term goals.",
       "Project A - Traffic Optimization, because it is a Tame Problem with structured solutions and immediate impact."],
      "Project A - Traffic Optimization, because it is a Tame Problem with structured solutions and immediate impact.",
      "TAME problem = well-defined, data available, known solution methods, measurable "
      "result -> great quick win. WICKED problem = many stakeholders with conflicting goals, "
      "no single right answer, solutions create new problems (climate policy). Analytics "
      "projects should start with tame, high-value problems.",
      source="Business Understanding - problem framing (tame vs. wicked problems)"),

    Q("PM17", "Practice Midterm", "W3",
      "A telecom rolls out an AI support chatbot. Goal: reduce service costs while keeping "
      "customer satisfaction high. Which KPIs are relevant to measure success?",
      ["Chatbot Deflection Rate - inquiries resolved without a human.",
       "Average Handling Time (AHT) - average duration of interactions, aiming to reduce costs.",
       "All of the above",
       "Customer Satisfaction Score (CSAT) - satisfaction after chatbot interactions."],
      "All of the above",
      "The goal has two halves: cut COSTS (deflection rate, handling time) AND keep "
      "SATISFACTION (CSAT). Good success criteria cover every part of the business objective.",
      source="Week 3 reading - KPI Documentation / Success Criteria"),

    Q("PM18", "Practice Midterm", "W4",
      "During which phase would you explore summary statistics, visualizations, and "
      "relationships between variables?",
      ["Deployment", "Modeling", "Data Preparation", "Data Understanding"],
      "Data Understanding",
      "CRISP-DM phase 2, Data Understanding, is where you explore the data (EDA). Data "
      "Preparation is where you FIX what you found (clean, transform).",
      source="Week 4 & 5 readings"),

    Q("PM19", "Practice Midterm", "W2",
      "Which of the following is a key difference between regression and classification?",
      ["Regression predicts discrete labels, while classification predicts continuous values.",
       "Both regression and classification always produce numerical outputs.",
       "Regression predicts continuous values, while classification predicts discrete labels.",
       "Classification is only used for binary problems, while regression is used for multi-class problems."],
      "Regression predicts continuous values, while classification predicts discrete labels.",
      "'Classification is about predicting categories, while regression is about predicting "
      "numbers.' (Week 2 reading.) Classification can be multi-class too (Low/Med/High risk).",
      source="Week 2 reading - Supervised Modeling"),

    Q("PM20", "Practice Midterm", "W2",
      "Which of the following problems would best be solved using a classification model?",
      ["Predicting whether a customer will buy a product (Yes/No)", "Predicting the price of a house",
       "Estimating a person's weight based on their height", "Forecasting next month's sales revenue"],
      "Predicting whether a customer will buy a product (Yes/No)",
      "Yes/No is a category, so it's classification. Price, weight and revenue are numbers, "
      "so those are regression.",
      source="Week 2 reading & slides"),

    Q("PM22", "Practice Midterm", "PY",
      "What would be the expected output from the following Python code?",
      ['In a new dataframe called "df_new", include one column for product_price containing values less than 5000',
       "<None of the provided answers>",
       'In a new dataframe called "df_new" add rows with price less than or equal to 5000',
       'In the "df" dataframe, delete the price if less than 5000'],
      'In a new dataframe called "df_new" add rows with price less than or equal to 5000',
      "df['product_price'] <= 5000 makes a True/False value for every ROW. df[ ...that... ] "
      "keeps the rows that are True, with ALL their columns. The original df is untouched. "
      "Watch for <= vs < in the choices!",
      data="rent",
      setup="df = df.rename(columns={'price': 'product_price'})",
      src="""
        df_new = df[df['product_price'] <= 5000]
        print(len(df), "rows in df   ", len(df_new), "rows in df_new")
      """, source="Week 4 slides - Modifying Dataframes"),
]

# ---------------------------------------------------------------------------
# REVIEW PAGE sample questions (Megatelco)
# ---------------------------------------------------------------------------
BANK += [
    Q("RP1", "Review Page", "W4",
      "(Megatelco) Which of the following variables would NOT be expected to be a good "
      "predictor of LEAVE?",
      ["reported usage level", "operating_system", "handset_price", "customer_id", "data_overage_mb"],
      "customer_id",
      "Instructor's hint: customer_id is a randomly assigned identifier. It describes "
      "nothing about the customer, so it can't explain churn. (Week 7: 'Don't waste time on "
      "irrelevant variables' like IDs.)",
      context=MEGATELCO_CONTEXT, source="Review page sample Q1"),

    Q("RP2", "Review Page", "W4",
      "Which of the following variables would be a good fit for a CATEGORY data type?",
      ["house (home price)", "operating_system", "handset_price", "customer_id", "data_overage_mb"],
      "operating_system",
      "Category dtype is for values that are LIMITED in number and FIXED over time (Week 4 "
      "slides). operating_system is Android/IOS. Prices and MB are measurements; the ID is "
      "unique per customer.",
      data="megatelco", src="df['operating_system'].value_counts()",
      context=MEGATELCO_CONTEXT, source="Review page sample Q2; Week 4 slides"),

    Q("RP3", "Review Page", "W1",
      "Which of the following steps is NOT part of the CRISP-DM lifecycle?",
      ["Deployment", "Modeling", "Data Collection", "Business Understanding", "Data Understanding"],
      "Data Collection",
      "The 6 phases: Business Understanding -> Data Understanding -> Data Preparation -> "
      "Modeling -> Evaluation -> Deployment. Collecting data happens INSIDE Data "
      "Understanding; it isn't its own phase.",
      source="Review page sample Q3; Week 1 reading"),

    Q("RP4", "Review Page", "PY",
      "Which Python snippet correctly converts a variable to a string?",
      ["df['product'] = df['product'].astype('str')", "df['product'] == str(df['product'])",
       "df['product'] = to_str(df['product'])", "df['product'] == str(df.product)",
       "df['product'] = df['product'].string_convert"],
      "df['product'] = df['product'].astype('str')",
      ".astype(type) converts a column, and you must ASSIGN it back with = (single). The == "
      "options only compare and change nothing. to_str and .string_convert don't exist. The "
      "labs use the same pattern: df['college'] = df['college'].astype('category').",
      data="megatelco",
      src="""
        print(df['id'].dtype)
        df['id'] = df['id'].astype('str')
        print(df['id'].dtype)
      """, source="Review page sample Q4; Lab 6"),

    Q("RP5", "Review Page", "PY",
      "What is the purpose of this code?",
      ["Identify the data type of product", "Determine if there is data in the product variable",
       "Convert the product variable to a string datatype", "Convert the product variable to a category datatype",
       "Determine if all the data are of the same datatype"],
      "Convert the product variable to a string datatype",
      "astype('str') = convert to string (text). astype('category') would be the category one.",
      data="megatelco", setup="df = df.rename(columns={'operating_system': 'product'})",
      src="df['product'] = df['product'].astype('str')", source="Review page sample Q5"),
]

# ---------------------------------------------------------------------------
# CONCEPT DRILLS - straight from the Week 1-7 readings & slides
# ---------------------------------------------------------------------------
C = "Concepts"
BANK += [
    # ----- Week 1 -----
    Q("W1-1", C, "W1", "Business Intelligence (BI) mainly answers 'What happened?'. What does "
      "Business Analytics ADD on top of that?",
      ["More detailed dashboards and reports of historical KPIs",
       "Predictive and prescriptive analysis of what may happen and what to do",
       "Larger storage of historical data in relational databases and warehouses",
       "Cleaning and preparing the data so it can be reported accurately"],
      "Predictive and prescriptive analysis of what may happen and what to do",
      "Week 1 reading: BI focuses on historical data and reporting; BA extends this with predictive "
      "and prescriptive techniques.", source="Week 1 reading - What is Business Analytics?"),
    Q("W1-2", C, "W1", "What does CRISP-DM stand for?",
      ["Critical Review of Information Systems - Data Management", "Cross-Industry Standard Process for Data Mining",
       "Customer Relationship and Information Strategy - Data Modeling", "Cross-Institutional Statistical Process for Decision Making"],
      "Cross-Industry Standard Process for Data Mining",
      "Developed in 1996 as an EU-funded project with Daimler, SPSS and NCR. It's industry-neutral and non-proprietary.",
      source="Week 1 reading & slides"),
    Q("W1-3", C, "W1", "Put the six CRISP-DM phases in order:",
      ["Data Understanding, Business Understanding, Modeling, Data Preparation, Deployment, Evaluation",
       "Business Understanding, Data Understanding, Data Preparation, Modeling, Evaluation, Deployment",
       "Business Understanding, Data Preparation, Data Understanding, Modeling, Deployment, Evaluation",
       "Business Understanding, Data Understanding, Modeling, Data Preparation, Evaluation, Deployment"],
      "Business Understanding, Data Understanding, Data Preparation, Modeling, Evaluation, Deployment",
      "Memory trick: 'Big Dogs Don't Make Easy Decisions': Business understanding, Data understanding, Data preparation, Modeling, Evaluation, Deployment.",
      source="Week 1 reading - The Business Analytics Process"),
    Q("W1-4", C, "W1", "CRISP-DM is a strictly linear process: once a phase is finished you never go back to it.",
      None, "False",
      "'CRISP-DM emphasizes that this is not a linear process. Analysts often revisit earlier stages "
      "as new insights emerge.' (Week 1.) Example: FreshGro went back to Business Understanding after "
      "process mapping showed the delays were in the warehouse.", kind="tf", source="Week 1 & Week 3 readings"),
    Q("W1-5", C, "W1", "In the Evaluation phase, models are checked mainly to see whether they...",
      ["reach the highest accuracy score, whether or not it helps the business",
       "meet the business goals and give insights that can be acted on",
       "use the newest and most advanced algorithm available to the team",
       "run fast enough to be refreshed automatically every day"],
      "meet the business goals and give insights that can be acted on",
      "Week 1: 'the Evaluation phase ensures they meet business goals, not just statistical performance.'",
      source="Week 1 reading - CRISP-DM"),
    Q("W1-6", C, "W1", "Before Hurricane Frances, Walmart reviewed past hurricane sales and found that "
      "strawberry Pop-Tarts sold about 7x normal. Reviewing that past sales data is which type of analytics?",
      ["Descriptive", "Predictive", "Prescriptive", "Unsupervised clustering"],
      "Descriptive",
      "Summarizing what happened in the past is descriptive. Walmart THEN used predictive analytics "
      "(weather + buying patterns) to forecast demand and pre-position the trucks.",
      source="Week 1 reading - Introductory Case"),
    Q("W1-7", C, "W1", "An airline adjusts ticket prices automatically based on forecast demand and seat "
      "availability. Which type of analytics is this?",
      ["Descriptive", "Diagnostic", "Predictive", "Prescriptive"],
      "Prescriptive",
      "Prescriptive answers 'What should we do?' by combining predictions with optimization. Dynamic "
      "pricing is the textbook example.", source="Week 1 & 2 readings"),
    Q("W1-8", C, "W1", "The Week 1 slides add a fourth type of analytics between descriptive and predictive. "
      "What question does DIAGNOSTIC analytics answer?",
      ["What happened?", "Why did it happen?", "What will happen?", "What should we do?"],
      "Why did it happen?",
      "Descriptive = what happened, Diagnostic = why (root causes), Predictive = what will happen, "
      "Prescriptive = what should we do.", source="Week 1 slides - Types of Analytics"),
    Q("W1-9", C, "W1", "Match the library to its job: which Python library is mainly used for building "
      "machine learning models?",
      ["pandas", "NumPy", "Matplotlib", "Scikit-learn"],
      "Scikit-learn",
      "pandas = data manipulation/prep (DataFrames), NumPy = fast numeric computing, Matplotlib & "
      "Seaborn = charts, Scikit-learn = machine learning.", source="Week 1 reading - Common Tools"),
    Q("W1-10", C, "W1", "A lending model trained on historical decisions approves fewer applicants from "
      "certain neighborhoods. This is MOST directly an example of which ethical concern?",
      ["Bias in data and algorithms", "Problems with data velocity", "Lack of a project charter",
       "Too many input features"],
      "Bias in data and algorithms",
      "Historical data can reflect systemic inequality, and models can 'perpetuate or even amplify' it. "
      "(Week 1; the Week 5 reading also warns about ZIP codes acting as a proxy.)",
      source="Week 1 reading - Ethical Considerations"),

    # ----- Week 2 -----
    Q("W2-1", C, "W2", "What is the key difference between supervised and unsupervised learning?",
      ["Supervised models need much more data and more computing power than unsupervised ones",
       "Supervised uses a labeled target; unsupervised looks for patterns with none",
       "Unsupervised models are usually more accurate than supervised ones",
       "Supervised is for images and unsupervised is for numeric tables"],
      "Supervised uses a labeled target; unsupervised looks for patterns with none",
      "Supervised = inputs + correct output (label/target). Unsupervised = all variables, no target. "
      "It discovers groupings or structure.", source="Week 2 reading - Machine Learning Approaches"),
    Q("W2-2", C, "W2", "Marketing wants to discover natural groups of customers based on behavior, with no "
      "predefined labels. Which method fits?",
      ["Linear regression", "Classification tree", "Clustering", "Logistic regression"],
      "Clustering", "No target + 'find groups' = unsupervised clustering.",
      source="Week 2 reading & slides"),
    Q("W2-3", C, "W2", "Which metrics are used to evaluate a REGRESSION model?",
      ["Accuracy, precision, recall, F1", "MSE, RMSE, MAE, R-squared", "Support and confidence", "Number of clusters"],
      "MSE, RMSE, MAE, R-squared",
      "Regression error is about how far the predicted numbers are from the real ones. "
      "Accuracy/precision/recall/F1 are for classification.", source="Week 2 reading - Supervised Modeling"),
    Q("W2-4", C, "W2", "According to the Week 2 slides, a classification model gives TWO kinds of "
      "predictions. What are they?",
      ["A numeric value and its error term", "A category and a probability for it",
       "A cluster and the center of that cluster", "A mean and a median for each group"],
      "A category and a probability for it",
      "Example from the slides: a fraud model predicts 'fraud' AND how likely it is. The bank "
      "locks the card only if that probability is high enough.",
      source="Week 2 slides - Types of Classification Output"),
    Q("W2-5", C, "W2", "'What items are commonly purchased together?' is which analytical method?",
      ["Similarity matching (find look-alikes)", "Affinity grouping (market basket)", "Profiling (typical behavior)",
       "Regression (predict a number)"],
      "Affinity grouping (market basket)",
      "Slides list: affinity grouping, similarity matching ('which companies are like our best "
      "customers?'), profiling ('typical usage of this segment?'), clustering, predictive modeling.",
      source="Week 2 slides - Analytical Methods"),
    Q("W2-6", C, "W2", "Which of these is UNSTRUCTURED data?",
      ["A table of product sales by day and region", "Customer account balances in a SQL database",
       "Customer reviews posted on Amazon", "A spreadsheet of order dates and IDs"],
      "Customer reviews posted on Amazon",
      "Free-form text, audio, images and video are unstructured, and need NLP or computer vision to analyze.",
      source="Week 2 reading - Structured vs. Unstructured"),
    Q("W2-7", C, "W2", "Generalization means...",
      ["the model performs well on new data it has never seen",
       "the model uses every available feature to make predictions",
       "the model is simple enough to explain to stakeholders",
       "the sample covers the entire population of customers"],
      "the model performs well on new data it has never seen",
      "That's why we hold out TEST data that the model never learned from.",
      source="Week 2 reading - Key Terms"),
    Q("W2-8", C, "W2", "LinkedIn wants to predict how many followers a member will have next year. "
      "Which kind of model is this?",
      ["Classification", "Regression", "Clustering", "Affinity grouping"],
      "Regression", "Number of followers is numeric, so regression. (From the LinkedIn case in the Week 2 slides.)",
      source="Week 2 slides - LinkedIn case"),
    Q("W2-9", C, "W2", "A data-driven model can be used to PREDICT or to ____.",
      ["STORE (keep large amounts of data)", "EXPLAIN (see which variables matter)",
       "REPLACE (take over what stakeholders do)", "COLLECT (gather new data from users)"],
      "EXPLAIN (see which variables matter)",
      "Slides: 'Predict: who will buy life insurance?' vs 'Explain: which variables are most strongly related to buying?'",
      source="Week 2 slides - Supervised Modeling"),

    # ----- Week 3 -----
    Q("W3-1", C, "W3", "Which is a DATA MINING GOAL (as opposed to a business objective)?",
      ["Reduce customer churn by 10% within the next six months",
       "Increase on-time deliveries from 82% to 95% by June",
       "Build a model that predicts which customers will churn",
       "Preserve $1M in annual revenue by the end of the year"],
      "Build a model that predicts which customers will churn",
      "Business objective = the business outcome (reduce churn 10%). Data mining goal = the technical task "
      "that supports it (predict churn probability).", source="Week 3 reading & slides - Step 3"),
    Q("W3-2", C, "W3", "What is the correct order of the 4 Business Understanding steps?",
      ["Assess the situation -> Determine business objectives -> Produce project plan -> Determine data mining goals",
       "Determine business objectives -> Assess the situation -> Determine data mining goals -> Produce project plan",
       "Determine data mining goals -> Determine business objectives -> Assess the situation -> Produce project plan",
       "Produce project plan -> Determine business objectives -> Determine data mining goals -> Assess the situation"],
      "Determine business objectives -> Assess the situation -> Determine data mining goals -> Produce project plan",
      "This is the order in the Week 3 slides (Steps 1-4).", source="Week 3 slides"),
    Q("W3-3", C, "W3", "In a RACI matrix, who is 'A'?",
      ["The person who does the work", "The person who owns the outcome", "The person who gives input",
       "The person who is kept updated"],
      "The person who owns the outcome",
      "R = Responsible (does the work), A = Accountable (owns the outcome), C = Consulted (gives input), "
      "I = Informed (kept updated). Churn example: data scientist R, product manager A, customer "
      "service leaders C, executives I.", source="Week 3 reading - RACI"),
    Q("W3-4", C, "W3", "'Reduce customer support resolution time by 15% in the next quarter' is a good goal "
      "because it follows which framework?",
      ["SWOT", "RACI", "SMART", "CRISP-DM"],
      "SMART",
      "Specific, Measurable, Achievable, Relevant, Time-bound. Using SMART goals is how you avoid "
      "Pitfall 1: vague goals.", source="Week 3 reading - Common Pitfalls"),
    Q("W3-5", C, "W3", "An eager analyst opens the dataset and starts modeling before talking to stakeholders. "
      "Which pitfall is this?",
      ["Vague goals for the project", "Misaligned stakeholders", "Skipping to the data too fast",
       "Ignoring project constraints"],
      "Skipping to the data too fast",
      "The 4 pitfalls: vague goals, misaligned stakeholders, skipping to the data too fast, ignoring "
      "constraints. The slides add: 'The common factor is communication.'", source="Week 3 reading & slides"),
    Q("W3-6", C, "W3", "In the FreshGro Logistics case, what did BUSINESS PROCESS MAPPING reveal?",
      ["Traffic on the delivery routes was the largest single cause of delays",
       "Many delays began at the warehouse loading dock, before the trucks left",
       "Drivers were taking inefficient routes between delivery stops",
       "The GPS data was too incomplete to track delivery times"],
      "Many delays began at the warehouse loading dock, before the trucks left",
      "This shifted the focus from route optimization to warehouse workflow. That's iteration in "
      "action, and the dashboard pilot cut delays by 18%.", source="Week 3 reading - Case Study"),
    Q("W3-7", C, "W3", "Why is the project charter described as a 'living document'?",
      ["It is rewritten from scratch for every new project",
       "It is updated as the project evolves and new insights appear",
       "It must be re-approved by every employee each quarter", "It replaces all of the other project documentation"],
      "It is updated as the project evolves and new insights appear",
      "Business Understanding deliverables (charter, goals, assumptions, stakeholder plan) are revisited "
      "and revised after milestones.", source="Week 3 reading - Emphasizing Iteration"),
    Q("W3-8", C, "W3", "Success criteria for an analytics project should include...",
      ["Only technical metrics, such as accuracy or precision", "Only business metrics, such as revenue or retention",
       "Both business metrics (retention) and technical metrics (recall)",
       "Neither, since success is judged subjectively by the sponsor"],
      "Both business metrics (retention) and technical metrics (recall)",
      "FreshGro example: business KPIs (on-time rate, SLA violations) + technical KPIs (model "
      "precision/recall, dashboard adoption).", source="Week 3 reading - Deliverables"),
    Q("W3-9", C, "W3", "'Our data might be outdated' and 'the team may lack the skills' belong in which deliverable?",
      ["RACI matrix", "Risk & Assumption Log", "Business problem statement", "SWOT strengths list"],
      "Risk & Assumption Log",
      "The log tracks uncertainties, limitations and assumptions so they're managed early. The slides "
      "list risks like outdated/bad data, data access issues, privacy, skills gaps.", source="Week 3 slides"),
    Q("W3-10", C, "W3", "SWOT stands for...",
      ["Strategy, Weaknesses, Objectives, Targets", "Strengths, Weaknesses, Opportunities, Threats",
       "Stakeholders, Workflow, Outcomes, Targets", "Strengths, Weaknesses, Objectives, Threats"],
      "Strengths, Weaknesses, Opportunities, Threats",
      "Example: strength = rich historical data. Threat = upcoming regulation that limits data use.",
      source="Week 3 reading - Tools & Techniques"),

    # ----- Week 4 -----
    Q("W4-1", C, "W4", "'52, Juan, San Diego' is DATA. Which of these is KNOWLEDGE?",
      ["Juan is a 52-year-old customer from San Diego who bought a membership",
       "A spreadsheet listing the ages and cities of all customers",
       "Customers over 50 buy more memberships in January, so target them",
       "The number 52 stored in the age column of the table"],
      "Customers over 50 buy more memberships in January, so target them",
      "Data = raw facts. Information = data with context (Juan is a 52-yr-old customer...). Knowledge = "
      "insight plus experience that leads to ACTION.", source="Week 4 slides - From Data to Knowledge"),
    Q("W4-2", C, "W4", "Hotel star ratings (1-star to 5-star) are which type of variable?",
      ["Nominal", "Ordinal", "Discrete numeric", "Continuous numeric"],
      "Ordinal",
      "There's a meaningful ORDER, but the gaps between levels aren't uniform or measurable. Other ordinal "
      "examples: education level, satisfaction (low/avg/high).", source="Week 4 reading - Ordinal Variables"),
    Q("W4-3", C, "W4", "'Number of website visitors per day' is...",
      ["Nominal", "Ordinal", "Discrete", "Continuous"],
      "Discrete", "Countable whole numbers make it discrete. Measurements that can have decimals (revenue, weight, temperature) are continuous.",
      source="Week 4 reading - Numerical Variables"),
    Q("W4-4", C, "W4", "Binary data (Yes/No, 0/1) is usually considered a subset of which type?",
      ["Nominal (categorical)", "Continuous (numeric)", "Time series (temporal)", "Spatial (geographic)"],
      "Nominal (categorical)",
      "Two unordered categories make it nominal. In some contexts it's ordinal (Pass > Fail), and models "
      "often treat 0/1 as numeric.", source="Week 4 reading - Binary data"),
    Q("W4-5", C, "W4", "Annual GDP for several European countries over ten years is which kind of data?",
      ["Cross-sectional data", "Time-series data", "Panel data", "Unstructured data"],
      "Panel data",
      "Multiple subjects (countries) x multiple time periods = panel data. One snapshot in time = "
      "cross-sectional. One thing tracked over time = time series.", source="Week 4 reading"),
    Q("W4-6", C, "W4", "Which 'V' of Big Data is about the SPEED at which data is created and must be processed "
      "(stock trades, fraud detection)?",
      ["Volume", "Velocity", "Variety", "Validity"],
      "Velocity", "Volume = how much. Velocity = how fast. Variety = how many formats (structured, semi-structured like JSON/XML, unstructured).",
      source="Week 4 reading - Big Data"),
    Q("W4-7", C, "W4", "You split customers into new vs returning, then randomly sample from each group. "
      "Which sampling method is this?",
      ["Random", "Stratified", "Systematic", "Convenience"],
      "Stratified",
      "Stratified = divide into subgroups, then sample from each. Convenience sampling (only one store) "
      "is the least reliable and can introduce bias.", source="Week 4 reading & slides - Sampling"),
    Q("W4-8", C, "W4", "In data-science terminology, the 'target' is equivalent to which statistics term?",
      ["Independent variable", "Dependent variable", "Sample population", "Single record"],
      "Dependent variable",
      "Attributes/features/predictors = independent variables (columns). Target = dependent variable. "
      "Row = record = example = observation. Table = relation = dataset.",
      source="Week 4 reading - Equivalent Terminologies"),
    Q("W4-9", C, "W4", "According to the slides, when should a column use the pandas CATEGORY data type "
      "instead of string?",
      ["When the text is long, open-ended and different in every row",
       "When there is a small, fixed set of values (e.g., blood type)",
       "When the column contains decimals instead of whole numbers",
       "Only when the column will be used as the model target"],
      "When there is a small, fixed set of values (e.g., blood type)",
      "String = free text like an Airbnb review. Category = a fixed, limited set of values: "
      "df['leave'] = df['leave'].astype('category').", source="Week 4 slides - What is a Category data type?"),
    Q("W4-10", C, "W4", "Rule of thumb from the slides for deciding numeric vs category:",
      ["If the column contains numbers, treat it as numeric",
       "If the difference between levels is meaningful, numeric may fit",
       "If it has fewer than 100 unique values, make it a category",
       "Use whichever type the data source assigned, without checking it"],
      "If the difference between levels is meaningful, numeric may fit",
      "Example: 'years of education' or a 1-10 quality scale. It depends on context.",
      source="Week 4 slides - Numeric or Category?"),
    Q("W4-11", C, "W4", "A sample is...",
      ["the complete group of all customers being studied", "a subset of the population selected for analysis",
       "a single row of data taken from the dataset", "a single column of data taken from the dataset"],
      "a subset of the population selected for analysis",
      "Population = all 10,000 customers. Sample = 1,000 randomly surveyed customers. We sample because "
      "studying everyone is too expensive and slow.", source="Week 4 reading"),
]


BANK += [
    # ----- Week 5 -----
    Q("W5-1", C, "W5", "Who popularized Exploratory Data Analysis in the 1970s?",
      ["John Tukey", "Wes McKinney", "Cathy O'Neil", "Stephen Few"],
      "John Tukey",
      "Tukey (1977). Wes McKinney created pandas, Cathy O'Neil wrote Weapons of Math Destruction, and "
      "Stephen Few writes about visualization.", source="Week 5 reading"),
    Q("W5-2", C, "W5", "Income data has a few billionaires. Which measure of central tendency is MOST "
      "robust (least affected)?",
      ["Mean", "Median", "Standard deviation", "Range"],
      "Median", "The mean gets dragged toward extreme values; the median (the middle value) barely moves.",
      source="Week 5 reading - Descriptive Statistics"),
    Q("W5-3", C, "W5", "Q1 = 20 and Q3 = 40. Using the IQR method, values above what number are outliers?",
      ["40", "50", "60", "70"],
      "70",
      "IQR = Q3 - Q1 = 20. Upper fence = Q3 + 1.5 x IQR = 40 + 30 = 70. Lower fence = Q1 - 1.5 x IQR = 20 - 30 = -10.",
      source="Week 5 reading - IQR method"),
    Q("W5-4", C, "W5", "A distribution with a long tail to the RIGHT (a few very high values, like income) is...",
      ["negatively skewed", "positively skewed", "normally distributed", "zero-variance"],
      "positively skewed", "Positive (right) skew = long right tail. Log transforms (Week 7) help fix it.",
      source="Week 5 reading - Shape"),
    Q("W5-5", C, "W5", "Which chart shows a numeric variable's median, IQR, and outliers as individual points?",
      ["Pie chart", "Boxplot", "Line chart", "Heatmap"],
      "Boxplot", "Points beyond the whiskers are the outliers.", source="Week 5 reading - Univariate Visualizations"),
    Q("W5-6", C, "W5", "You want to see correlations among MANY numeric variables at once (and spot "
      "multicollinearity). Best chart?",
      ["Histogram of every numeric variable", "Heatmap of the correlation matrix", "Bar chart of the column means",
       "Pie chart of the column totals"],
      "Heatmap of the correlation matrix",
      "Lab 5 code: sns.heatmap(df[[...]].corr(), annot=True, cmap='coolwarm'). A pairplot is the "
      "scatterplot-matrix alternative.", source="Week 5 reading; Lab 5"),
    Q("W5-7", C, "W5", "An analyst who believes young customers are more loyal only highlights the charts that "
      "support it. This is...",
      ["Data leakage", "Confirmation bias", "Overfitting", "Referential integrity"],
      "Confirmation bias", "Fix it by actively seeking disconfirming evidence and testing multiple hypotheses.",
      source="Week 5 reading - Ethical Perspective on EDA"),
    Q("W5-8", C, "W5", "Which U.S. law protects MEDICAL information?",
      ["GDPR", "HIPAA", "FERPA", "CCPA"],
      "HIPAA", "GDPR = EU personal data. HIPAA = health. FERPA = student education records.",
      source="Week 5 reading - Legal Compliance"),
    Q("W5-9", C, "W5", "A column has the SAME value in every row (zero variance). What should you usually do?",
      ["Use it as the target variable for the model", "Remove it, since it contributes nothing to predictions",
       "Log-transform it so the values become more spread out",
       "Keep it, because constant columns help models find patterns"],
      "Remove it, since it contributes nothing to predictions",
      "Week 5: 'a column with zero variance contributes nothing to predictive modeling.' (In the SF rent "
      "sample, room_in_apt is all 0!)", source="Week 5 reading"),
    Q("W5-10", C, "W5", "Some duplicate rows should NOT be deleted. Which is a legitimate repeat?",
      ["The same transaction imported twice during a merge", "A customer making multiple separate purchases",
       "A scraping error that copied a row", "A row entered twice by mistake"],
      "A customer making multiple separate purchases",
      "Use domain knowledge: repeated customer IDs in a transactions table are expected.",
      source="Week 5 reading - Removing Duplicate Records"),

    # ----- Week 6 -----
    Q("W6-1", C, "W6", "The Data Preparation phase has three interdependent tasks. Which are they?",
      ["Data collection, data storage, data reporting", "Data cleaning, data validation, feature engineering",
       "Model building, model evaluation, model deployment", "Stakeholder interviews, SWOT analysis, RACI mapping"],
      "Data cleaning, data validation, feature engineering",
      "Cleaning fixes errors and missing data, validation confirms rules/formats/logic, and feature engineering "
      "creates new variables.", source="Week 6 reading - Introduction"),
    Q("W6-2", C, "W6", "About how much of a data analyst's time is typically spent preparing data?",
      ["5-10%", "20-30%", "60-80%", "100%"],
      "60-80%", "That's more than modeling and reporting combined.", source="Week 6 reading"),
    Q("W6-3", C, "W6", "Lab 6 guidelines: a numeric column with OUTLIERS has some missing values. Best fill value?",
      ["The mean", "The median", "The maximum", "Always drop the column"],
      "The median",
      "Lab 6: 'Use median to replace missing values in numeric columns with outliers. Use 0 if missing "
      "means none. Use mode for categorical. Drop rows if only a few are missing and the column is essential.'",
      source="Lab 6 - Handle Missing Values guidelines"),
    Q("W6-4", C, "W6", "In Megatelco, a blank data_leftover_mb most likely means the customer had no leftover data. "
      "Lab 6 fills it with...",
      ["the median of the column", "the mean of the column", "0 (meaning none left over)",
       "the string 'unknown' as a label"],
      "0 (meaning none left over)", "Lab 6 code: df.loc[:, 'data_leftover_mb'] = df['data_leftover_mb'].fillna(0). Missing means 'none'.",
      source="Lab 6"),
    Q("W6-5", C, "W6", "Listwise deletion (complete-case analysis) means...",
      ["removing every ROW that has at least one missing value", "filling every missing value with the column mean",
       "using all available pairs when computing correlations",
       "creating a flag column that marks which values are missing"],
      "removing every ROW that has at least one missing value",
      "Simple, but can throw away lots of data and bias results if the data isn't missing completely at random (MCAR).",
      source="Week 6 reading - Deletion-Based Methods"),
    Q("W6-6", C, "W6", "For time-series sensor data with gaps, which imputation fits best?",
      ["Mode imputation (most frequent)", "Forward fill / interpolation", "Mean imputation across the whole series",
       "Listwise deletion of every gap"],
      "Forward fill / interpolation",
      "These assume continuity over time. The StreamFlow demo uses df['signup_date'].interpolate(method='linear').",
      source="Week 6 reading; Demo 6"),
    Q("W6-7", C, "W6", "'signup_date must not be after last_login_date' is an example of a...",
      ["range check", "logic check", "uniqueness constraint", "referential integrity check"],
      "logic check",
      "Range check = value within bounds (age 0-120). Logic check = consistency BETWEEN fields. "
      "Uniqueness = no duplicate IDs. Referential integrity = foreign keys match primary keys.",
      source="Week 6 reading - Data Validation"),
    Q("W6-8", C, "W6", "A sales table contains customer_id values that don't exist in the customer table. "
      "Which validation rule is broken?",
      ["Range check validation", "Referential integrity", "Data type enforcement", "Winsorizing outliers"],
      "Referential integrity", "Foreign keys in one table must match primary keys in the other.",
      source="Week 6 reading - 2.4"),
    Q("W6-9", C, "W6", "You're predicting churn in JANUARY and add a feature built from customers' FEBRUARY "
      "activity. What's the problem?",
      ["Curse of dimensionality", "Data leakage", "Multicollinearity", "Underfitting"],
      "Data leakage",
      "Leakage = using information that wouldn't be available at prediction time. It makes the model look "
      "unrealistically good.", source="Week 6 reading - Avoiding Data Leakage"),
    Q("W6-10", C, "W6", "Capping extreme values at the 1st and 99th percentiles (instead of deleting them) is called...",
      ["Normalization", "Winsorizing", "One-hot encoding", "Interpolation"],
      "Winsorizing", "Lab 6 Part 6: df['income'].quantile([0.01, 0.99]) then .clip(lower=..., upper=...).",
      source="Lab 6 - Part 6"),
    Q("W6-11", C, "W6", "Instead of silently deleting rows that fail validation, best practice is to...",
      ["ignore them and continue with the cleaned data", "log them for review and to track data-quality problems",
       "replace them with zeros so the rows are kept", "send the whole dataset to IT for a manual review"],
      "log them for review and to track data-quality problems",
      "Logging keeps the process transparent and lets you escalate systemic issues upstream.",
      source="Week 6 reading - 2.6 Logging Validation Errors"),

    # ----- Week 7 -----
    Q("W7-1", C, "W7", "DataFrame A has keys {SP01, SP02, SP03, SP04}, B has {SP02, SP03, SP04, SP05}. "
      "Which keys survive an INNER join?",
      ["SP01, SP02, SP03, SP04, SP05", "SP02, SP03, SP04", "SP01, SP02, SP03, SP04", "SP02, SP03, SP04, SP05"],
      "SP02, SP03, SP04",
      "Inner = only keys in BOTH. Left = all of A (SP01-04). Right = all of B (SP02-05). Outer = everything "
      "(SP01-05), with NaN where there's no match.", source="Week 7 reading - Merging"),
    Q("W7-2", C, "W7", "When is a LOG transformation appropriate?",
      ["For right-skewed data where all values are positive", "For categorical data that has many levels",
       "For left-skewed data with many negative values", "To combine columns from two different datasets"],
      "For right-skewed data where all values are positive",
      "log(0) is undefined, so add a small number (<=1) first when there are zeros.",
      source="Week 7 reading - Log Scaling"),
    Q("W7-3", C, "W7", "Min-Max normalization rescales values to 0-1. What is its main weakness?",
      ["It can only be used on text columns", "It is very sensitive to outliers",
       "It changes the order of the values", "It creates many extra columns"],
      "It is very sensitive to outliers",
      "One huge value (handset_price = 125,000!) squashes everyone else near 0. Z-score standardization "
      "is less affected. Formula: (x - min) / (max - min).", source="Week 7 reading - Min-Max"),
    Q("W7-4", C, "W7", "A value is 130, the mean is 100, the standard deviation is 20. What is its z-score?",
      ["0.15", "1.5", "1.57", "30"],
      "1.5",
      "(130 - 100) / 20 = 1.5, so it's 1.5 standard deviations above the mean. HEADS UP: the Week 7 reading "
      "prints 1.57, but that's a typo. The math gives 1.5.", source="Week 7 reading - Z-score"),
    Q("W7-5", C, "W7", "pd.cut() vs pd.qcut():",
      ["cut makes equal-width bins; qcut makes equal-frequency bins",
       "cut makes equal-frequency bins; qcut makes equal-width bins",
       "they make identical bins; only the function names differ",
       "cut works on numbers; qcut works only on text columns"],
      "cut makes equal-width bins; qcut makes equal-frequency bins",
      "Lab 7: pd.qcut(df['income'], q=3, labels=['Low','Medium','High']) puts roughly the same number of "
      "customers in each group.", source="Week 7 reading - Binning; Lab 7"),
    Q("W7-6", C, "W7", "operating_system (Android/IOS) is NOMINAL. Which encoding should you use?",
      ["Ordinal encoding (Android=1, IOS=2)", "One-hot encoding (one column per OS)",
       "Log transform (to reduce the skew)", "Min-Max scaling (rescale to 0-1)"],
      "One-hot encoding (one column per OS)",
      "One-hot for nominal (no order), so the model doesn't assume IOS > Android. Ordinal encoding is "
      "only for ordered categories like satisfaction low < avg < high.", source="Week 7 reading; Lab 7 Part 5"),
    Q("W7-7", C, "W7", "What is a downside of one-hot encoding a column with hundreds of categories?",
      ["It loses the order of the categories", "It adds a very large number of new columns",
       "It only works if the column contains numbers", "It leaks information from the test data"],
      "It adds a very large number of new columns",
      "That feeds the curse of dimensionality. Binary encoding is one alternative for high-cardinality columns.",
      source="Week 7 reading - Variable Encoding"),
    Q("W7-8", C, "W7", "Target encoding (replacing a category with the average target value) must be done "
      "carefully because...",
      ["it can only be applied to numeric columns with no outliers",
       "it can cause data leakage unless cross-validation is used", "it always creates one new column per category",
       "it requires the data to be reduced with PCA first"],
      "it can cause data leakage unless cross-validation is used",
      "It uses the target itself to build a feature.", source="Week 7 reading"),
    Q("W7-9", C, "W7", "Which is NOT a symptom of the curse of dimensionality?",
      ["Data points become very sparse", "Distance metrics lose their meaning", "Overfitting risk increases",
       "Models become easier to interpret"],
      "Models become easier to interpret",
      "The opposite is true: more dimensions are harder to visualize and interpret, and cost more to compute.",
      source="Week 7 reading - Curse of dimensionality"),
    Q("W7-10", C, "W7", "Which statement about PCA is TRUE?",
      ["It is supervised and uses the target variable to choose components",
       "It makes uncorrelated components; the first explains the most variance",
       "It makes the original features easier to interpret for stakeholders",
       "It works equally well on unscaled data with different units"],
      "It makes uncorrelated components; the first explains the most variance",
      "PCA is UNSUPERVISED, the components are harder to interpret, and it's sensitive to scale, so "
      "standardize first.", source="Week 7 reading - PCA"),
    Q("W7-11", C, "W7", "Lasso regression selecting features during training is which feature-selection approach?",
      ["Filter", "Wrapper", "Embedded", "Manual"],
      "Embedded",
      "Filter = statistical tests on each feature (correlation). Wrapper = test feature subsets by model "
      "performance (recursive feature elimination). Embedded = selection happens inside model training (Lasso, tree importance).",
      source="Week 7 reading - Feature Selection"),
    Q("W7-12", C, "W7", "Why split data into TRAINING and TEST sets?",
      ["To make the dataset smaller so the model trains faster",
       "To evaluate the model on unseen data and check generalization",
       "Because pandas will not fit a model on one dataset alone",
       "To create additional features that the model can learn from"],
      "To evaluate the model on unseen data and check generalization",
      "Training data = learn the patterns. Test data = honest check on data the model never saw.",
      source="Week 7 reading - 4.2"),
    Q("W7-13", C, "W7", "Feature engineering differs from general data transformation because its focus is...",
      ["making raw data usable, clean and consistent", "improving model performance using domain knowledge",
       "storing the transformed data in a cloud database", "deleting the columns the model does not need"],
      "improving model performance using domain knowledge",
      "Transformation makes data USABLE. Feature engineering makes it USEFUL for prediction (ratios like "
      "debt-to-income, BMI, price per square foot).", source="Week 7 reading"),
    Q("W7-14", C, "W7", "Z-score standardization transforms a variable so that it has...",
      ["a range from 0 to 1 for every value", "a mean of 0 and a standard deviation of 1",
       "only positive values after rescaling", "no outliers, since extreme values are removed"],
      "a mean of 0 and a standard deviation of 1",
      "Formula: z = (x - mean) / std. Min-Max is the 0-to-1 one.", source="Week 7 reading"),
]

# ---------------------------------------------------------------------------
# CODE READING - pandas from Labs 2-7. Every one of these runs in the Code Lab.
# ---------------------------------------------------------------------------
K = "Code Reading"
BANK += [
    Q("K1", K, "PY", "What does this line do?",
      ["Reads a CSV file from a URL into a DataFrame named df", "Installs the pandas library from the web address",
       "Uploads the DataFrame df to the GitHub repository", "Opens the file in Excel and shows the first five rows"],
      "Reads a CSV file from a URL into a DataFrame named df",
      "pd.read_csv() reads comma-separated text into a DataFrame. It works with a URL too, which is how "
      "Labs 4-7 pull data straight from GitHub. (In the Code Lab this uses the embedded sample instead of the internet.)",
      data="megatelco",
      src="""
        url = "https://raw.githubusercontent.com/Stan-Pugsley/is_4487_base/refs/heads/main/DataSets/megatelco_leave_survey_data_cleaning_v2.csv"
        df = pd.read_csv(url)
        df.head()
      """, source="Labs 4-7"),
    Q("K2", K, "PY", "What is the PURPOSE of df.info()?",
      ["Shows summary statistics such as the mean, median and quartiles",
       "Shows the size, column names, non-null counts and data types",
       "Shows the first five rows of the DataFrame as a table", "Removes the columns that have no non-null values"],
      "Shows the size, column names, non-null counts and data types",
      "Lab 2: info() = high-level overview (size, names, types, missing values). head() = first rows. "
      "describe() = summary stats.", data="megatelco", src="df.info()", source="Lab 2 - Preview the Dataset"),
    Q("K3", K, "PY", "By default, which columns does df.describe() summarize?",
      ["Only the text (object) columns", "Only the numeric columns", "Every column, including the text columns",
       "Only the first column of the DataFrame"],
      "Only the numeric columns",
      "Lab 6: 'df.describe() only provides summary for numeric and date type variables.' For text/categories use value_counts().",
      data="megatelco", src="df.describe()", source="Lab 2 & Lab 6"),
    Q("K4", K, "PY", "The Megatelco sample has 40 rows and 16 columns. What does this print?",
      ["40", "16", "(40, 16)", "(16, 40)"],
      "(40, 16)", "df.shape is a tuple: (rows, columns). Note there are no parentheses after shape, because it's an attribute, not a method.",
      data="megatelco", src="print(df.shape)", source="Lab 4 Part 1; Lab 6"),
    Q("K5", K, "PY", "What is the purpose of this line?",
      ["Removes all spaces from the values inside each column",
       "Standardizes the column names (trim, lowercase, underscores)",
       "Converts every column in the DataFrame to string type", "Sorts the columns alphabetically by their new names"],
      "Standardizes the column names (trim, lowercase, underscores)",
      "' Data Overage Mb' becomes 'data_overage_mb'. It only touches the column NAMES (df.columns), not the values. "
      "Consistent names stop code from breaking (Lab 6 Part 1).",
      data="megatelco", setup=MESSY_COLUMNS,
      src="""
        print(list(df.columns)[:4])
        df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
        print(list(df.columns)[:4])
      """, source="Lab 6 & Lab 7"),
    Q("K6", K, "PY", "What does value_counts() show for a column?",
      ["The count of non-missing values in the column", "How many times each unique value appears",
       "The sum of all the values in the column", "The number of columns in the DataFrame"],
      "How many times each unique value appears",
      "It's the main tool for inspecting categorical/text columns (Lab 6), e.g. leave: STAY vs LEAVE counts.",
      data="megatelco", src="df['leave'].value_counts()", source="Lab 4 & Lab 6"),
    Q("K7", K, "PY", "Why would you run this?",
      ["To convert operating_system into numeric codes", "To store operating_system with the category dtype",
       "To delete operating_system from the DataFrame", "To sort the DataFrame by operating_system values"],
      "To store operating_system with the category dtype",
      "Repeated text values with a small fixed set of options belong in category. It also uses less memory and "
      "makes intent clear. Run it in the Code Lab to watch the dtype change.",
      data="megatelco", src="df['operating_system'] = df['operating_system'].astype('category')", source="Lab 6 Part 2"),
    Q("K8", K, "PY", "What makes this different from a plain .astype('category')?",
      ["Nothing; the two approaches give the same result", "It creates an ordered category: low < avg < high",
       "It converts the satisfaction column into numbers", "It removes rows whose satisfaction is 'avg'"],
      "It creates an ordered category: low < avg < high",
      "ordered=True means comparisons like df['reported_satisfaction'] > 'low' make sense. Satisfaction is ordinal, not nominal.",
      data="megatelco",
      src="""
        df['reported_satisfaction'] = pd.Categorical(df['reported_satisfaction'],
                                                     categories=['low', 'avg', 'high'], ordered=True)
        print(df['reported_satisfaction'].cat.categories)
        print((df['reported_satisfaction'] > 'low').sum(), "customers are above 'low'")
      """, source="Lab 6 Part 2"),
    Q("K9", K, "PY", "TRAP from Lab 7: the Megatelco data stores satisfaction as 'low', 'avg', 'high' "
      "(lowercase). What happens when this runs?",
      ["Works fine and the satisfaction levels are ordered Low < Medium < High",
       "Every value becomes NaN because the labels don't match the categories",
       "Python raises an error because the labels don't match the categories",
       "Only 'avg' becomes NaN because it isn't in the categories list"],
      "Every value becomes NaN because the labels don't match the categories",
      "pd.Categorical silently turns any value NOT in categories into NaN, and string matching is case-sensitive. "
      "Always check value_counts() first! Watch the missing count jump in the Code Lab.",
      data="megatelco",
      src="""
        df['reported_satisfaction'] = pd.Categorical(df['reported_satisfaction'],
                                                     categories=['Low', 'Medium', 'High'], ordered=True)
        print(df['reported_satisfaction'].isnull().sum(), "missing values now")
      """, source="Lab 7 Part 1 (as written in the lab)"),
    Q("K10", K, "PY", "TRAP from Lab 7: 'leave' contains 'LEAVE' and 'STAY'. What does this produce?",
      ["leave becomes 1 for LEAVE customers and 0 for STAY customers",
       "Every value becomes NaN because the dictionary keys don't match",
       "Python raises a KeyError because 'LEAVE' is not a key",
       "Nothing changes because map() leaves unmatched values as they are"],
      "Every value becomes NaN because the dictionary keys don't match",
      "The dictionary keys are 'yes'/'no', but the data says 'LEAVE'/'STAY'. The working version is "
      "df['leave'].map({'LEAVE': 1, 'STAY': 0}). Lab 6's task asks you to do exactly this conversion.",
      data="megatelco",
      src="""
        df['leave'] = df['leave'].map({'yes': 1, 'no': 0})
        print(df['leave'].value_counts(dropna=False))
      """, source="Lab 7 Part 1 (as written in the lab)"),
    Q("K11", K, "PY", "What does this line do?",
      ["Deletes the rows in which handset_price is missing", "Replaces missing handset_price values with the median",
       "Replaces every handset_price value with the median", "Calculates the median handset_price and prints it"],
      "Replaces missing handset_price values with the median",
      "fillna() only touches the NaN cells. Median is used because handset_price has outliers (125,000 and -200!).",
      data="megatelco", src="df['handset_price'] = df['handset_price'].fillna(df['handset_price'].median())",
      source="Lab 6 Part 3"),
    Q("K12", K, "PY", "What does this do?",
      ["Drops the income column and keeps all the rows", "Drops only the rows where income is missing",
       "Drops every row that has any missing value in any column",
       "Fills the missing income values with zero instead of dropping"],
      "Drops only the rows where income is missing",
      "subset= limits the check to the listed columns. Plain df.dropna() would remove rows missing ANYTHING "
      "(listwise deletion), which would delete far more rows here.",
      data="megatelco",
      src="""
        print(len(df), "rows before")
        df = df.dropna(subset=['income']).copy()
        print(len(df), "rows after")
      """, source="Lab 6 Part 3"),
    Q("K13", K, "PY", "In this 40-row Megatelco sample, what does the code print? (Hint: duplicated() "
      "flags rows that are exact copies of an EARLIER row.)",
      ["Number of duplicate rows: 0", "Number of duplicate rows: 1", "Number of duplicate rows: 2", "Number of duplicate rows: 40"],
      "Number of duplicate rows: 1",
      "Customer 13678 appears twice. duplicated() marks only the SECOND copy, so the sum is 1. "
      "drop_duplicates() keeps the first copy by default.",
      data="megatelco", src="print(f\"Number of duplicate rows: {df.duplicated().sum()}\")", source="Lab 6 Part 4"),
    Q("K14", K, "PY", "TRAP: the sample has 1 negative handset_price (-200) and 2 MISSING handset_price values. "
      "How many rows are left after this filter? (starting from 40)",
      ["39", "38", "37", "40"],
      "37",
      "NaN >= 0 evaluates to False, so the missing rows get dropped too, not just the -200. That's why "
      "Lab 6 fills missing handset_price with the median BEFORE running the business-rule filters.",
      data="megatelco",
      src="""
        df = df[df['handset_price'] >= 0]
        print(len(df))
      """, source="Lab 6 Part 5"),
    Q("K15", K, "PY", "What is the purpose of this block?",
      ["Deletes the rows in the top and bottom 1% of income",
       "Caps income at its 1st and 99th percentiles (Winsorizing)",
       "Rescales income to a 0-1 range using min and max", "Fills the missing income values with the 99th percentile"],
      "Caps income at its 1st and 99th percentiles (Winsorizing)",
      ".quantile([0.01, 0.99]) finds the cutoffs and .clip() pulls anything outside them back to the cutoff. "
      "No rows are removed: the -65000 income becomes the 1st-percentile value.",
      data="megatelco", setup="df = df.dropna(subset=['income']).copy()",
      src="""
        income_min, income_max = df['income'].quantile([0.01, 0.99])
        df.loc[:, 'income'] = df['income'].clip(lower=income_min, upper=income_max)
      """, source="Lab 6 Part 6"),
    Q("K16", K, "PY", "This is the IQR method. What does the last line keep?",
      ["Only the rows whose text_message_count is above the upper fence",
       "Rows within Q1 - 1.5*IQR and Q3 + 1.5*IQR (outliers removed)",
       "Only the rows above the median text_message_count", "All of the rows, because the filter only adds columns"],
      "Rows within Q1 - 1.5*IQR and Q3 + 1.5*IQR (outliers removed)",
      "This is the Lab 6 Part 5 task: set thresholds with the IQR, then boolean-filter. & means AND.",
      data="megatelco", setup=LAB6_CLEAN,
      src="""
        q1 = df['text_message_count'].quantile(0.25)
        q3 = df['text_message_count'].quantile(0.75)
        iqr = q3 - q1
        lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        df = df[(df['text_message_count'] >= lower) & (df['text_message_count'] <= upper)]
      """, source="Lab 6 Part 5; Week 5 reading"),
    Q("K17", K, "PY", "What does this produce?",
      ["The 10 cheapest listings in the entire rental dataset", "The 10 neighborhoods with the highest average price",
       "The number of listings in each of the top 10 neighborhoods",
       "The 10 most expensive individual listings in the dataset"],
      "The 10 neighborhoods with the highest average price",
      "Read it left to right: group by nhood -> take price -> mean -> sort descending -> first 10.",
      data="rent", src="df.groupby('nhood')['price'].mean().sort_values(ascending=False).head(10)",
      source="Lab 4 Part 3"),
    Q("K18", K, "PY", "What does .corr() return here?",
      ["A single correlation number for the whole table", "A correlation matrix for every pair of the columns",
       "The covariance matrix of the four selected columns", "A scatterplot matrix of the four selected columns"],
      "A correlation matrix for every pair of the columns",
      "Lab 5 then visualizes it with sns.heatmap(corr_matrix, annot=True, cmap='coolwarm'). The diagonal is always 1.",
      data="spotifool", src="df[['danceability', 'energy', 'tempo', 'downloads']].corr()", source="Lab 5 Part 4"),
    Q("K19", K, "PY", "What chart does this create, and what does bins=30 control?",
      ["A bar chart of price, where bins=30 sets the number of bars",
       "A histogram of price, where bins=30 sets how many intervals",
       "A boxplot of price, where bins=30 sets the number of whiskers",
       "A scatterplot of price, where bins=30 sets the number of points"],
      "A histogram of price, where bins=30 sets how many intervals",
      "In the Code Lab, notice how the one $33,000 listing stretches the x-axis and squeezes everything else "
      "into the first few bins. That's an outlier showing up in a chart.",
      data="rent",
      src="""
        plt.hist(df['price'], bins=30)
        plt.title("Distribution of Rental Prices")
        plt.xlabel("Price ($)")
        plt.ylabel("Count")
        plt.show()
      """, source="Lab 5 Part 3"),
    Q("K20", K, "PY", "What new column does this create?",
      ["A True/False column that flags the customers who sent over 500 texts",
       "A 1/0 flag column: 1 if the customer sent more than 500 texts",
       "A column that holds the number of texts above 500", "A column that replaces text_message_count with 1 and 0"],
      "A 1/0 flag column: 1 if the customer sent more than 500 texts",
      "(condition) creates True/False, and .astype(int) turns True/False into 1/0. That's a binary flag feature (Lab 7).",
      data="megatelco",
      src="""
        df['high_texter'] = (df['text_message_count'] > 500).astype(int)
        df['high_texter'].value_counts()
      """, source="Lab 7 Part 2"),
    Q("K21", K, "PY", "Why is 1 added to the denominator?",
      ["To round the ratio to the nearest whole number", "To avoid dividing by zero when data_mb_used is 0",
       "To convert the ratio to a percentage value", "It is a typo and does not change the result"],
      "To avoid dividing by zero when data_mb_used is 0",
      "This is feature creation: a ratio feature (Lab 7 Part 2).",
      data="megatelco", setup=LAB6_CLEAN,
      src="df['overage_ratio'] = df['data_overage_mb'] / (df['data_mb_used'] + 1)", source="Lab 7 Part 2"),
    Q("K22", K, "PY", "What does pd.qcut(..., q=3, labels=[...]) do here?",
      ["Splits income into 3 ranges of equal width (same dollar span), labeled Low/Medium/High",
       "Splits income into 3 groups with about equal counts, labeled Low/Medium/High",
       "Sorts the incomes and labels the top third High, dropping the rest",
       "Creates 3 new columns, one for each of Low, Medium and High"],
      "Splits income into 3 groups with about equal counts, labeled Low/Medium/High",
      "qcut = quantile (equal-frequency) bins. value_counts() shows about the same count in each group.",
      data="megatelco", setup=LAB6_CLEAN,
      src="""
        df['income_group'] = pd.qcut(df['income'], q=3, labels=['Low', 'Medium', 'High'])
        df['income_group'].value_counts()
      """, source="Lab 7 Part 3"),
    Q("K23", K, "PY", "How is this different from qcut?",
      ["It isn't; both functions split the data into equal-sized groups",
       "pd.cut makes 3 equal-width ranges, so group sizes can be uneven",
       "pd.cut only sorts the rows; it does not create groups", "pd.cut only works on text columns, not numeric ones"],
      "pd.cut makes 3 equal-width ranges, so group sizes can be uneven",
      "Equal-width bins on skewed data put most rows in one bin. Compare the value_counts with K22's in the Code Lab.",
      data="megatelco", setup=LAB6_CLEAN,
      src="""
        df['usage_group'] = pd.cut(df['data_mb_used'], bins=3, labels=['Light', 'Moderate', 'Heavy'])
        df['usage_group'].value_counts()
      """, source="Lab 7 Part 3 task"),
    Q("K24", K, "PY", "operating_system has 2 values (Android, IOS). After this line, what happens to the columns?",
      ["Nothing changes, because get_dummies only reports the categories",
       "operating_system becomes two columns: os_Android and os_IOS",
       "operating_system is recoded as the numbers 1 (Android) and 2 (IOS)",
       "A new True/False column is added for each customer in the data"],
      "operating_system becomes two columns: os_Android and os_IOS",
      "One-hot encoding: one new column per category (newer pandas shows True/False instead of 1/0), and the original column is dropped. Shape goes from 16 to 17 columns (-1 +2).",
      data="megatelco",
      src="""
        print(df.shape)
        df_encoded = pd.get_dummies(df, columns=['operating_system'], prefix='os')
        print(df_encoded.shape)
        df_encoded.filter(like='os_').head()
      """, source="Lab 7 Part 5"),
    Q("K25", K, "PY", "After MinMaxScaler, what is the range of income_scaled?",
      ["-1 to 1", "0 to 1", "mean 0, std 1", "the same as income"],
      "0 to 1",
      "MinMaxScaler applies (x - min) / (max - min). StandardScaler would give mean 0 and std 1. "
      "(Needs scikit-learn installed to run.)",
      data="megatelco", setup=LAB6_CLEAN,
      src="""
        from sklearn.preprocessing import MinMaxScaler
        scaler = MinMaxScaler()
        df_scaled = scaler.fit_transform(df[['income', 'data_mb_used']])
        df['income_scaled'] = df_scaled[:, 0]
        df['income_scaled'].describe()
      """, source="Lab 7 Part 4"),
    Q("K26", K, "PY", "What is the difference between these two lines' results?",
      ["No difference; both lines return the same type of object, namely a DataFrame",
       "df['price'] returns a Series; df[['price', 'beds']] returns a DataFrame",
       "The first returns a DataFrame and the second returns a list",
       "The second line causes an error because of the double brackets"],
      "df['price'] returns a Series; df[['price', 'beds']] returns a DataFrame",
      "Single brackets with one name give a Series. Double brackets (a LIST of names) give a DataFrame. Lab 2 task 1.3 uses df[['mpg','hp']].",
      data="rent",
      src="""
        a = df['price']
        b = df[['price', 'beds']]
        print(type(a).__name__, type(b).__name__)
      """, source="Lab 2; Lab 4"),
    Q("K27", K, "PY", "What does this sort do?",
      ["Sorts by price only, and ignores the beds column",
       "Sorts by beds first, then by price within each beds value",
       "Sorts by price first, then by beds within each price", "Sorts by beds and price, both in descending order"],
      "Sorts by beds first, then by price within each beds value",
      "This is Lab 2 task 4.2 ('sort by cyl and then by hp'). The first column in the list is the primary sort.",
      data="rent", src="df.sort_values(['beds', 'price']).head(8)", source="Lab 2 Task 4"),
    Q("K28", K, "PY", "Why does Lab 6 make this copy right after loading the data?",
      ["To make the dataset twice as large for training", "To keep an untouched original copy while df is cleaned",
       "To convert every column to its correct data type", "To remove duplicate rows from the DataFrame"],
      "To keep an untouched original copy while df is cleaned",
      "Week 4 best practice: 'Back up raw data. Never overwrite your original dataset.' Lab 6 Part 4 counts "
      "duplicates on copied_df later.", data="megatelco", src="copied_df = df.copy(deep=True)", source="Lab 6"),
    Q("K29", K, "PY", "StreamFlow has ages of -10 and 150. What does this block do?",
      ["Deletes every customer whose age is under 18 or over 120 from the whole dataset",
       "Sets ages under 18 or over 120 to missing, then fills them with the median",
       "Clips ages under 18 up to 18 and ages over 120 down to 120",
       "Calculates the average age of the customers who are 18 to 120"],
      "Sets ages under 18 or over 120 to missing, then fills them with the median",
      "| means OR. .loc[rows, 'age'] = np.nan blanks out the bad values, and fillna(median) imputes them. "
      "The rows are kept, which matters with a small (250-row) dataset.",
      data="streamflow",
      src="""
        df.loc[(df['age'] < 18) | (df['age'] > 120), 'age'] = np.nan
        df['age'] = df['age'].fillna(df['age'].median()).round().astype(int)
        df['age'].describe()
      """, source="Demo 6 (StreamFlow)"),
    Q("K30", K, "PY", "StreamFlow has dates like '2022-13-01' and 'not a date'. What does errors='coerce' do?",
      ["Raises an error when a date is invalid", "Turns dates it cannot parse into NaT (missing)",
       "Deletes the rows that contain bad dates", "Guesses the closest valid date for each bad value"],
      "Turns dates it cannot parse into NaT (missing)",
      "Week 6: 'invalid dates will be set to NaT, which can be flagged and handled separately.' Converting "
      "the type is what REVEALED these missing dates.",
      data="streamflow",
      src="""
        df['signup_date'] = pd.to_datetime(df['signup_date'], errors='coerce')
        print(df['signup_date'].isnull().sum(), "bad dates became NaT")
      """, source="Demo 6; Week 6 reading 2.2"),
    Q("K31", K, "PY", "gender is ~33% each of Male/Female/Non-binary with some missing. Why does Demo 6 do this "
      "instead of filling with the mode?",
      ["Because the mode is impossible to compute for text categories",
       "Mode fill would distort the even split; 'Unknown' assumes nothing",
       "Because rows with a missing gender should be deleted instead",
       "Because fillna cannot be used on category columns at all"],
      "Mode fill would distort the even split; 'Unknown' assumes nothing",
      "A category column must have 'Unknown' ADDED as an allowed value before fillna can use it. The demo also "
      "notes that imputing a sensitive attribute raises ethical concerns.",
      data="streamflow", setup="df['gender'] = df['gender'].astype('category')",
      src="""
        df['gender'] = df['gender'].cat.add_categories('Unknown')
        df['gender'] = df['gender'].fillna('Unknown')
        df['gender'].value_counts(dropna=False)
      """, source="Demo 6 (StreamFlow)"),
    Q("K32", K, "PY", "What does this filter keep?",
      ["Loans that are Defaulted OR have ApplicantIncome over 5000",
       "Loans that are Defaulted AND have ApplicantIncome over 5000",
       "Every loan, with only the three listed columns shown",
       "An error, because two filters cannot be combined this way"],
      "Loans that are Defaulted AND have ApplicantIncome over 5000",
      "& = AND, | = OR. Each condition needs its own parentheses.",
      data="fintrust",
      src="""
        risky = df[(df['LoanStatus'] == 'Defaulted') & (df['ApplicantIncome'] > 5000)]
        risky[['Loan_ID', 'ApplicantIncome', 'LoanStatus']]
      """, source="Week 5 case (FinTrust)"),
    Q("K33", K, "PY", "What does this return for the FinTrust sample?",
      ["The average loan amount of Defaulted loans in each EmploymentStatus group",
       "The share of loans that Defaulted in each EmploymentStatus group",
       "The count of Defaulted loans in each EmploymentStatus group",
       "A bar chart of default counts for each EmploymentStatus group"],
      "The share of loans that Defaulted in each EmploymentStatus group",
      "(LoanStatus == 'Defaulted') is True/False, and the mean of True/False is the fraction that are True. "
      "groupby then does that per group. This is the 'default rates across employment types' task from the Week 5 case.",
      data="fintrust",
      src="""
        df['defaulted'] = (df['LoanStatus'] == 'Defaulted')
        df.groupby('EmploymentStatus')['defaulted'].mean()
      """, source="Week 5 case (FinTrust)"),
    Q("K34", K, "PY", "What does np.log1p do to a right-skewed column like income?",
      ["Removes the skew by dropping the largest values", "Compresses the large values to reduce the right skew",
       "Rescales the column so that its values run from 0 to 1", "Sorts the column from smallest to largest"],
      "Compresses the large values to reduce the right skew",
      "log(0) is undefined, so log1p adds 1 first (the Week 7 'add a small number' tip). Compare the skew before and after in the Code Lab.",
      data="spotifool",
      src="""
        print(round(df['downloads'].skew(), 2))
        df['log_downloads'] = np.log1p(df['downloads'])
        print(round(df['log_downloads'].skew(), 2))
      """, source="Week 7 reading - Log Scaling"),
    Q("K35", K, "PY", "What kind of join is this, and which rows are kept?",
      ["Inner join: only the customers found in both tables",
       "Left join: all customers kept; missing plans become NaN",
       "Outer join: every row from both tables is kept, with NaN gaps", "Right join: every row of plans is kept"],
      "Left join: all customers kept; missing plans become NaN",
      "how='left' keeps the LEFT table intact. Customer C4 has no plan, so its plan columns are NaN.",
      src="""
        customers = pd.DataFrame({'cust_id': ['C1', 'C2', 'C3', 'C4'], 'region': ['N', 'S', 'E', 'W']})
        plans = pd.DataFrame({'cust_id': ['C1', 'C2', 'C3', 'C5'], 'plan': ['Basic', 'Premium', 'Basic', 'Standard']})
        merged = pd.merge(customers, plans, on='cust_id', how='left')
        merged
      """, source="Week 7 reading - Merging"),
    Q("K36", K, "PY", "Why does Lab 6 use .loc[:, 'col'] on the left side here?",
      ["It makes the assignment run faster on large data", "To make sure the original DataFrame is actually updated",
       "To select only the first column and ignore the rest", "It converts the column to the category type"],
      "To make sure the original DataFrame is actually updated",
      "Lab 6 note: 'When assigning values to a DataFrame, especially after filtering or copying, it's best to use .loc.'",
      data="megatelco", src="df.loc[:, 'data_leftover_mb'] = df['data_leftover_mb'].fillna(0)", source="Lab 6 Part 3 note"),
    Q("K37", K, "PY", "What does this create?",
      ["A pie chart of the 10 largest neighborhoods", "A bar chart of the 10 most common neighborhoods",
       "A histogram of price for the top 10 listings", "A scatterplot of nhood against price for 10 listings"],
      "A bar chart of the 10 most common neighborhoods",
      "value_counts().head(10) gives the top 10 categories by count, and sns.barplot draws them (Lab 5 Part 3). "
      "Bar charts are the go-to chart for categorical variables.",
      data="rent",
      src="""
        top_nhoods = df['nhood'].value_counts().head(10)
        sns.barplot(x=top_nhoods.values, y=top_nhoods.index)
        plt.title("Top 10 Neighborhoods by Listing Count")
        plt.show()
      """, source="Lab 5 Part 3"),
]

# ---------------------------------------------------------------------------
# BUSINESS CASES - "about half of the questions will use business case questions"
# ---------------------------------------------------------------------------
B = "Business Cases"
FINTRUST_CONTEXT = ("FINTRUST BANK (Week 5 case): find which customers are likely to default. Columns: "
                    "Loan_ID, Gender, Age, Married, Education, EmploymentStatus, ApplicantIncome, LoanAmount, "
                    "LoanTerm, CreditScore (300-850), HasPreviousDefaults (1/0), LoanStatus (Defaulted/Paid)")
STREAMFLOW_CONTEXT = ("STREAMFLOW (Week 6 case/demo): streaming service building a churn model. 250 customers. Columns: "
                      "customer_id, signup_date, age, gender, region, monthly_fee, total_streaming_hours, "
                      "num_devices, plan_type, support_tickets_last_6mo, churned (1/0)")
RENT_CONTEXT = ("SF RENTALS (Labs 4 & 5): Craigslist rental listings. Columns: post_id, date, year, nhood, city, "
                "county, price, beds, baths, sqft, room_in_apt (0 = whole apartment, 1 = a room), address, lat, lon, "
                "title, descr, details. Many columns are mostly empty.")
BANK += [
    Q("B1", B, "W2", "Megatelco wants to know which current customers will LEAVE when their contract expires. "
      "What kind of analytics problem is this?",
      ["Unsupervised clustering of customer groups", "Supervised classification with leave as the target",
       "Supervised regression with income as the target", "Descriptive reporting of last year's churn"],
      "Supervised classification with leave as the target",
      "Historical LEAVE/STAY labels exist, so it's supervised. The target is a category, so it's classification. "
      "The Week 3 sample charter: 'Predict which customers will churn using a classification model.'",
      context=MEGATELCO_CONTEXT, source="Week 2 slides & Week 3 sample charter"),
    Q("B2", B, "W3", "MegaTelCo loses 20% of customers each period. Which is the BUSINESS OBJECTIVE (not the data mining goal)?",
      ["Build a classification model that predicts which customers will leave",
       "Match the last campaign's 2% retention gain while spending much less",
       "Compute the correlation between income and leave for all customers",
       "One-hot encode operating_system before fitting the model"],
      "Match the last campaign's 2% retention gain while spending much less",
      "That's the benchmark for success in the sample MegaTelCo charter. The model is the data mining goal that supports it.",
      context=MEGATELCO_CONTEXT, source="Week 3 slides - Sample Project Charter: MegaTelCo"),
    Q("B3", B, "W5", "Megatelco's handset_price has a max of 125,000 and a min of -200. What's the BEST first step?",
      ["Ignore them, because most models handle outliers on their own",
       "Check both values against business rules before changing anything",
       "Delete the handset_price column since it has bad values",
       "Replace both extreme values with the mean right away"],
      "Check both values against business rules before changing anything",
      "Lab 6: 'Some outliers may be removed using business logic... ask business experts for the max/min values "
      "that are possible.' Lab 6 removes handset_price < 0. Error -> fix/remove. Rare but real -> keep or cap.",
      context=MEGATELCO_CONTEXT, data="megatelco", src="df['handset_price'].describe()", source="Lab 6 Part 5"),
    Q("B4", B, "W6", "considering_change_of_plan (yes/no) is missing for some Megatelco customers. Lab 6 suggests "
      "which options for a CATEGORICAL column? (Select all that apply)",
      ["Fill with the mode (most common value)", "Fill with a placeholder such as 'unknown'",
       "Fill with the mean of the other customers", "Drop those rows if there are only a few"],
      ["Fill with the mode (most common value)", "Fill with a placeholder such as 'unknown'",
       "Drop those rows if there are only a few"],
      "You can't take the mean of yes/no. Lab 6 Part 3: 'For categories, would a placeholder like \"unknown\" or "
      "the most common value (mode) work? Or is it better to drop those rows?'",
      kind="multi", context=MEGATELCO_CONTEXT, source="Lab 6 Part 3"),
    Q("B5", B, "W5", "FinTrust wants to compare ApplicantIncome between Defaulted and Paid loans. Which chart does the "
      "case ask for?",
      ["A pie chart showing the share of income by LoanStatus", "A boxplot of ApplicantIncome grouped by LoanStatus",
       "A histogram of Loan_ID split by LoanStatus", "A line chart of ApplicantIncome across Loan_ID"],
      "A boxplot of ApplicantIncome grouped by LoanStatus",
      "Grouped boxplots compare a numeric variable ACROSS categories (Week 5 reading, bivariate section).",
      context=FINTRUST_CONTEXT, data="fintrust",
      src="""
        sns.boxplot(x='LoanStatus', y='ApplicantIncome', data=df)
        plt.title("Applicant Income by Loan Status")
        plt.show()
      """, source="Week 5 case - Visualization task"),
    Q("B6", B, "W5", "The FinTrust case asks: 'Could using Gender or Marital Status to predict default raise fairness "
      "concerns?' What's the best answer?",
      ["No, because adding more variables always improves fairness",
       "Yes, they can encode historical bias, so audit the model for fairness",
       "Only if the model is a complex neural network rather than a simple one",
       "No, because demographic data is anonymous by definition"],
      "Yes, they can encode historical bias, so audit the model for fairness",
      "Week 5 ethics section: avoid bias and discrimination, audit models, engage diverse stakeholders. Lending "
      "decisions are also regulated.", context=FINTRUST_CONTEXT, source="Week 5 case - Ethical Reflection"),
    Q("B7", B, "W6", "A FinTrust LoanAmount is -24,040. Which kind of validation catches this?",
      ["Range check", "Referential integrity", "Uniqueness constraint", "Schema naming"],
      "Range check", "A loan amount must be > 0. That's a range check based on domain knowledge.",
      context=FINTRUST_CONTEXT, data="fintrust", src="df[df['LoanAmount'] < 0]", source="Week 6 reading 2.1"),
    Q("B8", B, "W6", "Which FinTrust check enforces a UNIQUENESS constraint?",
      ["(df['LoanAmount'] > 0).all()", "df['Loan_ID'].duplicated().sum() == 0",
       "df['CreditScore'].between(300, 850).all()", "df.isnull().sum().sum() == 0"],
      "df['Loan_ID'].duplicated().sum() == 0",
      "Primary keys like Loan_ID must be unique. CreditScore.between(300, 850) is a RANGE check.",
      context=FINTRUST_CONTEXT, data="fintrust", src="print(df['Loan_ID'].duplicated().sum())", source="Week 5 case; Week 6 reading 2.3"),
    Q("B9", B, "W6", "StreamFlow has only 250 rows and wants to keep as much data as possible for ML. A few ages are "
      "-10 and 150. Best approach?",
      ["Delete every row where the age is impossible, to keep the data clean",
       "Mark impossible ages as missing, then impute with the median",
       "Leave the ages as they are, because outliers don't matter",
       "Replace the impossible ages with 0 so they stay in the data"],
      "Mark impossible ages as missing, then impute with the median",
      "That's exactly what Demo 6 does. With a small dataset you drop as few rows as possible, and the median is "
      "robust to the remaining edge cases.", context=STREAMFLOW_CONTEXT, source="Demo 6"),
    Q("B10", B, "W6", "StreamFlow is predicting churn. Which feature would cause DATA LEAKAGE?",
      ["monthly_fee (the plan price the customer pays)", "num_devices (devices linked to the account)",
       "cancellation_reason (filled in at cancellation)", "region (where the customer lives)"],
      "cancellation_reason (filled in at cancellation)",
      "It only exists AFTER the customer churns, so it wouldn't be known at prediction time. The model would look "
      "amazing and be useless.", context=STREAMFLOW_CONTEXT, source="Week 6 reading 3.6"),
    Q("B11", B, "W4", "In the SF rentals data, room_in_apt is 0 or 1. What type of variable is it?",
      ["Continuous (numeric)", "Binary (categorical)", "Ordinal (ranked categories)", "Text (free-form)"],
      "Binary (categorical)", "0 = entire apartment, 1 = single room. The data dictionary calls it Binary.",
      context=RENT_CONTEXT, source="Labs 4/5 data dictionary"),
    Q("B12", B, "W5", "One SF listing in a historically ~$2,500 neighborhood (2005) is priced at $33,000/month. "
      "What should you do FIRST?",
      ["Delete it right away because it is an outlier", "Investigate whether it is a typo or a real listing first",
       "Keep it and use it to set the new average price",
       "Log-transform the entire dataset before looking at the outlier"],
      "Investigate whether it is a typo or a real listing first",
      "Week 5: distinguish error-based outliers from valid extreme values. Lab 5 asks: 'Should those outlier values "
      "be removed? Or are they valid rental properties?'", context=RENT_CONTEXT, data="rent",
      src="df.sort_values('price', ascending=False).head(3)", source="Lab 5 Part 2"),
    Q("B13", B, "W4", "In the SF rentals data, baths and sqft are mostly empty. What's a reasonable takeaway from Lab 4's reflection?",
      ["Fill baths and sqft with 0 so every row can be used",
       "Consider dropping them or analyzing only listings with values",
       "Treat baths and sqft as the target variables to predict",
       "Ignore the blanks, since missing values rarely change a model's results"],
      "Consider dropping them or analyzing only listings with values",
      "Imputing a column that is ~80% missing mostly invents data. Lab 4 asks: 'Are those variables usable and useful?'",
      context=RENT_CONTEXT, data="rent", src="df.isnull().sum()", source="Lab 4 Reflection 4.2"),
    Q("B14", B, "W4", "Earworms case: a sample shows a 0.98 correlation between downloads and 'harmonic surprises'. "
      "What is the most careful conclusion?",
      ["Harmonic surprise clearly causes higher downloads, so add more of it",
       "Strong link worth investigating; correlation doesn't prove causation",
       "There is no real relationship, since the sample is too small to tell",
       "Higher downloads cause more harmonic surprises, since 0.98 is near 1"],
      "Strong link worth investigating; correlation doesn't prove causation",
      "Turning information into KNOWLEDGE requires critical thinking. Watch for spurious relationships (Week 1: statistical thinking).",
      source="Week 4 slides - Earworms case"),
    Q("B15", B, "W3", "FreshGro: 'Increase on-time deliveries from 82% to 95% within six months.' Why is this a good objective?",
      ["It is specific, measurable and time-bound", "It names the algorithm to be used",
       "It lists every variable in the dataset", "It avoids numbers so it stays flexible"],
      "It is specific, measurable and time-bound",
      "It's also tied to SLAs, customer satisfaction and revenue.", source="Week 3 reading - Case Study"),
    Q("B16", B, "W2", "Spotifool: which column should NOT be used as a predictor of downloads?",
      ["danceability", "song_id", "energy", "artist_popularity"],
      "song_id",
      "Same idea as customer_id in Megatelco: an ID is just a label and carries no information about the song.",
      context=SPOTIFOOL_CONTEXT, source="Practice Midterm dataset; Review page hint"),
    Q("B17", B, "W5", "Spotifool's loudness values are all negative (-30 to 0 dB). Are they errors?",
      ["Yes, delete them, because negatives are impossible",
       "No, loudness in dB can be naturally negative, so they are valid",
       "Yes, convert all of them to positive numbers using the absolute value",
       "Only the values below -20 dB are errors; the rest are valid"],
      "No, loudness in dB can be naturally negative, so they are valid",
      "The dataset description says 'Range: -30 to 0 dB. Lower values mean quieter tracks.' Not every negative "
      "number is an error. Compare that to a negative handset price.",
      context=SPOTIFOOL_CONTEXT, source="Practice Midterm dataset description"),
]


# ---------------------------------------------------------------------------
# SHORT ESSAYS (100 words or less) - checked against key points
# ---------------------------------------------------------------------------
ESSAYS = [
    {"id": "E1", "source": "Practice Midterm Q21",
     "prompt": "In 100 words or less, explain the role of Exploratory Data Analysis (EDA) in business analytics. "
               "Discuss: how EDA helps detect data quality issues; how it guides variable selection and "
               "transformation; how it can reveal unexpected patterns or relationships. Include at least one "
               "visualization or statistical technique and the insight it could provide.",
     "points": [("data quality issues (missing values, duplicates, outliers)", ["missing", "duplicate", "outlier", "quality", "error", "null"]),
                ("guides variable selection / transformation", ["select", "transform", "skew", "log", "variable", "feature", "encode"]),
                ("reveals patterns / relationships", ["pattern", "relationship", "correlat", "trend", "unexpected"]),
                ("names a specific technique", ["histogram", "boxplot", "box plot", "scatter", "heatmap", "describe", "iqr", "median", "correlation"]),
                ("states the insight that technique gives", ["shows", "reveal", "identify", "spot", "detect", "find"])],
     "model": "EDA is the step where analysts \"listen\" to the data before modeling it. Summary statistics "
              "and charts expose quality problems such as missing values, duplicates and outliers. For "
              "example, a boxplot of handset_price would show an impossible -$200 price. EDA also guides "
              "preparation: a right-skewed histogram of income suggests a log transform or median "
              "imputation, and a correlation heatmap shows which variables are related to the target or "
              "redundant with each other. Scatterplots can reveal unexpected relationships, like heavy "
              "data-overage users churning more, which leads to new hypotheses. EDA keeps models from "
              "being built on faulty data."},
    {"id": "E2", "source": "Week 3",
     "prompt": "In 100 words or less, explain the difference between a business objective and a data mining "
               "goal, using an example.",
     "points": [("defines business objective (business outcome)", ["business objective", "outcome", "business goal", "strategic"]),
                ("defines data mining goal (technical/analytic task)", ["data mining goal", "model", "predict", "technical", "analytic"]),
                ("explains how they connect", ["support", "translate", "bridge", "connect", "achieve"]),
                ("gives a concrete example", ["churn", "deliver", "%", "percent", "fraud", "sales"])],
     "model": "A business objective is the measurable outcome the organization wants, such as \"reduce "
              "customer churn by 10% in six months.\" A data mining goal is the analytic task that supports "
              "it, such as \"build a classification model that predicts each customer's probability of "
              "churning\" so marketing can target retention offers. In CRISP-DM, the data mining goal "
              "translates the business objective into work the analytics team can do. The model only "
              "succeeds if it helps achieve the business objective. FreshGro is an example: the objective "
              "was 95% on-time deliveries, and the data mining goal was to predict at-risk delivery runs."},
    {"id": "E3", "source": "Weeks 1 & 3",
     "prompt": "In 100 words or less, explain why CRISP-DM is described as iterative rather than linear. Give an example.",
     "points": [("says phases are revisited", ["revisit", "go back", "loop", "return", "iterat"]),
                ("new insights from data change direction", ["insight", "discover", "learn", "new information"]),
                ("living documents / updated charter or objectives", ["living", "update", "charter", "reframe", "revise"]),
                ("example", ["freshgro", "warehouse", "delivery", "example", "e.g"])],
     "model": "CRISP-DM is iterative because what you learn in later phases often changes earlier "
              "decisions. Exploring or modeling the data can show that the original assumptions were "
              "wrong, so the team goes back to Business Understanding to reframe the objective and update "
              "living documents like the project charter. At FreshGro, leadership assumed late deliveries "
              "came from traffic. Process mapping and data exploration showed the real bottleneck was the "
              "warehouse loading dock, so the team refocused the project and cut delays by 18%. Iteration "
              "is a sign of agility, not of poor planning."},
    {"id": "E4", "source": "Lab 6 / Week 6",
     "prompt": "In 100 words or less, describe how you would handle missing values in the Megatelco dataset, "
               "and why different columns need different strategies.",
     "points": [("median for numeric with outliers", ["median"]),
                ("0 when missing means none", [" 0", "zero", "none"]),
                ("mode or 'unknown' for categorical", ["mode", "unknown", "most common"]),
                ("drop rows when only a few / essential", ["drop", "remove", "few"]),
                ("check first / understand why missing", ["isnull", "why", "pattern", "random", "check"])],
     "model": "First, I would run df.isnull().sum() to count missing values in each column and think about "
              "why each one is missing. The right fix depends on the column. Numeric columns with outliers, "
              "like handset_price and average_call_duration, get the median, because it isn't distorted by "
              "extreme values. A missing data_leftover_mb probably means no leftover data, so I would fill "
              "it with 0. Categorical columns like considering_change_of_plan get the mode or an "
              "\"unknown\" placeholder. Only ten rows are missing income, so I would drop them. Every "
              "choice affects the analysis, so I would document it."},
    {"id": "E5", "source": "Weeks 5 & 6",
     "prompt": "In 100 words or less, explain how you decide whether an outlier should be removed, capped, or kept.",
     "points": [("detect (IQR / boxplot / describe)", ["iqr", "boxplot", "box plot", "describe", "quartile"]),
                ("error vs valid extreme value", ["error", "valid", "real", "legitimate", "typo", "impossible"]),
                ("business rules / domain experts", ["business", "domain", "expert", "rule"]),
                ("capping/winsorizing or transform as option", ["cap", "clip", "winsor", "log", "transform"])],
     "model": "First I would find outliers with describe(), a boxplot, or the IQR rule (below Q1 - 1.5×IQR "
              "or above Q3 + 1.5×IQR). Then I would decide whether each one is an error or a real but rare "
              "value. Business rules and domain experts help: a negative handset price is impossible, so I "
              "would remove or correct it. A real but extreme value, like a luxury rental, I would keep, "
              "and if it distorts the analysis I could cap it at the 1st/99th percentiles (winsorizing with "
              ".clip()) or apply a log transform. I would document every decision."},
    {"id": "E6", "source": "Weeks 6 & 7",
     "prompt": "In 100 words or less, explain what data leakage is, why it is dangerous, and how to avoid it.",
     "points": [("defines leakage (info not available at prediction time)", ["not available", "future", "prediction time", "wouldn't be known", "after"]),
                ("why dangerous (inflated performance)", ["inflat", "unrealistic", "too good", "overestimat", "cheat"]),
                ("example", ["february", "cancel", "example", "e.g"]),
                ("prevention (train/test split, only past info)", ["split", "test", "known at", "before", "timing"])],
     "model": "Data leakage happens when a model is trained on information that would not be available at "
              "the moment the prediction is made, such as future data or data derived from the target. "
              "This makes test performance look unrealistically good, and the model then fails in real "
              "use. For example, predicting January churn with February activity, or with a "
              "\"cancellation_reason\" field, leaks the answer. To avoid it, I would build features only "
              "from information known before the prediction point, split the data into training and test "
              "sets before transforming it, and be careful with target encoding."},
    {"id": "E7", "source": "Week 7 / Lab 7",
     "prompt": "In 100 words or less, compare one-hot encoding and ordinal encoding, with a Megatelco example of each.",
     "points": [("one-hot for nominal (no order)", ["nominal", "no order", "unordered"]),
                ("one-hot creates a 0/1 column per category", ["column", "binary", "0/1", "dummies", "get_dummies"]),
                ("ordinal for ordered categories", ["ordinal", "order", "rank"]),
                ("Megatelco examples", ["operating_system", "android", "satisfaction", "usage", "low", "high"])],
     "model": "Models need numbers, so categorical variables must be encoded. One-hot encoding is for nominal "
              "variables with no natural order. It creates a separate 0/1 column for each category, so "
              "operating_system becomes os_Android and os_IOS (pd.get_dummies), and the model doesn't "
              "assume one is \"bigger\" than the other. The downside is that it adds columns, which "
              "increases dimensionality. Ordinal encoding is for ordered categories. It maps each level to "
              "an integer that keeps the rank, so reported_satisfaction low/avg/high becomes 1/2/3. Using "
              "ordinal encoding on nominal data would invent a false order."},
    {"id": "E8", "source": "Week 4",
     "prompt": "In 100 words or less, explain the difference between data, information, and knowledge with a business example.",
     "points": [("data = raw facts without context", ["raw", "facts", "without context", "unprocessed"]),
                ("information = processed/organized with meaning", ["processed", "organized", "context", "summar", "meaning"]),
                ("knowledge = insight + experience -> action", ["insight", "experience", "action", "decision", "knowledge"]),
                ("example", ["sales", "customer", "gym", "score", "example"])],
     "model": "Data is raw facts without context, such as the numbers in a list of purchase amounts. "
              "Information is data that has been processed or organized so it has meaning, such as a report "
              "showing that average purchases rose 15% last quarter, mostly from customers over 50. "
              "Knowledge is the insight that comes from interpreting information with experience and "
              "critical thinking, and it leads to action: \"Customers over 50 in coastal cities buy more gym "
              "memberships in January, so we should target them with New Year promotions.\" Analytics turns "
              "data into information, and information into knowledge that supports decisions."},
    {"id": "E9", "source": "Weeks 4 & 6",
     "prompt": "In 100 words or less, explain why it matters to set correct data types (e.g., category, datetime, numeric) "
               "before analysis.",
     "points": [("wrong types break calculations/plots/models", ["calculat", "math", "error", "break", "plot", "model"]),
                ("category for limited fixed values", ["category", "limited", "fixed"]),
                ("dates as datetime reveals bad/missing dates", ["date", "datetime", "nat", "coerce"]),
                ("numbers stored as text", ["string", "text", "object", "stored as"])],
     "model": "Data types determine what pandas can do with a column. Numbers stored as text can't be "
              "averaged and won't show up in describe(). Columns with a limited, fixed set of values, like "
              "operating_system or leave, should be category so their intent is clear and they can be "
              "encoded correctly, and ordered categories like satisfaction keep their ranking. Converting "
              "dates with pd.to_datetime(errors='coerce') makes date math possible and exposes invalid "
              "dates as NaT. In the StreamFlow demo, 8 missing signup dates only appeared after conversion. "
              "Correct types prevent silent errors in charts, statistics and models."},
]

# ---------------------------------------------------------------------------
# FLASHCARDS - key terms from the readings
# ---------------------------------------------------------------------------
FLASHCARDS = [
    ("Business Analytics (BA)", "Using data, statistical methods and predictive modeling to drive business decisions. Goes beyond BI into predictive & prescriptive."),
    ("Business Intelligence (BI)", "Focuses on historical data and reporting: 'What happened?' (dashboards, spreadsheets)."),
    ("Descriptive analytics", "What happened? Summarizes historical data (reports, dashboards, KPIs)."),
    ("Diagnostic analytics", "Why did it happen? Root causes (Week 1 slides)."),
    ("Predictive analytics", "What will happen? Statistical models / ML forecast outcomes (churn, demand, fraud)."),
    ("Prescriptive analytics", "What should we do? Recommends actions using optimization, decision rules, simulation (dynamic airline pricing)."),
    ("CRISP-DM", "Cross-Industry Standard Process for Data Mining (1996, EU project; Daimler, SPSS, NCR). 6 iterative phases: Business Understanding, Data Understanding, Data Preparation, Modeling, Evaluation, Deployment."),
    ("Supervised learning", "Trains on LABELED data (features + known target) to predict outcomes. Classification or regression."),
    ("Unsupervised learning", "No target; finds hidden patterns/groups (clustering, PCA)."),
    ("Classification", "Predicts a CATEGORY (yes/no, fraud/not). Also gives a probability. Metrics: accuracy, precision, recall, F1."),
    ("Regression", "Predicts a NUMBER (sales, price). Metrics: MSE, RMSE, MAE, R-squared."),
    ("Structured vs unstructured data", "Structured = rows/columns, predefined fields. Unstructured = text, audio, images, video (needs NLP / computer vision)."),
    ("Training vs test data", "Training data teaches the model; test data is held out to evaluate it on unseen data."),
    ("Generalization", "A model's ability to perform well on new, unseen data."),
    ("Business objective", "The measurable business outcome (reduce churn 10% in 6 months)."),
    ("Data mining goal", "The technical task that supports the objective (predict churn probability)."),
    ("Business Understanding steps", "1 Determine business objectives, 2 Assess the situation, 3 Determine data mining goals, 4 Produce project plan/charter."),
    ("RACI", "Responsible (does the work), Accountable (owns the outcome), Consulted (gives input), Informed (kept updated)."),
    ("SMART goal", "Specific, Measurable, Achievable, Relevant, Time-bound."),
    ("SWOT", "Strengths, Weaknesses, Opportunities, Threats."),
    ("Project charter", "Formal summary: purpose, goals/KPIs, scope, stakeholders, plan, analytics approach, risks. A LIVING document."),
    ("Risk & Assumption Log", "Tracks uncertainties, limitations, assumptions (bad data, access issues, skills gaps)."),
    ("Business process map", "Visual of workflow steps, people/systems, decision points, and where data is generated/captured. Swimlane diagrams show who does each step."),
    ("4 Business Understanding pitfalls", "Vague goals, misaligned stakeholders, skipping to the data too fast, ignoring constraints. Common factor: communication."),
    ("Mendelow's matrix", "Power x Interest: Manage closely (high/high), Keep satisfied (high power/low interest), Keep informed (low power/high interest), Monitor (low/low)."),
    ("Tame vs wicked problem", "Tame: well-defined, data available, known solutions, measurable (good low-hanging fruit). Wicked: many stakeholders, no single solution, unintended consequences."),
    ("Data / Information / Knowledge", "Data = raw facts. Information = processed data with context. Knowledge = insight + experience leading to action."),
    ("Nominal", "Categories with NO order (product type, country). Binary is a subset."),
    ("Ordinal", "Categories WITH order but unequal gaps (education, satisfaction, star ratings)."),
    ("Discrete", "Countable whole numbers (number of purchases)."),
    ("Continuous", "Any value in a range, with decimals (revenue, weight)."),
    ("Cross-sectional / Time series / Panel", "Snapshot at one time / one thing over time / many subjects over time."),
    ("Population vs sample", "Population = entire group. Sample = subset used for analysis."),
    ("Sampling methods", "Random (equal chance), Stratified (sample within subgroups), Systematic (every nth), Convenience (easy to get; biased)."),
    ("3 Vs of Big Data", "Volume (how much), Velocity (how fast), Variety (structured, semi-structured JSON/XML, unstructured)."),
    ("Category dtype", "For values that are LIMITED in number and FIXED over time (gender, blood type, order status). df[c].astype('category')."),
    ("EDA", "Exploratory Data Analysis: summarize & visualize data to find patterns, anomalies, quality issues. Popularized by John Tukey (1977)."),
    ("Mean vs median", "Mean is sensitive to outliers/skew; median (middle value) is robust."),
    ("IQR & outliers", "IQR = Q3 - Q1. Outlier if < Q1 - 1.5*IQR or > Q3 + 1.5*IQR."),
    ("Skewness / kurtosis", "Skew: positive = long right tail. Kurtosis: how heavy the tails are (more outliers)."),
    ("Histogram / Boxplot / Scatterplot / Heatmap", "Distribution of 1 numeric / median+IQR+outliers / relationship of 2 numerics / correlation of many."),
    ("Confirmation bias", "Favoring evidence that supports what you already believe. Seek disconfirming evidence."),
    ("PII", "Personally Identifiable Information (name, email, phone, IP; even ZIP+birthdate+gender combined). Anonymize/pseudonymize."),
    ("GDPR / HIPAA / FERPA", "EU personal data / US health information / US student records."),
    ("Data preparation tasks", "Data cleaning, data validation, feature engineering. 60-80% of analyst time."),
    ("Listwise vs pairwise deletion", "Listwise drops any row with a missing value; pairwise uses all available data per calculation."),
    ("MCAR / MAR / MNAR", "Missing Completely At Random / Missing At Random / Missing Not At Random."),
    ("Missingness indicator", "A new 0/1 column flagging that a value was missing (missingness itself can be a signal)."),
    ("Range vs logic check", "Range: value within bounds (age 0-120). Logic: consistency between fields (signup before last login)."),
    ("Referential integrity", "Foreign keys in one table must match primary keys in another."),
    ("pandera", "Python library for schema-based validation (types, value ranges, regex) of DataFrames."),
    ("Data leakage", "Using info not available at prediction time (future data); inflates performance unrealistically."),
    ("Winsorizing", "Capping extremes at chosen percentiles (1st/99th) with .quantile() + .clip()."),
    ("Joins", "Inner = matches in both; Left = all of left; Right = all of right; Outer = everything (NaN for no match)."),
    ("Log transform", "Reduces right skew; only for strictly positive values (add a small number if zeros)."),
    ("Min-Max normalization", "(x - min) / (max - min) -> 0 to 1. Sensitive to outliers. Good for distance-based models (KNN, SVM, neural nets)."),
    ("Z-score standardization", "(x - mean) / std -> mean 0, std 1. Less affected by outliers."),
    ("pd.cut vs pd.qcut", "cut = equal-width (or custom) bins; qcut = equal-frequency (quantile) bins."),
    ("One-hot vs ordinal encoding", "One-hot (pd.get_dummies) for nominal: a 0/1 column per category. Ordinal: integers that keep rank, for ordered categories."),
    ("Binary / target encoding", "Binary: categories as binary digits (fewer columns than one-hot). Target: replace category with mean target (leakage risk)."),
    ("Curse of dimensionality", "Too many features -> sparse data, meaningless distances, overfitting, multicollinearity, cost, hard to interpret."),
    ("PCA", "Unsupervised dimensionality reduction into uncorrelated principal components; 1st explains most variance. Needs scaling; less interpretable."),
    ("Feature selection methods", "Filter (statistical tests), Wrapper (test subsets, e.g. RFE), Embedded (inside training, e.g. Lasso)."),
    ("Feature engineering", "Creating/improving features with domain knowledge to boost MODEL PERFORMANCE (ratios, flags, date parts, lags)."),
]


# ===========================================================================
#                                   ENGINE
# ===========================================================================
import ast
import base64
import contextlib
import io
import json
import os
import random
import re
import sys
import time
import warnings

warnings.filterwarnings("ignore")
# joblib (inside scikit-learn) would start a subprocess to count CPU cores; the Code Lab blocks subprocesses
os.environ.setdefault("LOKY_MAX_CPU_COUNT", str(max(1, (os.cpu_count() or 2) - 1)))

LETTERS = "ABCDEFGH"

# ---------------------------------------------------------------------------
# Optional libraries: the quizzes work without them, the Code Lab needs pandas
# ---------------------------------------------------------------------------
try:
    import pandas as pd
    import numpy as np
    HAVE_PANDAS = True
except Exception:
    pd = np = None
    HAVE_PANDAS = False

plt = sns = None
if HAVE_PANDAS:
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        try:  # warm up now so matplotlib builds its font cache before the sandbox blocks file writes
            _fig = plt.figure(figsize=(1, 1))
            _fig.text(0.5, 0.5, "x")
            _fig.savefig(io.BytesIO(), format="png")
            plt.close(_fig)
        except Exception:
            pass
    except Exception:
        plt = None
    try:
        import seaborn as sns
    except Exception:
        sns = None


def library_status():
    """[(name, installed?)] for the Code Lab's libraries."""
    out = [("pandas", HAVE_PANDAS), ("matplotlib", plt is not None), ("seaborn", sns is not None)]
    try:
        import sklearn  # noqa: F401
        out.append(("scikit-learn", True))
    except Exception:
        out.append(("scikit-learn", False))
    return out


INSTALL_HINT = "pip install pandas matplotlib seaborn scikit-learn"


def load_df(name):
    return pd.read_csv(io.StringIO(DATA[name]))


# ---------------------------------------------------------------------------
# The sandbox: student code runs with restricted builtins, an import allow-list,
# no file writes / network / subprocesses (audit hook), a time limit and a
# "course datasets only" read_csv
# ---------------------------------------------------------------------------
ALLOWED_IMPORTS = {"pandas", "numpy", "matplotlib", "seaborn", "sklearn", "scipy", "math", "statistics",
                   "random", "datetime", "re", "collections", "itertools", "functools", "warnings", "string"}
TIME_LIMIT = 8.0
SANDBOX = {"on": False}
_BLOCKED_EVENTS = ("os.remove", "os.rename", "os.rmdir", "os.mkdir", "os.chmod", "os.system", "os.exec",
                   "os.spawn", "os.posix_spawn", "os.startfile", "subprocess.", "socket.", "shutil.", "ctypes.",
                   "urllib.", "webbrowser.", "winreg.", "smtplib.", "ftplib.", "http.client")


class StopRun(BaseException):
    """Raised to stop a runaway program (BaseException so `except Exception` in student code can't hide it)."""


def _ctypes_allowed():
    """scikit-learn's KMeans / GaussianMixture set their thread counts through the threadpoolctl library, which
    uses ctypes. Allow that one trusted library; ctypes stays blocked for anything the lab code itself reaches."""
    f = sys._getframe(2)
    for _ in range(80):
        if f is None:
            return False
        name = f.f_code.co_filename
        if name in ("<lab>", "<setup>"):
            return False
        if name.replace("\\", "/").endswith("/threadpoolctl.py"):
            return True
        f = f.f_back
    return False


def _audit(event, args):
    if not SANDBOX["on"]:
        return
    if event == "open":
        mode = args[1] if len(args) > 1 and isinstance(args[1], str) else "r"
        if any(c in mode for c in "wax+"):
            raise PermissionError("writing files is disabled in this trainer")
    elif event.startswith(_BLOCKED_EVENTS):
        if event.startswith("ctypes.") and _ctypes_allowed():
            return
        raise PermissionError(f"{event.split('.')[0]} is disabled in this trainer")


try:
    sys.addaudithook(_audit)
except Exception:
    pass

_REAL_IMPORT = __import__


def _safe_import(name, globals=None, locals=None, fromlist=(), level=0):
    root = name.split(".")[0]
    if level == 0 and root in ALLOWED_IMPORTS:
        return _REAL_IMPORT(name, globals, locals, fromlist, level)
    raise ImportError(f"'{root}' can't be imported here (allowed: pandas, numpy, matplotlib, seaborn, sklearn, math, ...)")


def _blocked(what):
    def blocked(*a, **k):
        raise PermissionError(f"{what}() is disabled in this trainer")
    return blocked


def sandbox_builtins():
    import builtins
    b = dict(vars(builtins))
    b["__import__"] = _safe_import
    for name in ("open", "exec", "eval", "compile", "breakpoint", "input", "help", "exit", "quit"):
        b[name] = _blocked(name)
    return b


class _PandasProxy:
    """Acts like pandas, but read_csv() only knows the course datasets (embedded samples, works offline)."""
    _map = {"megatelco": "megatelco", "rent": "rent", "spotif": "spotifool", "fintrust": "fintrust",
            "streamflow": "streamflow"}

    def __getattr__(self, name):
        return getattr(pd, name)

    def read_csv(self, path, *a, **k):
        p = str(path).lower()
        for frag, ds in self._map.items():
            if frag in p:
                return load_df(ds)
        raise FileNotFoundError("This trainer only has the course datasets offline: megatelco, rent, spotifool, "
                                "fintrust, streamflow. Use df (already loaded) or a lab URL.")

    def read_excel(self, *a, **k):
        raise PermissionError("reading other files is disabled in this trainer")


BASE_NAMES = {"pd", "np", "plt", "sns"}


def make_namespace():
    return {"__builtins__": sandbox_builtins(), "pd": _PandasProxy(), "np": np, "plt": plt, "sns": sns}


def fmt_value(v, max_rows=30):
    if HAVE_PANDAS and isinstance(v, (pd.DataFrame, pd.Series)):
        with pd.option_context("display.max_rows", max_rows, "display.max_columns", 12,
                               "display.width", 130, "display.max_colwidth", 24):
            return v.to_string() if len(v) <= max_rows else repr(v)
    return repr(v)


# ---------------------------------------------------------------------------
# Plain-English notes for the pandas pieces on each line
# ---------------------------------------------------------------------------
GLOSSARY = [
    (r"read_csv", "pd.read_csv(path) loads a comma-separated file (or URL) into a DataFrame."),
    (r"\.head\(", ".head(n) shows the first n rows (default 5). Nothing changes."),
    (r"\.info\(", ".info() lists columns, non-null counts and dtypes. Use it to spot missing data and wrong types."),
    (r"\.describe\(", ".describe() gives count/mean/std/min/quartiles/max for numeric columns."),
    (r"\.shape", ".shape is (rows, columns). It's an attribute, so there are no parentheses."),
    (r"\.dtypes?", ".dtypes shows the data type of every column."),
    (r"isnull\(\)|isna\(\)", ".isnull() is True where a value is missing. Add .sum() to count per column."),
    (r"\.sum\(", ".sum() adds values. On True/False it COUNTS the Trues."),
    (r"\.mean\(", ".mean() is the average. On True/False it gives the share that is True."),
    (r"\.median\(", ".median() is the middle value (robust to outliers)."),
    (r"fillna", ".fillna(value) replaces ONLY the missing cells with value."),
    (r"dropna\(subset", ".dropna(subset=[cols]) drops rows that are missing in THOSE columns."),
    (r"dropna\((?!subset)", ".dropna() drops rows missing ANY value (listwise deletion)."),
    (r"astype\('category'\)|astype\(\"category\"\)", ".astype('category') stores a column as a fixed set of categories."),
    (r"astype\(int\)", ".astype(int) converts to whole numbers (True/False become 1/0)."),
    (r"astype\('str'\)|astype\(str\)", ".astype('str') converts values to text."),
    (r"pd\.Categorical", "pd.Categorical(col, categories=[...], ordered=True) makes an ordered category. Values NOT in the list become NaN!"),
    (r"value_counts", ".value_counts() counts how many times each unique value appears."),
    (r"duplicated\(", ".duplicated() is True for rows that repeat an EARLIER row exactly."),
    (r"drop_duplicates", ".drop_duplicates() removes repeated rows (keeps the first by default)."),
    (r"df\[df\[|df\[\(|\w\[\(", "df[condition] keeps only the ROWS where the condition is True."),
    (r" & ", "&  means AND (both conditions). Wrap each condition in parentheses."),
    (r" \| ", "|  means OR (either condition)."),
    (r"\.loc\[", ".loc[rows, columns] selects or assigns by label. On the left of = it updates the original DataFrame."),
    (r"quantile", ".quantile(q) returns the value below which q of the data falls (0.25 = Q1, 0.75 = Q3)."),
    (r"\.clip\(", ".clip(lower, upper) caps values outside the range at the limits (winsorizing)."),
    (r"groupby", ".groupby(col) splits rows into groups so you can aggregate each one (mean, max, count)."),
    (r"sort_values", ".sort_values(col, ascending=...) sorts rows. A list of columns sorts by the first, then the next."),
    (r"\.corr\(", ".corr() is the correlation matrix (-1 to 1) between numeric columns."),
    (r"\.map\(", ".map({old: new}) replaces values using a dictionary. Values NOT in the dict become NaN!"),
    (r"\.apply\(", ".apply(func) runs a function on every value/row."),
    (r"pd\.qcut", "pd.qcut(col, q) makes equal-FREQUENCY bins (about the same count in each)."),
    (r"pd\.cut", "pd.cut(col, bins) makes equal-WIDTH (or custom) bins."),
    (r"get_dummies", "pd.get_dummies(df, columns=[...]) one-hot encodes: one 0/1 column per category; the original column is removed."),
    (r"MinMaxScaler", "MinMaxScaler rescales each column to 0-1: (x - min) / (max - min)."),
    (r"fit_transform", ".fit_transform() learns min/max (fit) and applies them (transform). Returns a NumPy array."),
    (r"\.str\.", ".str.* applies text methods (lower, strip, replace) to every value/name."),
    (r"\.columns", "df.columns holds the column NAMES."),
    (r"\.copy\(", ".copy() makes an independent copy so later changes don't affect the original."),
    (r"to_datetime", "pd.to_datetime(..., errors='coerce') parses dates; anything invalid becomes NaT (missing)."),
    (r"interpolate", ".interpolate() fills gaps by drawing a line between known neighboring values."),
    (r"add_categories", ".cat.add_categories('X') allows a new category value before you can use it (e.g. in fillna)."),
    (r"np\.log", "np.log / np.log1p compress large values (log1p = log(1 + x), safe for zeros)."),
    (r"np\.nan", "np.nan is the 'missing value' marker."),
    (r"\.skew\(", ".skew() > 0 means a long right tail; < 0 a long left tail."),
    (r"merge\(", "pd.merge(left, right, on=key, how=...) joins tables: inner/left/right/outer."),
    (r"plt\.hist", "plt.hist(col, bins=n) is a histogram: the distribution of one numeric variable."),
    (r"scatterplot|\.scatter\(", "A scatterplot shows the relationship between two numeric variables."),
    (r"barplot|kind='bar'", "A bar chart compares values or counts across categories."),
    (r"boxplot", "A boxplot shows median, IQR (box), whiskers and outliers (dots)."),
    (r"heatmap", "sns.heatmap shows a matrix as colors; annot=True writes the numbers in."),
    (r"plt\.show|plt\.title|xlabel|ylabel", "plt.title/xlabel/ylabel label the chart; plt.show() displays it."),
    (r"\.filter\(like", ".filter(like='x') selects the columns whose names contain 'x'."),
    (r"type\(", "type(x).__name__ shows what kind of object x is (Series vs DataFrame)."),
    (r"df\[\[", "df[[...]] (double brackets, a LIST of names) returns a DataFrame."),
    (r"\.between\(", ".between(a, b) is True when a <= value <= b (a range check)."),
    (r"\.cat\.categories", ".cat.categories lists the allowed categories (in order)."),
    (r"\.rename\(", ".rename(columns={old: new}) renames columns."),
    (r"\.round\(", ".round() rounds numbers."),
    (r"len\(", "len(df) is the number of rows."),
]


def notes_for(stmt):
    seen, out = set(), []
    for pat, note in GLOSSARY:
        if re.search(pat, stmt) and note not in seen:
            seen.add(note)
            out.append(note)
    return out[:4]


# ---------------------------------------------------------------------------
# Code Lab engine: run one top-level statement at a time and record what changed
# ---------------------------------------------------------------------------
def snapshot(ns):
    snap = {}
    for k, v in ns.items():
        if k.startswith("_") or k in BASE_NAMES:
            continue
        if isinstance(v, pd.DataFrame):
            snap[k] = ("df", v.copy())
        elif isinstance(v, pd.Series):
            snap[k] = ("series", v.copy())
        elif isinstance(v, (int, float, str, bool, tuple, list, dict, np.generic)):
            snap[k] = ("val", repr(v)[:90])
        elif isinstance(v, np.ndarray):
            snap[k] = ("val", f"NumPy array, shape {v.shape}")
        elif isinstance(v, type(os)):
            continue
        else:
            snap[k] = ("val", f"<{type(v).__name__}>")
    return snap


def _changed_cells(a, b):
    a, b = a.astype(object), b.astype(object)
    both_nan = a.isnull() & b.isnull()
    try:
        return ~((a == b) | both_nan)
    except Exception:
        return pd.Series(False, index=a.index)


def _v(x):
    """Short, friendly display of one cell value."""
    try:
        if x is None or (not isinstance(x, str) and pd.isna(x)):
            return "NaN"
    except Exception:
        pass
    if hasattr(x, "item"):
        try:
            x = x.item()
        except Exception:
            pass
    if isinstance(x, float):
        return f"{x:,.2f}".rstrip("0").rstrip(".") if abs(x) < 1e15 else repr(x)
    return repr(x)


def describe_frame_change(name, a, b):
    out = []
    if a.shape != b.shape:
        out.append(f"{name}: shape {a.shape} -> {b.shape}")
    gone = [i for i in a.index if i not in b.index]
    if gone and len(b) < len(a):
        out.append(f"   rows removed: {len(gone)}  (row labels {', '.join(map(str, gone[:8]))}{'...' if len(gone) > 8 else ''})")
    if len(a.columns) == len(b.columns) and list(a.columns) != list(b.columns):
        pairs = [(x, y) for x, y in zip(a.columns, b.columns) if x != y]
        out.append(f"{name}: {len(pairs)} column(s) RENAMED, e.g. " + ", ".join(f"{x!r} -> {y!r}" for x, y in pairs[:3]))
        return out
    added = [c for c in b.columns if c not in a.columns]
    removed = [c for c in a.columns if c not in b.columns]
    if added:
        out.append(f"   new columns: {', '.join(map(str, added))}")
    if removed:
        out.append(f"   removed columns: {', '.join(map(str, removed))}")
    common = [c for c in b.columns if c in a.columns]
    idx = [i for i in b.index if i in a.index]
    for c in common:
        da, db = a[c].dtype, b[c].dtype
        if str(da) != str(db):
            out.append(f"   {c}: dtype {da} -> {db}")
        na, nb = int(a[c].isnull().sum()), int(b[c].isnull().sum())
        if na != nb:
            out.append(f"   {c}: missing values {na} -> {nb}")
        if idx:
            try:
                ch = _changed_cells(a.loc[idx, c], b.loc[idx, c])
                n = int(ch.sum())
            except Exception:
                n = 0
            if n:
                ex = [f"row {i}: {_v(a.at[i, c])} -> {_v(b.at[i, c])}" for i in list(ch[ch].index[:3])]
                out.append(f"   {c}: {n} value(s) changed, e.g. " + "; ".join(ex))
    return out


def describe_series_change(name, a, b):
    out = []
    if len(a) != len(b):
        out.append(f"{name}: length {len(a)} -> {len(b)}")
    if str(a.dtype) != str(b.dtype):
        out.append(f"{name}: dtype {a.dtype} -> {b.dtype}")
    if len(a) == len(b) and a.index.equals(b.index):
        n = int(_changed_cells(a, b).sum())
        if n:
            out.append(f"{name}: {n} value(s) changed")
    return out


def diff_snapshots(before, after):
    out = []
    for k, (kind, v) in after.items():
        if k not in before:
            if kind == "df":
                out.append(f"{k} created: DataFrame {v.shape[0]} rows x {v.shape[1]} cols")
            elif kind == "series":
                out.append(f"{k} created: Series of {len(v)} values (dtype {v.dtype})")
            else:
                out.append(f"{k} = {v}")
            continue
        bk, bv = before[k]
        if kind == "df" and bk == "df":
            out += describe_frame_change(k, bv, v)
        elif kind == "series" and bk == "series":
            out += describe_series_change(k, bv, v)
        elif kind == "val" and bk == "val":
            if bv != v:
                out.append(f"{k}: {bv} -> {v}")
        elif kind != bk:
            out.append(f"{k} is now a {'DataFrame' if kind == 'df' else 'Series' if kind == 'series' else 'value'}")
    return out


def frame_info(df):
    """One row per column: (name, dtype, non-null, missing, unique)."""
    rows = []
    for c in df.columns:
        s = df[c]
        try:
            uniq = int(s.nunique(dropna=True))
        except Exception:
            uniq = -1
        rows.append((str(c), str(s.dtype), int(s.notnull().sum()), int(s.isnull().sum()), uniq))
    return rows


def render_figures(tag):
    """-> list of {'png': bytes, 'caption': str}. Pictures stay in memory (nothing is written to disk)."""
    if plt is None or not plt.get_fignums():
        return []
    out = []
    for num in plt.get_fignums():
        fig = plt.figure(num)
        bits = []
        for ax in fig.axes:
            if ax.get_title():
                bits.append(f"title '{ax.get_title()}'")
            if ax.get_xlabel():
                bits.append(f"x = {ax.get_xlabel()}")
            if ax.get_ylabel():
                bits.append(f"y = {ax.get_ylabel()}")
            if ax.patches:
                bits.append(f"{len(ax.patches)} bars/boxes")
            pts = sum(len(c.get_offsets()) for c in ax.collections if hasattr(c, "get_offsets"))
            if pts:
                bits.append(f"{pts} points")
        try:
            buf = io.BytesIO()
            fig.savefig(buf, format="png", dpi=80, bbox_inches="tight")
            out.append({"png": buf.getvalue(), "caption": "Chart: " + (", ".join(bits) if bits else "created")})
        except Exception:
            out.append({"png": None, "caption": "Chart: " + (", ".join(bits) if bits else "created")})
    plt.close("all")
    return out


_BIG_NUMBER = re.compile(r"(?<![\w.])\d{8,}(?![\w.])")


def _trace_factory(deadline):
    def tracer(frame, event, arg):
        if frame.f_code.co_filename != "<lab>":
            return None
        if time.monotonic() > deadline[0]:
            raise StopRun(f"stopped after {TIME_LIMIT:g} seconds (infinite loop?)")
        return tracer
    return tracer


def preload_libraries(text):
    """Import heavy libraries OUTSIDE the sandbox (their own start-up code touches blocked things like ctypes)."""
    if "sklearn" in text:
        for mod in ("sklearn.preprocessing", "sklearn.decomposition", "sklearn.model_selection", "sklearn.metrics",
                    "sklearn.cluster", "sklearn.mixture", "sklearn.tree", "sklearn.ensemble", "sklearn.linear_model",
                    "sklearn.neighbors", "sklearn.naive_bayes", "sklearn.svm", "sklearn.neural_network",
                    "sklearn.feature_extraction.text"):
            if mod.split(".")[1] in text:
                try:
                    __import__(mod)
                except Exception:
                    pass


def run_steps(src, data=None, setup=None, tag="lab"):
    """Execute code one top-level statement at a time. -> (steps, namespace, setup_error)"""
    preload_libraries(src + (setup or ""))
    ns = make_namespace()
    if data:
        ns["df"] = load_df(data)
    if _BIG_NUMBER.search(src):
        return [], ns, "Numbers with 8+ digits aren't allowed here (it protects your computer from huge allocations)."
    SANDBOX["on"] = True
    try:
        if setup:
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    exec(compile(setup, "<setup>", "exec"), ns)
            except Exception as e:
                return [], ns, f"setup failed: {type(e).__name__}: {e}"
        try:
            tree = ast.parse(src)
        except SyntaxError as e:
            return [], ns, f"SyntaxError: {e.msg} (line {e.lineno})"
        lines = src.split("\n")
        steps = []
        deadline = [0.0]
        tracer = _trace_factory(deadline)
        for n_i, node in enumerate(tree.body):
            stmt_src = "\n".join(lines[node.lineno - 1: node.end_lineno])
            before = snapshot(ns)
            buf = io.StringIO()
            result_obj, result_text, error = None, None, None
            deadline[0] = time.monotonic() + TIME_LIMIT
            old = sys.gettrace()
            try:
                with contextlib.redirect_stdout(buf):
                    sys.settrace(tracer)
                    try:
                        if isinstance(node, ast.Expr):
                            val = eval(compile(ast.Expression(node.value), "<lab>", "eval"), ns)
                            if val is not None and "Axes" not in type(val).__name__ and "plt." not in stmt_src:
                                result_obj, result_text = val, fmt_value(val)
                        else:
                            exec(compile(ast.Module([node], type_ignores=[]), "<lab>", "exec"), ns)
                    finally:
                        sys.settrace(old)
            except StopRun as e:
                error = str(e)
            except ModuleNotFoundError as e:
                error = f"{e} -- install it with: pip install {e.name}"
            except Exception as e:
                error = f"{type(e).__name__}: {e}"
            after = snapshot(ns)
            last = n_i == len(tree.body) - 1
            show_charts = ".show(" in stmt_src or last or bool(error)
            steps.append({
                "lines": (node.lineno, node.end_lineno), "src": stmt_src, "printed": buf.getvalue(),
                "result": result_text,
                "result_df": result_obj if (HAVE_PANDAS and isinstance(result_obj, (pd.DataFrame, pd.Series))) else None,
                "error": error, "changes": diff_snapshots(before, after),
                "charts": render_figures(f"{tag}_{len(steps) + 1}") if show_charts else [],
                "drawing": bool(plt is not None and plt.get_fignums()) and not show_charts,
                "notes": notes_for(stmt_src), "snap": after, "before": before})
            if error:
                break
    finally:
        SANDBOX["on"] = False
    return steps, ns, None


def focus_frame(step):
    """The DataFrame the Code Lab should show for a step: the one this step changed, else 'df', else any."""
    snap, before = step["snap"], step["before"]
    frames = [k for k, (kind, _) in snap.items() if kind == "df"]
    if not frames:
        return None
    for k in frames:  # one that changed
        if k not in before or before[k][0] != "df" or not (before[k][1].shape == snap[k][1].shape and
                                                           list(before[k][1].columns) == list(snap[k][1].columns) and
                                                           before[k][1].equals(snap[k][1])):
            return k
    return "df" if "df" in frames else frames[0]


def narrate_steps(steps):
    """The run as plain-English sentences."""
    out = []
    for i, s in enumerate(steps, 1):
        first = s["src"].strip().split("\n")[0]
        bits = []
        if s["changes"]:
            bits.append("; ".join(c.strip() for c in s["changes"][:3]))
        if s["printed"].strip():
            bits.append("prints " + repr(s["printed"].strip().split("\n")[0][:60]))
        if s["result"] is not None and not bits:
            bits.append("shows a result (nothing changes)")
        if s["charts"] or s["drawing"]:
            bits.append("draws a chart")
        if s["error"]:
            bits.append("ERROR: " + s["error"])
        if not bits:
            bits.append("only LOOKS at the data (nothing changes)")
        out.append(f"{i}.  {first}   ->   " + "  |  ".join(bits))
    return out


_quick_cache = {}


def quick_run(q):
    """Run a question's code and summarize. -> dict(text, frames=[DataFrame/Series], charts=[...], steps) or None"""
    if not (HAVE_PANDAS and q["code"]):
        return None
    key = (q["code"], q["data"], q["setup"])  # the questions of one case study share their code: run it once
    if key in _quick_cache:
        return _quick_cache[key]
    steps, _, err = run_steps(q["code"], q["data"], q["setup"], tag=q["id"])
    parts, frames, charts = [], [], []
    if err:
        parts.append(err)
    for s in steps:
        if s["printed"].strip():
            parts.append(s["printed"].rstrip())
        if s["result"] is not None and s["result_df"] is None:
            parts.append(s["result"])
        if s["result_df"] is not None:
            frames.append(s["result_df"])
        charts += s["charts"]
        if s["error"]:
            parts.append("ERROR: " + s["error"])
    res = {"text": "\n".join(parts), "frames": frames[-2:], "charts": charts, "steps": steps}
    _quick_cache[key] = res
    return res


# ---------------------------------------------------------------------------
# Progress tracking (the one file this trainer writes: your accuracy per question)
# ---------------------------------------------------------------------------
PROGRESS_FILE = os.path.join(os.path.expanduser("~"), ".is4487_trainer_progress.json")


def load_progress():
    try:
        with open(PROGRESS_FILE) as f:
            data = json.load(f)
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def save_progress(p):
    try:
        with open(PROGRESS_FILE, "w") as f:
            json.dump(p, f)
        return True
    except Exception:
        return False


PROGRESS = load_progress()


def record(qid, correct):
    r = PROGRESS.setdefault(qid, {"right": 0, "tries": 0, "last": None})
    r["tries"] += 1
    r["right"] += int(correct)
    r["last"] = bool(correct)
    save_progress(PROGRESS)


def known_cards():
    """Known flashcards of the exam that is open (the Midterm and the Final keep separate lists)."""
    key = EXAM["cards_key"]
    return set(PROGRESS.get(key, []) if isinstance(PROGRESS.get(key), list) else [])


def set_card_known(term, known):
    cards = known_cards()
    (cards.add if known else cards.discard)(term)
    PROGRESS[EXAM["cards_key"]] = sorted(cards)
    save_progress(PROGRESS)


# ---------------------------------------------------------------------------
# Skills (for weak-spot drills) and flashcard matching
# ---------------------------------------------------------------------------
SKILLS = {
    "eda": "EDA, charts & statistics",
    "missing": "Missing values & duplicates",
    "outliers": "Outliers & validation",
    "types": "Data types & structures",
    "transform": "Encoding, scaling & joins",
    "models": "Analytics types & models",
    "business": "Business understanding",
    "ethics": "Ethics, bias & leakage",
    "pandas": "Reading pandas code",
}
SKILL_SHORT = {"eda": "EDA & charts", "missing": "Missing values", "outliers": "Outliers & validation",
               "types": "Data types", "transform": "Encode / scale / join", "models": "Analytics & models",
               "business": "Business understanding", "ethics": "Ethics & leakage", "pandas": "Reading pandas"}
_SKILL_PATTERNS = [
    ("eda", r"histogram|boxplot|box plot|scatter|heatmap|\beda\b|exploratory|describe\(|\.corr\(|correlat|skew|descriptive stat|mean vs|median|iqr"),
    ("missing", r"missing|fillna|dropna|isnull|duplicate|impute|imputation|listwise|nan\b"),
    ("outliers", r"outlier|winsor|clip\(|validation|range check|logic check|referential|iqr"),
    ("types", r"dtype|astype|category|nominal|ordinal|discrete|continuous|binary|categorical|numerical|data type|to_datetime|structured|sampling|population|knowledge|identifier"),
    ("transform", r"one-hot|get_dummies|encod|scal|normaliz|standardiz|z-score|qcut|pd\.cut|merge|join|log transform|pca|dimension|feature|preparation"),
    ("models", r"supervised|unsupervised|classification|regression|clustering|predictive|prescriptive|descriptive analytics|diagnostic|target variable|generaliz|predictor|machine learning|scikit"),
    ("business", r"objective|raci|smart|swot|charter|stakeholder|kpi|business understanding|crisp|mendelow|pitfall|tame|wicked|problem statement"),
    ("ethics", r"bias|ethic|leakage|gdpr|hipaa|ferpa|privacy|confirmation|fairness|pii"),
]


def skills_of(q):
    text = " ".join([q["prompt"], " ".join(q["choices"]), q["why"], q["source"], q["code"] or ""]).lower()
    found = [k for k, pat in _SKILL_PATTERNS if re.search(pat, text)]
    if q["code"] and "pandas" not in found:
        found.append("pandas")
    return found[:4]


for _q in BANK:
    _q["skills"] = skills_of(_q)


# ---------------------------------------------------------------------------
# Who wrote each question. MIDTERM: only the Canvas practice exam (PM1-PM22, Q21 is the essay E1) and the
# review-page samples (RP1-RP5) are your professor's. FINAL: only the Canvas practice final (FP1-FP15, Q11 is
# the short answer FE1) and the review-page sample (FR1). Everything else is practice material written for this trainer.
# ---------------------------------------------------------------------------
PROF_GROUPS = ("Practice Midterm", "Review Page", "Practice Final", "Final Review Page")
PROF_ESSAYS = ("E1", "FE1")
CODE_ADDED_FOR_LAB = ("PM3", "PM7", "PM8", "RP2", "RP4", "RP5", "FP8", "FP9")
ORIGIN_EXTRA = {
    "FP10": " The DataFrame code is the one in the question; the hidden last line (the statement that works) was "
            "added so the Code Lab can run it.",
    "FP12": " The code and its output are the ones shown on the practice exam.",
    "FP13": " The code and its output are the ones shown on the practice exam.",
    "FP14": " The code and its output are the ones shown on the practice exam.",
    "FP15": " The code and its output are the ones shown on the practice exam.",
    "FR1": " The leave_flag column is built from the Megatelco sample (added for this trainer) so the code can run.",
}


def origin_of(item):
    """'prof' = your professor's question, 'extra' = practice question written for this trainer. Works for questions and essay items."""
    if item.get("kind") == "essay":
        return "prof" if item["id"] in PROF_ESSAYS else "extra"
    return "prof" if item["group"] in PROF_GROUPS else "extra"


def origin_chip(item):
    return "PROFESSOR'S QUESTION" if origin_of(item) == "prof" else "PRACTICE QUESTION"


def origin_note(item):
    if origin_of(item) == "extra":
        return ("A practice question on the same ideas, in the style of your professor's questions. "
                "It is not an actual exam question.")
    if item.get("kind") == "essay":
        if item["id"] == "FE1":
            return ("From your professor's Canvas practice final (Q11). Canvas showed no answer key, so the key points "
                    "and the model answer were worked out from the course material.")
        return "From your professor's Canvas practice exam (Q21)."
    if item["group"] in ("Review Page", "Final Review Page"):
        note = "From your professor's review page. The wording follows his closely."
    elif item["group"] == "Practice Final":
        note = ("From your professor's Canvas practice final, in his wording. Canvas never showed the answer key, so "
                "the answer was worked out from the course material.")
    else:
        note = ("From your professor's Canvas practice exam. Canvas never showed the answer key, so the answer was "
                "worked out from the readings. Some choices may be shortened from the Canvas wording.")
    if item["id"] in CODE_ADDED_FOR_LAB:
        note += " The code shown was added so the Code Lab can run it."
    return note + ORIGIN_EXTRA.get(item["id"], "")


PROF_QUESTIONS = [_q for _q in BANK if origin_of(_q) == "prof"]

_FLASH_EXTRA = {"RACI": ["raci"], "SMART goal": ["smart"], "SWOT": ["swot"], "PCA": ["pca", "principal component"],
                "EDA": ["eda", "exploratory data analysis"], "IQR & outliers": ["iqr", "outlier"],
                "CRISP-DM": ["crisp"], "PII": ["pii"], "Winsorizing": ["winsor", "clip("],
                "Data leakage": ["leakage"], "Joins": ["join", "merge("],
                "One-hot vs ordinal encoding": ["one-hot", "get_dummies", "ordinal encoding"],
                "pd.cut vs pd.qcut": ["qcut", "pd.cut"], "Category dtype": ["category"],
                "Mendelow's matrix": ["mendelow", "stakeholder matrix"],
                "Tame vs wicked problem": ["tame", "wicked"]}


_FLASH_EXTRA["Population vs sample"] = ["population"]
_FLASH_EXTRA.update({"Z-score standardization": ["z-score", "z score"], "Min-Max normalization": ["min-max", "minmax"],
                     "Log transform": ["log transform", "log1p", "np.log"], "Listwise vs pairwise deletion": ["listwise"],
                     "Missingness indicator": ["missingness"], "Curse of dimensionality": ["dimensionality"],
                     "Training vs test data": ["test data", "training data", "train/test"],
                     "Feature engineering": ["feature engineering"], "Confirmation bias": ["confirmation bias"],
                     "Referential integrity": ["referential"], "Range vs logic check": ["range check", "logic check"],
                     "Business process map": ["process mapping", "process map"],
                     "Risk & Assumption Log": ["assumption log"], "Project charter": ["charter"]})
_GENERIC_WORDS = {"data", "information", "sample", "population"}  # too common to prove a card is relevant


def _flash_keys(term):
    base = [k.strip().lower() for k in re.split(r" / | vs |\(|\)|&", term)
            if len(k.strip()) >= 4 and k.strip().lower() not in _GENERIC_WORDS]
    return base, _FLASH_EXTRA.get(term, [])


FLASH_KEYS = {t: _flash_keys(t) for t, _ in FLASHCARDS}


def related_flashcards(q, limit=3):
    """Flashcards worth reviewing for this question. A card with several key words needs 2 of them to show up."""
    text = " ".join([q["prompt"], " ".join(q["answer"]), q["why"], q["code"] or ""]).lower()
    scored = []
    for term, defn in FLASHCARDS:
        base, extra = FLASH_KEYS[term]
        hits = [k for k in base if k in text]
        hits_extra = [k for k in extra if k in text]
        need = 2 if len(base) >= 2 else 1
        if len(hits) >= need or hits_extra:
            scored.append((sum(len(h) for h in hits + hits_extra), term, defn))
    scored.sort(reverse=True)
    return [(t, d) for _, t, d in scored[:limit]]


# ---------------------------------------------------------------------------
# Why-your-answer-is-wrong notes (hand-written for the questions people trip on)
# ---------------------------------------------------------------------------
TRAPS = {
    "PM3": {"Box Plot": "A box plot shows median, spread and outliers, but it hides the SHAPE (peaks, skew). 'Distribution' means shape, which is what a histogram shows.",
            "Scatter Plot": "A scatter plot needs TWO numeric variables. Downloads alone is one variable.",
            "Line Chart": "Line charts show change over time (a trend), not how values are spread out."},
    "PM8": {"Histogram": "A histogram shows ONE variable's distribution. The question asks about the relationship between TWO variables.",
            "Bar Chart": "Bar charts compare categories. Energy and danceability are both numeric measurements.",
            "Pie Chart": "Pie charts show parts of a whole for categories, never a relationship between two numeric variables."},
    "PM9": {"Record Labels, because they control the content but are not directly interested in feature updates.": "The music IS the product, so labels have high power AND high interest: manage closely, not keep satisfied.",
            "Premium Subscribers, because they demand better features.": "Premium subscribers have high interest (they use the features) but lower power than regulators or labels: keep informed / manage closely.",
            "Freemium Users, because they use the service the most.": "Using the service a lot means HIGH interest, and individual free users have LOW power: keep informed."},
    "PM12": {"Predictive Analytics": "Predictive would FORECAST next winter's flu or ER spikes. This hospital is summarizing five years of history, which is descriptive.",
             "Prescriptive Analytics": "Prescriptive recommends what to DO (for example, how to staff). The scenario only identifies past patterns."},
    "PM13": {"Age - Numerical, Credit Score - Categorical, Approval - Categorical, ZIP - Numerical": "Credit score (300-850) is a measured number, so it is numerical. A true/false ZIP flag is not numerical either.",
             "Age - Categorical, Credit Score - Categorical, Approval - Numerical, ZIP - Numerical": "Age is a measured quantity (numerical) and Approved/Denied is a label (categorical), so almost everything here is flipped.",
             "Age - Categorical, Credit Score - Numerical, Approval - Numerical, ZIP - Categorical": "Age is numerical (you can subtract ages meaningfully) and Approved/Denied is categorical."},
    "PM14": {"Income Level - Target Variable, Categorical": "Income level is an input (feature). The company is trying to predict the Rental Decision.",
             "Previous Rentals - Target Variable, Numerical": "Previous rentals is a predictor. The thing being predicted is 'will the customer rent?' (Yes/No).",
             "Customer Age - Target Variable, Numerical": "Age is a predictor. The target is the outcome the company wants to predict: the Rental Decision."},
    "PM15": {"Assess the situation, analyzing internal and external constraints, available data, and stakeholder concerns.": "That is step 2. The challenges are bait, but the question asks for the FIRST step: determine business objectives.",
             "Determine analytical goals, such as reducing false positives in fraud detection models.": "Analytical (data mining) goals are step 3. They only make sense after the business objective is clear.",
             "Produce the project plan, ensuring timelines align with compliance and risk management expectations.": "The project plan is the LAST step (step 4)."},
    "PM16": {"Project B - Climate Change Policy, because long-term sustainability is more important than short-term gains.": "Climate policy is a WICKED problem (many stakeholders, no single solution, slow results). Low-hanging fruit means a quick, well-defined win.",
             "Both projects should be prioritized equally, to balance short-term and long-term goals.": "The question asks which is low-hanging fruit. Only the tame, structured problem (traffic) is."},
    "PM17": {"Chatbot Deflection Rate - inquiries resolved without a human.": "This one is relevant, but so are the others: the goal has a cost half AND a satisfaction half. The best answer covers all of it.",
             "Customer Satisfaction Score (CSAT) - satisfaction after chatbot interactions.": "CSAT covers the 'keep satisfaction high' half. Deflection rate and handling time cover the cost half, so 'All of the above' is more complete."},
    "PM22": {'In a new dataframe called "df_new", include one column for product_price containing values less than 5000': "df[condition] keeps ROWS (with all columns), not a single column. And the condition is <= 5000, not < 5000.",
             'In the "df" dataframe, delete the price if less than 5000': "The original df is untouched: the result is assigned to a NEW dataframe, df_new. Also nothing is deleted from df."},
    "RP1": {"operating_system": "Android vs IOS could plausibly relate to churn (different handsets and plans).",
            "handset_price": "Handset price describes the customer's phone and could relate to loyalty.",
            "data_overage_mb": "Going over the data allowance is a classic reason customers leave.",
            "reported usage level": "How heavily someone uses the service is a natural churn predictor."},
    "RP3": {"Modeling": "Modeling is phase 4 of CRISP-DM.", "Deployment": "Deployment is phase 6 of CRISP-DM.",
            "Data Understanding": "Data Understanding is phase 2.", "Business Understanding": "Business Understanding is phase 1."},
    "RP4": {"df['product'] == str(df['product'])": "== COMPARES; it never changes the column.",
            "df['product'] == str(df.product)": "== COMPARES; it never changes the column.",
            "df['product'] = to_str(df['product'])": "There is no function called to_str in pandas.",
            "df['product'] = df['product'].string_convert": "There is no .string_convert in pandas. The method is .astype()."},
    "W1-6": {"Predictive": "Predictive would FORECAST demand. Reviewing past sales numbers is describing what happened.",
             "Prescriptive": "Prescriptive recommends actions. Walmart's pre-positioning of trucks came after the prediction."},
    "W3-1": {"Reduce customer churn by 10% within the next six months": "That is a business objective: a measurable business OUTCOME.",
             "Increase on-time deliveries from 82% to 95% by June": "That is a business objective (an outcome with a target).",
             "Preserve $1M in annual revenue by the end of the year": "Dollars preserved is a business outcome, not a technical modeling task."},
    "W4-2": {"Nominal": "Nominal categories have NO order, but 1-star to 5-star clearly does.",
             "Discrete numeric": "Discrete numbers are COUNTS (3 visitors). A star rating is an ordered category whose gaps aren't measurable.",
             "Continuous numeric": "Star ratings are whole levels, and the gaps between levels aren't measurable."},
    "W4-3": {"Continuous": "You can't have 2.5 visitors; counts are whole numbers (discrete).",
             "Ordinal": "Ordinal is for ordered CATEGORIES (low/medium/high). A visitor count is a real number you can count."},
    "W5-2": {"Mean": "The mean is dragged toward extreme values like billionaires.",
             "Standard deviation": "That measures spread, not central tendency, and it is very sensitive to outliers.",
             "Range": "Range is just max - min: it is entirely determined by the extremes."},
    "W5-3": {"40": "40 is Q3 itself. The fence is Q3 + 1.5 x IQR.",
             "50": "50 would be Q3 + 0.5 x IQR. Multiply the IQR (20) by 1.5 first: 30.",
             "60": "60 is Q3 + 1 x IQR (40 + 20). The rule uses 1.5 x IQR, which is 30."},
    "W6-3": {"The mean": "Outliers drag the mean around, so it would fill in a distorted value. The median ignores them.",
             "The maximum": "Filling with the largest value would invent extreme data.",
             "Always drop the column": "Dropping a whole column throws away every other value in it."},
    "W6-4": {"the median of the column": "Median is the right choice when missing means 'unknown'. Here a blank leftover means the customer had NO leftover data, so 0 is the real value.",
             "the mean of the column": "The mean would invent leftover data that never existed.",
             "the string 'unknown' as a label": "That would turn a numeric column into text and break every calculation."},
    "W6-7": {"range check": "A range check tests ONE value against bounds (age 0-120). This rule compares TWO fields with each other.",
             "uniqueness constraint": "Uniqueness is about duplicate IDs, not about comparing two columns.",
             "referential integrity check": "Referential integrity is about foreign keys matching another table."},
    "W6-8": {"Range check validation": "A range check tests one value against bounds, not matching IDs across tables.",
             "Data type enforcement": "Types are fine here: the problem is that the IDs don't exist in the other table."},
    "W7-1": {"SP01, SP02, SP03, SP04, SP05": "That is the OUTER join (everything from both).", "SP01, SP02, SP03, SP04": "That is the LEFT join (all of A).",
             "SP02, SP03, SP04, SP05": "That is the RIGHT join (all of B)."},
    "W7-3": {"It changes the order of the values": "Min-Max keeps the order; it only rescales to 0-1.",
             "It creates many extra columns": "Min-Max rescales existing columns. One-hot encoding creates many columns."},
    "W7-4": {"0.15": "That would be (130 - 100) / 200: the divisor is the standard deviation (20), not 200.",
             "1.57": "The reading prints 1.57, but that is a typo: (130 - 100) / 20 is exactly 1.5.",
             "30": "30 is the raw difference. Divide it by the standard deviation (20) to get the z-score."},
    "W7-5": {"cut makes equal-frequency bins; qcut makes equal-width bins": "Reversed: the Q in qcut stands for QUANTILE, which makes equal-FREQUENCY groups.",
             "they make identical bins; only the function names differ": "They differ: cut slices the value range into equal widths, qcut slices the data into equal-sized groups."},
    "W7-6": {"Ordinal encoding (Android=1, IOS=2)": "That invents an order (IOS 'greater than' Android). Operating system is nominal, so use one-hot.",
             "Log transform (to reduce the skew)": "A log transform is for skewed numeric data, not for categories.",
             "Min-Max scaling (rescale to 0-1)": "Scaling is for numeric columns, not categories."},
    "W7-10": {"It is supervised and uses the target variable to choose components": "PCA is UNSUPERVISED: it never looks at the target.",
              "It makes the original features easier to interpret for stakeholders": "The opposite: principal components are blends of the original columns, which are harder to explain.",
              "It works equally well on unscaled data with different units": "PCA is sensitive to scale, so standardize first."},
    "K2": {"Shows summary statistics such as the mean, median and quartiles": "That is .describe(). .info() shows structure: rows, columns, non-null counts, dtypes.",
           "Shows the first five rows of the DataFrame as a table": "That is .head()."},
    "K3": {"Every column, including the text columns": "By default describe() only covers numeric (and date) columns. Use value_counts() for text.",
           "Only the text (object) columns": "It is the reverse: numeric columns are the default."},
    "K4": {"40": "That is just the row count. df.shape is a TUPLE of (rows, columns).", "16": "That is just the column count. shape gives both.",
           "(16, 40)": "The order is (rows, columns): 40 rows and 16 columns."},
    "K7": {"To convert operating_system into numeric codes": "A category dtype still shows the text labels. Converting to numbers is encoding (get_dummies / ordinal).",
           "To delete operating_system from the DataFrame": "astype changes the type; the column stays."},
    "K8": {"Nothing; the two approaches give the same result": "ordered=True matters: it lets you compare levels (low < avg < high), which plain category can't.",
           "It removes rows whose satisfaction is 'avg'": "pd.Categorical never removes rows. Values not in the list would become NaN."},
    "K9": {"Works fine and the satisfaction levels are ordered Low < Medium < High": "The categories list has 'Low', 'Medium', 'High' (capitalized), but the data has lowercase 'low', 'avg', 'high'. Nothing matches, so everything becomes NaN.",
           "Python raises an error because the labels don't match the categories": "pd.Categorical does NOT raise an error for values outside the list: it silently turns them into NaN.",
           "Only 'avg' becomes NaN because it isn't in the categories list": "'low' != 'Low' either (matching is case-sensitive), so EVERY value becomes NaN."},
    "K10": {"leave becomes 1 for LEAVE customers and 0 for STAY customers": "The dictionary keys are 'yes'/'no', but the data holds 'LEAVE'/'STAY', so nothing matches. The working map is {'LEAVE': 1, 'STAY': 0}.",
            "Python raises a KeyError because 'LEAVE' is not a key": "Series.map() never errors on unmatched values; it just returns NaN.",
            "Nothing changes because map() leaves unmatched values as they are": "Everything IS replaced: with NaN."},
    "K11": {"Deletes the rows in which handset_price is missing": "fillna() fills; dropna() deletes.",
            "Replaces every handset_price value with the median": "fillna() only touches the MISSING cells.",
            "Calculates the median handset_price and prints it": "The result is assigned back into the column, so nothing is printed."},
    "K12": {"Drops every row that has any missing value in any column": "That would be df.dropna() with no subset. subset=['income'] limits the check to income only.",
            "Fills the missing income values with zero instead of dropping": "dropna removes rows; it never fills."},
    "K13": {"Number of duplicate rows: 0": "Customer 13678 appears twice, so there is a duplicate.",
            "Number of duplicate rows: 2": "duplicated() marks only the SECOND copy of a repeated row (the first copy is not flagged), so the count is 1.",
            "Number of duplicate rows: 40": "40 is the number of rows, not the number of duplicates."},
    "K14": {"39": "That only counts the -200 price. The two MISSING prices also fail the test, because NaN >= 0 is False.",
            "38": "NaN >= 0 is False, so BOTH missing prices are dropped as well as the -200: 40 - 3 = 37.",
            "40": "The filter does remove rows: negative and missing prices fail the test."},
    "K15": {"Deletes the rows in the top and bottom 1% of income": "clip() doesn't remove any rows. It pulls extreme values back to the cutoffs.",
            "Rescales income to a 0-1 range using min and max": "Normalizing would use (x - min) / (max - min). This only caps the extremes.",
            "Fills the missing income values with the 99th percentile": "Nothing here handles missing values; that is fillna()/dropna()."},
    "K16": {"Only the rows whose text_message_count is above the upper fence": "The filter keeps values INSIDE the fences, so the outliers are what gets dropped.",
            "Only the rows above the median text_message_count": "The median is never used here: the cutoffs come from Q1, Q3 and the IQR.",
            "All of the rows, because the filter only adds columns": "Rows outside the fences are removed (the 5000-text customer is one)."},
    "K17": {"The 10 cheapest listings in the entire rental dataset": "groupby makes ONE row per neighborhood (an average), and it sorts highest first.",
            "The number of listings in each of the top 10 neighborhoods": "That would be .size() or value_counts(). This takes the MEAN price.",
            "The 10 most expensive individual listings in the dataset": "groupby combines listings into neighborhood averages; it doesn't list individual listings."},
    "K18": {"A single correlation number for the whole table": "With several columns, corr() returns a matrix with a coefficient for every pair.",
            "The covariance matrix of the four selected columns": "corr() is correlation (scaled -1 to 1), not covariance.",
            "A scatterplot matrix of the four selected columns": "corr() returns numbers. Charts come from plt/sns."},
    "K19": {"A bar chart of price, where bins=30 sets the number of bars": "plt.hist makes a histogram: bins group values into ranges.",
            "A boxplot of price, where bins=30 sets the number of whiskers": "A boxplot would use plt.boxplot / sns.boxplot.",
            "A scatterplot of price, where bins=30 sets the number of points": "A scatterplot needs two variables."},
    "K20": {"A True/False column that flags the customers who sent over 500 texts": ".astype(int) converts True/False into 1/0, so the new column holds 0 and 1.",
            "A column that holds the number of texts above 500": "It is a flag (1 or 0), not a count.",
            "A column that replaces text_message_count with 1 and 0": "A NEW column called high_texter is created; the original stays."},
    "K22": {"Splits income into 3 ranges of equal width (same dollar span), labeled Low/Medium/High": "That is pd.cut. qcut uses QUANTILES so the groups have about the same number of rows.",
            "Sorts the incomes and labels the top third High, dropping the rest": "qcut labels rows; it never removes any.",
            "Creates 3 new columns, one for each of Low, Medium and High": "It creates ONE new column with 3 labels."},
    "K23": {"It isn't; both functions split the data into equal-sized groups": "They differ: cut slices the VALUE range into equal widths; qcut makes equal-sized groups.",
            "pd.cut only sorts the rows; it does not create groups": "cut never sorts; it assigns each value to a bin.",
            "pd.cut only works on text columns, not numeric ones": "cut works on numbers (it is how you bin a numeric column)."},
    "K24": {"Nothing changes, because get_dummies only reports the categories": "get_dummies replaces the column: the shape goes from (40, 16) to (40, 17).",
            "operating_system is recoded as the numbers 1 (Android) and 2 (IOS)": "That would be ordinal encoding. One-hot makes one 0/1 column per category.",
            "A new True/False column is added for each customer in the data": "One column per CATEGORY (Android, IOS), not per customer."},
    "K25": {"-1 to 1": "That is the range of a correlation, not MinMaxScaler.", "mean 0, std 1": "That is StandardScaler (z-score).",
            "the same as income": "Scaling changes the values to fit 0-1."},
    "K26": {"No difference; both lines return the same type of object, namely a DataFrame": "Single brackets with one name give a Series; a list of names inside double brackets gives a DataFrame.",
            "The first returns a DataFrame and the second returns a list": "It is the reverse of that: Series first, DataFrame second.",
            "The second line causes an error because of the double brackets": "df[['price', 'beds']] is the standard way to pick several columns."},
    "K27": {"Sorts by price only, and ignores the beds column": "A list sorts by the first column, then by the next to break ties.",
            "Sorts by price first, then by beds within each price": "The first name in the list (beds) is the primary sort.",
            "Sorts by beds and price, both in descending order": "Ascending is the default. You need ascending=False for descending."},
    "K29": {"Deletes every customer whose age is under 18 or over 120 from the whole dataset": "No rows are deleted: the bad ages are set to NaN and then filled.",
            "Clips ages under 18 up to 18 and ages over 120 down to 120": "They become NaN first, then take the MEDIAN.",
            "Calculates the average age of the customers who are 18 to 120": "describe() reports the mean, but the block's purpose is to fix impossible ages."},
    "K30": {"Raises an error when a date is invalid": "errors='raise' would do that. 'coerce' converts failures to NaT instead.",
            "Deletes the rows that contain bad dates": "Rows stay: only the date value becomes NaT.",
            "Guesses the closest valid date for each bad value": "It cannot guess; the bad value just becomes missing (NaT)."},
    "K31": {"Because the mode is impossible to compute for text categories": "The mode can be computed, but with an even split it would be arbitrary.",
            "Because rows with a missing gender should be deleted instead": "The code keeps every row by adding an 'Unknown' category.",
            "Because fillna cannot be used on category columns at all": "Category columns CAN have NaN. 'Unknown' is a choice that avoids guessing."},
    "K32": {"Loans that are Defaulted OR have ApplicantIncome over 5000": "& means AND (both conditions). | would be OR.",
            "Every loan, with only the three listed columns shown": "Both conditions must be True for a row to be kept.",
            "An error, because two filters cannot be combined this way": "Combining conditions with & is the standard approach (each in parentheses)."},
    "K33": {"The average loan amount of Defaulted loans in each EmploymentStatus group": "The mean here is of a True/False column (LoanStatus == 'Defaulted'), which gives the default RATE.",
            "The count of Defaulted loans in each EmploymentStatus group": "mean() isn't a count; it is the share of Trues.",
            "A bar chart of default counts for each EmploymentStatus group": "No plotting function is called, so this returns numbers."},
    "K34": {"Removes the skew by dropping the largest values": "No values are dropped: every row stays, and a NEW column log_downloads is added.", "Rescales the column so that its values run from 0 to 1": "log1p does not rescale to 0-1. That is what MinMaxScaler does.",
            "Sorts the column from smallest to largest": "np.log1p transforms values; it doesn't reorder them."},
    "K35": {"Inner join: only the customers found in both tables": "how='inner' would drop C4. how='left' keeps all customers.",
            "Outer join: every row from both tables is kept, with NaN gaps": "An outer join would also keep C5 (a plan with no customer).",
            "Right join: every row of plans is kept": "how='left' keeps every row of the LEFT table (customers)."},
    "K36": {"It makes the assignment run faster on large data": "The point is correctness: .loc updates the original frame and avoids SettingWithCopyWarning.",
            "To select only the first column and ignore the rest": ".loc[:, 'col'] selects ALL rows of one column.",
            "It converts the column to the category type": ".loc is selection/assignment; it doesn't convert types."},
    "K37": {"A pie chart of the 10 largest neighborhoods": "sns.barplot draws bars.", "A histogram of price for the top 10 listings": "The bars show listing counts per neighborhood, not price ranges.",
            "A scatterplot of nhood against price for 10 listings": "It is a bar chart of listing counts per neighborhood."},
    "PM7": {"df.groupby()": "groupby splits rows into groups so you can aggregate them. It doesn't check for missing values.",
            "df.corr()": "corr() computes correlations between numeric columns. It says nothing directly about missing cells.",
            "df.describe()": "describe() summarizes numeric columns (mean, std, quartiles...). Its count row hints at gaps, but isnull().sum() is the direct check."},
    "RP2": {"house (home price)": "A price is a measurement with many different values, not a small FIXED set of options.",
            "handset_price": "A price is a measurement with many different values, not a small FIXED set of options.",
            "customer_id": "An ID is unique for every customer, so it isn't a limited set of values.",
            "data_overage_mb": "Megabytes used is a measurement, not a limited set of categories."},
    "RP5": {"Identify the data type of product": "Identifying a type is .dtype or .info(). This line CHANGES the type (it assigns back with =).",
            "Determine if there is data in the product variable": "That would be .isnull() / .info(). This line converts the column.",
            "Convert the product variable to a category datatype": "Category would be astype('category'). astype('str') converts to string (text).",
            "Determine if all the data are of the same datatype": "Nothing here tests the types: it converts them."},
    "K1": {"Installs the pandas library from the web address": "Libraries come from pip install and import. read_csv loads DATA.",
           "Uploads the DataFrame df to the GitHub repository": "read_csv READS data in. Saving out would be df.to_csv().",
           "Opens the file in Excel and shows the first five rows": "read_csv loads the file into Python memory as a DataFrame. No other program opens."},
    "K5": {"Removes all spaces from the values inside each column": "df.columns holds only the column NAMES. The data values aren't touched.",
           "Converts every column in the DataFrame to string type": "The .str methods here clean the NAMES. No column's data type changes.",
           "Sorts the columns alphabetically by their new names": "Nothing is reordered: the names are cleaned in place."},
    "K6": {"The count of non-missing values in the column": "That is .count() (or .notnull().sum()). value_counts() tallies EACH distinct value.",
           "The sum of all the values in the column": "That is .sum().", "The number of columns in the DataFrame": "That is len(df.columns) or df.shape[1]."},
    "K21": {"To round the ratio to the nearest whole number": "Rounding would use .round(). The + 1 only guards the denominator.",
            "To convert the ratio to a percentage value": "A percent would multiply by 100.",
            "It is a typo and does not change the result": "It is deliberate: a ratio whose denominator can be 0 would give inf (or an error)."},
    "K28": {"To make the dataset twice as large for training": "copy() makes a second, independent object: a backup, not a doubled dataset.",
            "To convert every column to its correct data type": "copy() never changes types.", "To remove duplicate rows from the DataFrame": "copy() just duplicates the object. drop_duplicates() removes repeated rows."},
    "B5": {"A pie chart showing the share of income by LoanStatus": "Pie charts show parts of a whole for categories. They can't compare a numeric variable's spread across groups.",
           "A histogram of Loan_ID split by LoanStatus": "Loan_ID is just an identifier, and a histogram shows one variable's distribution.",
           "A line chart of ApplicantIncome across Loan_ID": "A line chart shows a trend over time, not a comparison between loan statuses."},
    "B8": {"(df['LoanAmount'] > 0).all()": "That is a RANGE check (the amount must be positive).",
           "df['CreditScore'].between(300, 850).all()": "That is a RANGE check (within 300-850).",
           "df.isnull().sum().sum() == 0": "That counts MISSING values, a completeness check, not uniqueness."},
    "B13": {"Fill baths and sqft with 0 so every row can be used": "Filling most of a column with 0 invents data (and 0 square feet is nonsense).",
            "Treat baths and sqft as the target variables to predict": "Nothing in the case says they are targets; they're just mostly-empty columns.",
            "Ignore the blanks, since missing values rarely change a model's results": "They matter a lot: a mostly-empty column may not be usable."},
    "B3": {"Ignore them, because most models handle outliers on their own": "A -200 price is impossible and 125,000 is an extreme outlier. Both would distort scaling and statistics.",
           "Delete the handset_price column since it has bad values": "The column is valuable. Fix or remove the bad VALUES.",
           "Replace both extreme values with the mean right away": "The mean is dragged by the outliers, and you haven't yet checked whether they are errors."},
    "B7": {"Referential integrity": "That compares keys across tables, not a bad value in one column.",
           "Uniqueness constraint": "Uniqueness is about duplicate IDs. A negative amount is a value that is out of bounds."},
    "B10": {"monthly_fee (the plan price the customer pays)": "The fee is known while the customer is still active, so it's a valid predictor.",
            "num_devices (devices linked to the account)": "Known before churn happens, so no leakage.", "region (where the customer lives)": "Known before churn happens, so no leakage."},
    "B12": {"Delete it right away because it is an outlier": "Deleting without checking might throw away a real luxury listing. Investigate first.",
            "Keep it and use it to set the new average price": "One outlier would wildly distort the average.",
            "Log-transform the entire dataset before looking at the outlier": "A transform is a later modeling decision. First work out whether this value is an error."},
    "B14": {"Harmonic surprise clearly causes higher downloads, so add more of it": "Correlation never proves causation, and a small sample proves even less.",
            "There is no real relationship, since the sample is too small to tell": "A 0.98 correlation is very strong.",
            "Higher downloads cause more harmonic surprises, since 0.98 is near 1": "The causal direction isn't established by correlation."},
    "B17": {"Yes, delete them, because negatives are impossible": "dB relative to full scale is naturally negative, so these are valid. Compare that to a negative handset price.",
            "Yes, convert all of them to positive numbers using the absolute value": "Taking absolute values would flip the meaning of the scale.",
            "Only the values below -20 dB are errors; the rest are valid": "They are all valid values; the scale is -30 to 0."},
}


def diagnose(q, picks, choices_shown=None):
    """picks = list of chosen choice texts. -> list of (choice, reason) for each WRONG pick (reason may be '')."""
    notes = TRAPS.get(q["id"], {})
    out = []
    for ch in picks:
        if ch in q["answer"]:
            continue
        out.append((ch, notes.get(ch, "")))
    return out


def multi_feedback(q, picks):
    """For select-all questions: what was missed and what was extra."""
    missed = [a for a in q["answer"] if a not in picks]
    extra = [p for p in picks if p not in q["answer"]]
    return missed, extra


# ---------------------------------------------------------------------------
# Stats helpers used by the cheat sheet calculators (pure Python = works without numpy)
# ---------------------------------------------------------------------------
def quantile(sorted_vals, q):
    """pandas default ('linear' interpolation) quantile."""
    n = len(sorted_vals)
    if n == 1:
        return sorted_vals[0]
    pos = (n - 1) * q
    lo = int(pos)
    hi = min(lo + 1, n - 1)
    return sorted_vals[lo] + (sorted_vals[hi] - sorted_vals[lo]) * (pos - lo)


def summarize_numbers(vals):
    vals = sorted(vals)
    n = len(vals)
    mean = sum(vals) / n
    std = (sum((v - mean) ** 2 for v in vals) / (n - 1)) ** 0.5 if n > 1 else 0.0  # pandas std = sample std
    q1, med, q3 = quantile(vals, 0.25), quantile(vals, 0.5), quantile(vals, 0.75)
    iqr = q3 - q1
    lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    return {"n": n, "mean": mean, "std": std, "min": vals[0], "q1": q1, "median": med, "q3": q3, "max": vals[-1],
            "iqr": iqr, "lower": lo, "upper": hi, "outliers": [v for v in vals if v < lo or v > hi]}


def eval_expr_on(expr, dataset="megatelco"):
    """Evaluate ONE pandas expression with `df` loaded. -> (result_obj_or_None, text, error)"""
    expr = (expr or "").strip()
    if not expr:
        return None, "", ""
    if not HAVE_PANDAS:
        return None, "", "pandas isn't installed. " + INSTALL_HINT
    try:
        tree = ast.parse(expr, mode="eval")
    except SyntaxError as e:
        return None, "", f"SyntaxError: {e.msg}"
    if _BIG_NUMBER.search(expr):
        return None, "", "numbers that big aren't allowed here"
    ns = make_namespace()
    ns["df"] = load_df(dataset)
    SANDBOX["on"] = True
    deadline = [time.monotonic() + TIME_LIMIT]
    old = sys.gettrace()
    try:
        sys.settrace(_trace_factory(deadline))
        try:
            val = eval(compile(tree, "<lab>", "eval"), ns)
        finally:
            sys.settrace(old)
    except StopRun as e:
        return None, "", str(e)
    except Exception as e:
        return None, "", f"{type(e).__name__}: {e}"
    finally:
        SANDBOX["on"] = False
    return val, fmt_value(val, 25), ""


# ===========================================================================
# CHEAT SHEETS. "live" rows are evaluated by pandas on the Megatelco sample
# when the sheet opens, so the results can't be wrong.
# ===========================================================================
CHEAT_TABS = [
    {"key": "pandas", "title": "pandas toolkit", "blocks": [
        {"kind": "live", "dataset": "megatelco", "heading": "Look at the data   (df = the Megatelco sample, 40 rows)", "rows": [
            ("df.shape", "(rows, columns). It's an attribute, so no parentheses"),
            ("len(df)", "the number of ROWS"),
            ("list(df.columns)[:5]", "df.columns holds the column NAMES"),
            ("df['income'].dtype", "the data type of one column"),
            ("df.dtypes.astype(str).value_counts().to_dict()", "how many columns have each dtype (text shows as str or object)"),
            ("df['leave'].value_counts().to_dict()", "value_counts() = how many times each value appears"),
            ("df['operating_system'].unique().tolist()", "the distinct values in a column"),
            ("df['income'].describe().round(1).to_dict()", "describe() = count, mean, std, min, quartiles, max")]},
        {"kind": "live", "dataset": "megatelco", "heading": "Missing values & duplicates", "rows": [
            ("int(df.isnull().sum().sum())", "total missing cells: isnull() then sum() twice"),
            ("df.isnull().sum()[df.isnull().sum() > 0].to_dict()", "missing per column (only columns that have any)"),
            ("int(df['income'].isnull().sum())", "missing values in ONE column"),
            ("len(df.dropna())", "rows left after .dropna() (drops a row missing ANYTHING)"),
            ("len(df.dropna(subset=['income']))", "rows left when only income matters"),
            ("int(df.duplicated().sum())", "duplicated() flags the 2nd copy of a repeated row"),
            ("len(df.drop_duplicates())", "rows after drop_duplicates() (keeps the first)"),
            ("df['handset_price'].median()", "median ignores NaN and shrugs off outliers"),
            ("round(df['handset_price'].mean(), 1)", "the mean is dragged up by the 125,000 outlier"),
            ("int(df['handset_price'].fillna(df['handset_price'].median()).isnull().sum())", "fillna(median): nothing missing afterwards")]},
        {"kind": "live", "dataset": "megatelco", "heading": "Filtering, selecting & grouping", "rows": [
            ("len(df[df['handset_price'] >= 0])", "NaN >= 0 is False, so missing prices are dropped too"),
            ("len(df[(df['leave'] == 'LEAVE') & (df['income'] > 300000)])", "&  means AND (parentheses around each test)"),
            ("len(df[(df['leave'] == 'LEAVE') | (df['income'] > 300000)])", "|  means OR"),
            ("type(df['income']).__name__", "ONE name in single brackets -> a Series"),
            ("type(df[['income']]).__name__", "a LIST in double brackets -> a DataFrame"),
            ("df.groupby('leave')['income'].mean().round(0).to_dict()", "groupby: split, then average each group"),
            ("df.sort_values('income', ascending=False)['income'].head(3).tolist()", "sort descending, look at the top")]},
        {"kind": "live", "dataset": "megatelco", "heading": "Types, encoding & binning", "rows": [
            ("str(df['operating_system'].astype('category').dtype)", "astype('category'): a fixed set of values"),
            ("int(pd.Categorical(df['reported_satisfaction'], categories=['Low', 'Medium', 'High']).isnull().sum())", "TRAP: values not in categories (case matters!) become NaN"),
            ("int(df['leave'].map({'yes': 1, 'no': 0}).isnull().sum())", "TRAP: map() with the wrong keys -> every value NaN"),
            ("df['leave'].map({'LEAVE': 1, 'STAY': 0}).value_counts().to_dict()", "the working map: keys must match the data exactly"),
            ("pd.get_dummies(df, columns=['operating_system']).shape", "one-hot: 16 columns -> 17 (-1 original, +2 new)"),
            ("pd.qcut(df['income'], q=3, labels=['Low', 'Medium', 'High']).value_counts().to_dict()", "qcut: about the SAME NUMBER of rows per group"),
            ("pd.cut(df['data_mb_used'], bins=3, labels=['Light', 'Moderate', 'Heavy']).value_counts().to_dict()", "cut: equal-WIDTH ranges, uneven counts"),
            ("round(float(np.log1p(df['income'].dropna()).skew()), 2)", "skew() after log1p (log1p = log(1 + x), safe for zeros)")]},
        {"kind": "static", "heading": "Fill-it-with... cheat table (Lab 6)", "cols": ["Column looks like", "Fill / fix with"], "widths": [44],
         "rows": [("numeric WITH outliers (handset_price)", "the MEDIAN"),
                  ("blank really means 'none' (data_leftover_mb)", "0"),
                  ("categorical (considering_change_of_plan)", "the mode, or a placeholder like 'unknown'"),
                  ("only a few rows missing, column essential (income)", "DROP those rows: dropna(subset=[...])"),
                  ("time-ordered data with gaps", "forward fill / interpolate()"),
                  ("impossible values (negative price, age 150)", "set to NaN with .loc, then impute (or drop)")]}]},
    {"key": "stats", "title": "stats & formulas", "blocks": [
        {"kind": "static", "heading": "The formulas you need", "cols": ["Name", "Formula", "Example"], "widths": [22, 40],
         "rows": [("IQR", "Q3 - Q1", "Q1=20, Q3=40  ->  IQR = 20"),
                  ("Upper outlier fence", "Q3 + 1.5 x IQR", "40 + 1.5 x 20 = 70"),
                  ("Lower outlier fence", "Q1 - 1.5 x IQR", "20 - 1.5 x 20 = -10"),
                  ("Z-score", "(x - mean) / std", "(130 - 100) / 20 = 1.5"),
                  ("Min-Max scaling", "(x - min) / (max - min)", "(50 - 0) / (200 - 0) = 0.25"),
                  ("Mean", "sum / count", "sensitive to outliers"),
                  ("Median", "the middle value", "robust to outliers"),
                  ("Range", "max - min", "determined entirely by the extremes")]},
        {"kind": "static", "heading": "Shape of a distribution", "cols": ["Term", "Looks like", "Typical fix"], "widths": [22, 44],
         "rows": [("Positive (right) skew", "long tail to the RIGHT, mean > median (income)", "log transform"),
                  ("Negative (left) skew", "long tail to the LEFT", "(rarely needed)"),
                  ("Outlier", "beyond Q1 - 1.5 x IQR or Q3 + 1.5 x IQR", "error -> fix/remove; real -> keep or cap (winsorize)"),
                  ("Zero-variance column", "same value in every row", "drop it (adds nothing)")]},
        {"kind": "static", "heading": "Which chart?", "cols": ["I want to see...", "Use"], "widths": [52],
         "rows": [("the DISTRIBUTION of one numeric variable", "histogram"),
                  ("median, spread and outliers of one numeric variable", "boxplot"),
                  ("the relationship between TWO numeric variables", "scatterplot"),
                  ("counts / values for categories", "bar chart"),
                  ("correlations among MANY numeric variables", "heatmap of df.corr()  (or a pairplot)"),
                  ("a numeric variable compared across categories", "grouped boxplot"),
                  ("a trend over time", "line chart")]},
        {"kind": "static", "heading": "Correlation", "cols": ["Fact", "Detail"], "widths": [26],
         "rows": [("range", "-1 to 1 (the diagonal of corr() is always 1)"),
                  ("sign", "+ both rise together; - one rises as the other falls"),
                  ("near 0", "no LINEAR relationship"),
                  ("never forget", "correlation does NOT prove causation (Earworms case)"),
                  ("multicollinearity", "two predictors highly correlated with each other")]}]},
    {"key": "crisp", "title": "CRISP-DM & analytics", "blocks": [
        {"kind": "static", "heading": "The 6 CRISP-DM phases  (Big Dogs Don't Make Easy Decisions)", "cols": ["#", "Phase", "What happens"], "widths": [4, 24],
         "rows": [("1", "Business Understanding", "objectives, assess situation, data mining goals, project plan / charter"),
                  ("2", "Data Understanding", "collect, describe, EXPLORE (EDA), check quality"),
                  ("3", "Data Preparation", "clean, validate, transform, engineer features (60-80% of the time)"),
                  ("4", "Modeling", "choose and train models"),
                  ("5", "Evaluation", "does it meet the BUSINESS goals?"),
                  ("6", "Deployment", "put it to work, monitor it")]},
        {"kind": "static", "heading": "Four types of analytics", "cols": ["Type", "Question", "Example"], "widths": [16, 22],
         "rows": [("Descriptive", "What happened?", "seasonal admissions report, KPI dashboard"),
                  ("Diagnostic", "Why did it happen?", "root causes of a sales drop"),
                  ("Predictive", "What will happen?", "churn, demand or fraud forecast"),
                  ("Prescriptive", "What should we do?", "dynamic airline ticket pricing")]},
        {"kind": "static", "heading": "Supervised vs unsupervised", "cols": ["Kind", "Has a target?", "Examples"], "widths": [34, 16],
         "rows": [("Supervised - classification", "yes: a CATEGORY", "churn yes/no, fraud, loan approved/denied"),
                  ("Supervised - regression", "yes: a NUMBER", "downloads, price, sales, followers"),
                  ("Unsupervised - clustering", "no", "customer segments"),
                  ("Unsupervised - PCA", "no", "dimensionality reduction"),
                  ("Affinity grouping", "no", "market basket: items bought together")]},
        {"kind": "static", "heading": "Evaluating models", "cols": ["Model type", "Metrics"], "widths": [22],
         "rows": [("Classification", "accuracy, precision, recall, F1  (it also outputs a probability)"),
                  ("Regression", "MSE, RMSE, MAE, R-squared"),
                  ("Generalization", "performance on NEW, held-out TEST data")]}]},
    {"key": "data", "title": "data types & prep", "blocks": [
        {"kind": "static", "heading": "Types of variables", "cols": ["Type", "Meaning", "Example"], "widths": [14, 46],
         "rows": [("Nominal", "categories, NO order (binary is a subset)", "operating_system, country, yes/no"),
                  ("Ordinal", "categories WITH order, unequal gaps", "satisfaction low/avg/high, star ratings"),
                  ("Discrete", "countable whole numbers", "visitors per day"),
                  ("Continuous", "any value in a range, with decimals", "revenue, weight, income"),
                  ("Target", "the variable you predict (dependent)", "leave, downloads"),
                  ("Identifier", "just a label: NOT a predictor", "customer_id, song_id")]},
        {"kind": "static", "heading": "Data structure & collection", "cols": ["Term", "Meaning"], "widths": [26],
         "rows": [("Cross-sectional", "a snapshot at one point in time"),
                  ("Time series", "one thing tracked over time"),
                  ("Panel / longitudinal", "many subjects tracked over time (countries x years)"),
                  ("Structured", "rows and columns"),
                  ("Unstructured", "text, audio, images, video"),
                  ("3 Vs of big data", "Volume (how much), Velocity (how fast), Variety (how many formats)"),
                  ("Sampling", "random, stratified (within subgroups), systematic (every nth), convenience (easy = biased)")]},
        {"kind": "static", "heading": "Validation checks (Week 6)", "cols": ["Check", "Tests", "Example"], "widths": [24, 34],
         "rows": [("Range", "one value within bounds", "age 0-120, LoanAmount > 0"),
                  ("Logic", "consistency between fields", "signup_date before last_login_date"),
                  ("Uniqueness", "no duplicate keys", "Loan_ID.duplicated().sum() == 0"),
                  ("Referential integrity", "foreign keys match another table", "sales.customer_id exists in customers"),
                  ("Data leakage", "uses info unavailable at prediction time", "cancellation_reason when predicting churn")]},
        {"kind": "static", "heading": "Encoding, scaling & joins (Week 7)", "cols": ["Need", "Use"], "widths": [48],
         "rows": [("nominal category -> numbers", "one-hot  (pd.get_dummies)"),
                  ("ordered category -> numbers", "ordinal encoding (keeps the rank)"),
                  ("right-skewed positive numbers", "log transform (np.log1p if there are zeros)"),
                  ("rescale to 0-1 (outlier-sensitive)", "Min-Max normalization"),
                  ("mean 0, std 1 (less outlier-sensitive)", "z-score standardization"),
                  ("equal-WIDTH bins / equal-COUNT bins", "pd.cut  /  pd.qcut"),
                  ("INNER join", "only keys in BOTH tables"),
                  ("LEFT / RIGHT join", "all of the left / right table (NaN where no match)"),
                  ("OUTER join", "every key from both"),
                  ("too many features", "PCA (unsupervised) or feature selection: filter / wrapper / embedded")]}]},
    {"key": "biz", "title": "business understanding", "blocks": [
        {"kind": "static", "heading": "The 4 Business Understanding steps (in order)", "cols": ["#", "Step"], "widths": [4],
         "rows": [("1", "Determine business objectives (the business OUTCOME)"),
                  ("2", "Assess the situation (resources, constraints, data, stakeholders)"),
                  ("3", "Determine data mining goals (the technical task)"),
                  ("4", "Produce the project plan / charter (a LIVING document)")]},
        {"kind": "static", "heading": "Frameworks", "cols": ["Name", "Stands for"], "widths": [12],
         "rows": [("SMART", "Specific, Measurable, Achievable, Relevant, Time-bound"),
                  ("SWOT", "Strengths, Weaknesses, Opportunities, Threats"),
                  ("RACI", "Responsible (does it), Accountable (owns it), Consulted (input), Informed (updates)"),
                  ("KPIs", "business metrics (retention, revenue) AND technical metrics (precision, recall)")]},
        {"kind": "static", "heading": "Mendelow's stakeholder matrix", "cols": ["", "LOW interest", "HIGH interest"], "widths": [18, 24],
         "rows": [("HIGH power", "KEEP SATISFIED (regulators)", "MANAGE CLOSELY (record labels)"),
                  ("LOW power", "MONITOR", "KEEP INFORMED")]},
        {"kind": "static", "heading": "Problems & pitfalls", "cols": ["Idea", "Meaning"], "widths": [24],
         "rows": [("Tame problem", "well-defined, data available, known solutions, measurable: a good quick win"),
                  ("Wicked problem", "many stakeholders, no single answer, solutions cause new problems"),
                  ("4 pitfalls", "vague goals, misaligned stakeholders, skipping to the data too fast, ignoring constraints"),
                  ("Risk & Assumption Log", "tracks uncertainties: bad data, access, privacy, skills gaps"),
                  ("Business objective vs data mining goal", "'reduce churn 10%'  vs  'predict who will churn'"),
                  ("Data / information / knowledge", "raw facts / facts with context / insight that leads to action")]}]},
]



# ===========================================================================
# FINAL EXAM MATERIAL  (kept completely separate from the Midterm material above)
# ---------------------------------------------------------------------------
# Built from the Week 15 exam-review page (topic list + exam format), the Canvas practice final and the
# course's Week 9-14 demos, labs and assignments. Every code question was checked by running it.
# ===========================================================================
import math

FTOPICS = {
    "F1": "First half (high level): CRISP-DM, model types, data types, EDA, data prep, transformation",
    "W9": "Week 9 - Clustering: K-Means, GMM, WCSS / elbow, silhouette, Davies-Bouldin",
    "W10": "Week 10 - Classification: decision trees, random forest, boosting, confusion matrix & metrics",
    "MB": "Building models: train/test split, leakage, cross-validation, bias-variance, overfitting, tuning",
    "W11": "Week 11 - Regression: linear, logistic, K-NN, R-squared, RMSE / MSE / MAE, lasso & ridge",
    "W12": "Week 12 - Naive Bayes, SVM, neural networks & deep learning",
    "W13": "Week 13 - Text analytics: preprocessing, sentiment, topic modeling, transformers, LLMs",
    "W14": "Week 14 - APIs & using LLMs",
    "PY": "Python code: which snippet works? (pandas + scikit-learn)",
}
FSHORT_TOPIC = {"F1": "First-half review", "W9": "Week 9", "W10": "Week 10", "MB": "Building models", "W11": "Week 11",
                "W12": "Week 12", "W13": "Week 13", "W14": "Week 14", "PY": "Python code"}
FSKILLS = {
    "cluster": "Clustering (K-Means, GMM, fit scores)",
    "build": "Building models: split, leakage, cross-validation, bias-variance, tuning",
    "metrics": "Confusion matrix & classification metrics",
    "trees": "Decision trees & ensembles",
    "regress": "Regression, logistic regression & K-NN",
    "nbsvmnn": "Naive Bayes, SVM & neural networks",
    "text": "Text analytics, transformers & LLMs",
    "prep": "First-half review: CRISP-DM, EDA, data prep",
    "code": "Reading Python code",
}
FSKILL_SHORT = {"cluster": "Clustering", "build": "Split / leakage / overfitting", "metrics": "Confusion matrix & metrics",
                "trees": "Trees & ensembles", "regress": "Regression & K-NN", "nbsvmnn": "Naive Bayes / SVM / neural nets",
                "text": "Text analytics & LLMs", "prep": "First-half review", "code": "Reading code"}
FSKILL_TAB = {"cluster": "cluster", "build": "build", "metrics": "metrics", "trees": "models", "regress": "regress",
              "nbsvmnn": "models", "text": "text", "prep": "recap", "code": "code"}

FBANK, FTRAPS, FESSAYS, FFLASH, FFLASH_EXTRA = [], {}, [], [], {}


def FQ(qid, group, topic, prompt, choices, answer, why, kind="mc", src=None, data=None, setup=None,
       context=None, source="", skills=(), traps=None, pairs=None, hide_src=False):
    """A Final question. Same fields as Q() plus:
    skills   : which Final skills it practices (hand-tagged)
    traps    : {wrong choice: why it is wrong}
    kind     : also "match" (pairs=[(item, its description), ...], answered with drop-downs)
    hide_src : "which code works?" questions - src is the solution, shown only AFTER answering
    """
    if kind == "match":
        choices = [r for _, r in pairs]
        answer = [f"{left}  ->  {right}" for left, right in pairs]
    q = Q(qid, group, topic, prompt, choices, answer, why, kind=kind, src=src, data=data, setup=setup,
          context=context, source=source)
    q["pairs"] = list(pairs) if pairs else None
    q["hide_src"] = bool(hide_src)
    q["skills"] = list(skills) + (["code"] if q["code"] and "code" not in skills else [])
    if traps:
        FTRAPS[qid] = dict(traps)
    FBANK.append(q)
    return q


def reflow(text):
    """Paragraphs of a scenario: blank lines separate paragraphs; a line starting with '- ' stays on its own line."""
    paras = []
    for block in re.split(r"\n\s*\n", text.strip()):
        cur = ""
        for line in block.split("\n"):
            line = line.strip()
            if line.startswith("- "):
                if cur:
                    paras.append(cur)
                cur = line
            else:
                cur = (cur + " " + line).strip()
        if cur:
            paras.append(cur)
    return paras


# --- pure-Python formulas behind the Final calculators ----------------------------------------------------------
def confusion_summary(tp, fp, fn, tn):
    total = tp + fp + fn + tn
    prec = tp / (tp + fp) if tp + fp else None
    rec = tp / (tp + fn) if tp + fn else None
    f1 = 2 * prec * rec / (prec + rec) if prec and rec else (0.0 if prec is not None and rec is not None else None)
    return {"total": total, "accuracy": (tp + tn) / total, "precision": prec, "recall": rec, "f1": f1,
            "baseline": max(tp + fn, fp + tn) / total}


def entropy2(a, b):
    """Entropy (base 2) of a group with a items of one class and b of the other. 0 = pure, 1 = a 50/50 mix."""
    total = a + b
    out = 0.0
    for n in (a, b):
        if n > 0:
            p = n / total
            out -= p * math.log2(p)
    return out


def info_gain(parent_yes, parent_no, left_yes, left_no):
    right_yes, right_no = parent_yes - left_yes, parent_no - left_no
    n, n_left, n_right = parent_yes + parent_no, left_yes + left_no, right_yes + right_no
    e_parent, e_left, e_right = entropy2(parent_yes, parent_no), entropy2(left_yes, left_no), entropy2(right_yes, right_no)
    after = (n_left * e_left + n_right * e_right) / n
    return {"right": (right_yes, right_no), "parent": e_parent, "left": e_left, "right_e": e_right, "after": after,
            "gain": e_parent - after}


def regression_errors(actual, predicted):
    n = len(actual)
    errs = [a - p for a, p in zip(actual, predicted)]
    mae = sum(abs(e) for e in errs) / n
    mse = sum(e * e for e in errs) / n
    mean = sum(actual) / n
    sst = sum((a - mean) ** 2 for a in actual)
    return {"n": n, "mae": mae, "mse": mse, "rmse": mse ** 0.5, "r2": (1 - sum(e * e for e in errs) / sst) if sst else None}


# ---------------------------------------------------------------------------
# FINAL content: final_practice.py
# ---------------------------------------------------------------------------
# PRACTICE FINAL (Canvas practice final exam, 15 questions; Q11 is the short answer FE1) + the review-page sample.
# These are the PROFESSOR'S questions. Canvas never showed the answer key: every key below was worked out from the
# course material, and the notes say so.
PF = "Practice Final"

FQ("FP1", PF, "W10",
   "Which factor is most important when choosing the first feature to split on in a decision tree?",
   ["The feature's alphabetical order",
    "The feature that results in the highest Information Gain or lowest entropy",
    "The feature with the smallest data type",
    "The number of missing values in the feature",
    "<None of the provided answers>"],
   "The feature that results in the highest Information Gain or lowest entropy",
   "A tree tries the possible splits and keeps the one that makes the resulting groups purest. Purity is measured "
   "with entropy (lower = purer) and information gain is how much the entropy DROPS because of the split. Week 10 "
   "lab: trees split 'using rules that reduce impurity'; Assignment 10 used criterion='entropy'.",
   source="Practice final Q1; Week 10 trees; review page: information gain / entropy", skills=("trees",),
   traps={"The feature's alphabetical order": "The order of the column names has nothing to do with how well a "
                                              "feature separates the classes.",
          "The feature with the smallest data type": "The data type (int, float, category) says nothing about how "
                                                     "well a feature predicts the target.",
          "The number of missing values in the feature": "Missing values are a data-cleaning issue. The split is "
                                                         "chosen by how much it reduces impurity.",
          "<None of the provided answers>": "One of the options is right: information gain / entropy is exactly "
                                            "how the first split is picked."})

FQ("FP2", PF, "W10",
   "Why do Random Forests tend to perform better than a single decision tree?",
   ["They always choose the same tree structure across runs",
    "They reduce overfitting by averaging predictions from multiple randomized trees",
    "They include neural network layers to improve accuracy",
    "They are unsupervised and avoid human bias",
    "<None of the provided answers>"],
   "They reduce overfitting by averaging predictions from multiple randomized trees",
   "One deep tree can memorize its training data (overfit). A random forest grows many trees, each on a random "
   "sample of the rows with random subsets of the features (bagging), then averages them / takes the majority vote, "
   "so the individual trees' mistakes cancel out. Week 10 lab: 'A random forest combines predictions from many "
   "decision trees' and 'a single decision tree can overfit the training data.'",
   source="Practice final Q2; Week 10 lab (random forest); review page: bagging", skills=("trees",),
   traps={"They always choose the same tree structure across runs": "The trees are random ON PURPOSE (random rows, "
                                                                     "random features). That variety is what makes "
                                                                     "averaging them work.",
          "They include neural network layers to improve accuracy": "A random forest is made only of decision "
                                                                     "trees. Neural networks are a different model "
                                                                     "family (Week 12).",
          "They are unsupervised and avoid human bias": "A random forest is SUPERVISED: it learns from a labeled "
                                                        "target. Clustering is the unsupervised technique.",
          "<None of the provided answers>": "The averaging answer is correct, so 'none' cannot be."})

FQ("FP3", PF, "W11",
   "What does a positive coefficient for a variable in a logistic regression model indicate?",
   ["The variable is always categorical",
    "The variable causes overfitting",
    "The variable is unrelated to the target",
    "The variable increases the likelihood of the positive class outcome",
    "<None of the provided answers>"],
   "The variable increases the likelihood of the positive class outcome",
   "Logistic regression estimates a coefficient (beta) for each variable. A positive beta raises the score that goes "
   "into the S-shaped (sigmoid) curve, so the predicted probability of the positive class (1) goes UP as that "
   "variable increases, holding the others constant. A negative coefficient lowers it.",
   source="Practice final Q3; Week 11; review page: estimate coefficients / betas", skills=("regress",),
   traps={"The variable is always categorical": "A coefficient's sign says nothing about the variable's type; "
                                                "numeric variables get coefficients too.",
          "The variable causes overfitting": "Overfitting is about the whole model being too complex for the data, "
                                             "not about the sign of one coefficient.",
          "The variable is unrelated to the target": "Unrelated would be a coefficient near ZERO. A positive one "
                                                     "means a positive relationship.",
          "<None of the provided answers>": "The 'increases the likelihood of the positive class' option is right."})

FQ("FP4", PF, "W11",
   "What determines the classification of a new data point in a KNN model?",
   ["The most common class in the entire dataset",
    "The class with the highest numerical label",
    "The class most frequent among the K closest neighbors based on distance",
    "The smallest variance in feature values"],
   "The class most frequent among the K closest neighbors based on distance",
   "K-Nearest Neighbors measures the distance (similarity) from the new point to the training points, takes the K "
   "closest ones, and lets them vote: the majority class wins. A low K follows individual noisy points (overfits); "
   "a high K is smoother but can underfit.",
   source="Practice final Q4; Week 11; review page: KNN - measures of similarity, high K vs low K",
   skills=("regress",),
   traps={"The most common class in the entire dataset": "That is the BASELINE (always predict the majority "
                                                         "class). KNN only looks at the K nearest points.",
          "The class with the highest numerical label": "Class labels such as 0 / 1 are just names; a bigger number "
                                                        "does not win.",
          "The smallest variance in feature values": "Variance of the features is not how KNN decides. It is a "
                                                     "vote among the nearest neighbors."})

FQ("FP5", PF, "W12",
   "Naive Bayes models assume that all features must be normally distributed.",
   None, "False",
   "The 'naive' assumption is that the features are INDEPENDENT of each other given the class, not that they follow "
   "a bell curve. Week 12 lab: 'It assumes independence between features, which isn't always true - but it works "
   "surprisingly well for text and binary features.' The course used MultinomialNB on word counts and BernoulliNB "
   "on yes/no features, neither of which is normal. (Only the Gaussian flavor models numeric features with a normal "
   "curve, so 'all features must be' is too strong.)",
   kind="tf", source="Practice final Q5; Week 12; review page: Naive Bayes - what is the naive assumption",
   skills=("nbsvmnn",),
   traps={"True": "The assumption that makes it 'naive' is feature INDEPENDENCE. Word counts and yes/no features "
                  "(the ones used in the course) are not normally distributed at all."})

FQ("FP6", PF, "W12",
   "Match each machine learning model to its most appropriate use case or defining characteristic.",
   None, None,
   "Decision tree = a tree of feature splits. K-Means = unsupervised grouping of unlabeled data. Logistic regression "
   "= a linear score passed through the sigmoid to predict a binary outcome. Naive Bayes = conditional probabilities "
   "plus the feature-independence assumption. Linear regression = a straight-line relationship predicting a "
   "continuous number.",
   kind="match", source="Practice final Q6; review page: know how different types of models work",
   skills=("trees", "regress", "nbsvmnn"),
   pairs=[("Decision Tree", "Creates a tree-like structure of decisions using feature splits for classification"),
          ("K-Means Clustering", "Best used for segmenting unlabeled data into groups based on similarity"),
          ("Logistic Regression", "Predicts a binary outcome using a linear function transformed with a sigmoid curve"),
          ("Naive Bayes", "Classifies data using conditional probabilities and assumes feature independence"),
          ("Linear Regression", "Predicts a continuous numerical value using a linear relationship")])

FQ("FP7", PF, "F1",
   "You're preparing a dataset for a regression model and notice that the education_level variable contains values "
   "like 'High School', 'College', 'PhD'. What should you do with this column?",
   ["Convert to float", "Leave it as object", "Drop it - it's text", "Convert to category"],
   "Convert to category",
   "The values are labels, so the column is categorical. Make it a category type, the same move as the labs "
   "(df['college'] = df['college'].astype('category')); from there it can be encoded (pd.get_dummies) so the "
   "regression can use it.",
   source="Practice final Q7; review page: data preparation - data types; encoding", skills=("prep",),
   traps={"Convert to float": "'High School' and 'PhD' are words: they cannot be turned into decimal numbers, so "
                              "astype(float) raises an error.",
          "Leave it as object": "Object is just raw text. The model cannot use it that way, and pandas does not "
                                "know it is a set of categories.",
          "Drop it - it's text": "Education level may well help the prediction. Text categories get converted and "
                                 "encoded, not thrown away."})

FQ("FP8", PF, "PY",
   "What does pd.get_dummies(df['education']) do?",
   ["Encodes the education column as one-hot vectors", "Normalizes the values in the column",
    "Creates a summary table", "Converts numerical values to binary"],
   "Encodes the education column as one-hot vectors",
   "pd.get_dummies makes ONE NEW COLUMN PER CATEGORY and marks the row's own category True (1) and the rest False "
   "(0). That is one-hot encoding, the way text categories are turned into numbers a model can use.",
   src="""
       df = pd.DataFrame({'education': ['High School', 'College', 'PhD', 'College']})
       pd.get_dummies(df['education'])
   """,
   source="Practice final Q8; review page: encoding / one-hot", skills=("prep",),
   traps={"Normalizes the values in the column": "Normalizing / standardizing rescales NUMBERS (StandardScaler). "
                                                 "get_dummies is for categories.",
          "Creates a summary table": "A summary table would be describe(), value_counts() or groupby(). get_dummies "
                                     "returns one row per original row.",
          "Converts numerical values to binary": "It works on CATEGORIES (text labels), turning each category into "
                                                 "its own 0/1 column. It does not convert numbers."})

FQ("FP9", PF, "PY",
   "Which of the following Python statements or concepts are correct when working with Pandas DataFrames? "
   "(select all that apply)",
   ["df['column'].dropna() removes only the missing values in that specific column, not the entire row.",
    "pd.get_dummies(df['city']) will drop the original column and replace it with a single numeric label.",
    "df.groupby('region').mean() returns the mean of all numeric columns, grouped by region.",
    "df['column'].astype('category') converts a column to a categorical data type.",
    "df.isnull().sum() returns the count of missing values per column."],
   ["df['column'].dropna() removes only the missing values in that specific column, not the entire row.",
    "df.groupby('region').mean() returns the mean of all numeric columns, grouped by region.",
    "df['column'].astype('category') converts a column to a categorical data type.",
    "df.isnull().sum() returns the count of missing values per column."],
   "Four are correct. dropna() on ONE column returns that column without its missing values and leaves df's rows "
   "alone. groupby('region').mean() averages the numeric columns per region. astype('category') converts the type. "
   "isnull().sum() counts the missing values in each column. The get_dummies statement is wrong: it creates one "
   "0/1 column PER city, not a single numeric label. (Side note: in current pandas, groupby().mean() raises an "
   "error if df also has text columns unless you write .mean(numeric_only=True); the statement is still the "
   "intended correct idea.)",
   kind="multi",
   src="""
       df = pd.DataFrame({'region': ['East', 'West', 'East', 'West'],
                          'sales': [100, 200, None, 250], 'units': [1, 2, 3, 4]})
       print(df['sales'].dropna())
       print(len(df))
       print(df.groupby('region').mean())
       print(df['region'].astype('category').dtype)
       print(df.isnull().sum())
       print(pd.get_dummies(df['region']))
   """,
   source="Practice final Q9; Labs 4-7", skills=("prep",),
   traps={"pd.get_dummies(df['city']) will drop the original column and replace it with a single numeric label.":
          "get_dummies returns one new 0/1 column for EVERY city (one-hot encoding). A single numeric label per "
          "row would be label / ordinal encoding, which is a different technique."})

FQ("FP10", PF, "PY",
   "You have the DataFrame df built by the code below (columns Region, Sales, Discount). Which of the following "
   "Python statements will return the average sales per region?",
   ["df.mean('Sales', groupby='Region')", "df.groupby('Sales')['Region'].mean()",
    "df.groupby('Region')['Sales'].sum()", "df.groupby('Region')['Sales'].mean()"],
   "df.groupby('Region')['Sales'].mean()",
   "Read it left to right: group BY the category (Region), pick the number column (['Sales']), then take the "
   ".mean(). East = (100 + 150) / 2 = 125, South = 300, West = (200 + 250) / 2 = 225.",
   setup="""
       import pandas as pd
       data = {
           'Region': ['East', 'West', 'East', 'South', 'West'],
           'Sales': [100, 200, 150, 300, 250],
           'Discount': [5, 10, 0, 15, 5]
       }
       df = pd.DataFrame(data)
   """,
   src="df.groupby('Region')['Sales'].mean()", hide_src=True,
   source="Practice final Q10; Lab 4 (groupby)", skills=("prep",),
   traps={"df.mean('Sales', groupby='Region')": "mean() has no groupby argument. Grouping is its own step: "
                                                "df.groupby(...) comes first.",
          "df.groupby('Sales')['Region'].mean()": "Backwards: this groups by the NUMBER and tries to average the "
                                                  "text column Region, which fails.",
          "df.groupby('Region')['Sales'].sum()": "Right grouping, wrong math: .sum() gives TOTAL sales per region "
                                                 "(East 250), not the average (East 125)."})

# --- Q12-Q15: the Fraud Detection case (the code and output are the ones shown on the practice exam) ---------------
FRAUD_CONTEXT = """FRAUD DETECTION (structured data) - this example is for 4 questions on the practice final.

This model uses a synthetic dataset of 1,000 credit card transactions. Each transaction is labeled as:
- 0 for Legitimate transactions (lower amounts, moderate frequency, older accounts)
- 1 for Fraudulent transactions (high amounts, frequent activity, newly opened accounts)

We applied SVM to distinguish between the two classes based on three features: transaction amount, frequency, and account age.

--- OUTPUT ---
Confusion matrix (rows = true label, columns = predicted label)
                 Predicted Legit   Predicted Fraud
True Legit             270                 0
True Fraud              10                20

              precision    recall  f1-score   support

       Legit       0.96      1.00      0.98       270
       Fraud       1.00      0.67      0.80        30

    accuracy                           0.97       300
   macro avg       0.98      0.83      0.89       300
weighted avg       0.97      0.97      0.96       300

Model Accuracy: 96.67%"""

FRAUD_CODE = """
    # Import required libraries for data generation, visualization, and modeling
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    import seaborn as sns
    from sklearn.svm import SVC
    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import StandardScaler
    from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

    # Generate synthetic dataset for fraud detection
    np.random.seed(42)
    legit_transactions = np.random.normal(loc=[525, 25, 2], scale=[115, 2, 2], size=(900, 3))
    fraud_transactions = np.random.normal(loc=[500, 20, 3], scale=[109, 3, 1], size=(100, 3))
    X = np.vstack((legit_transactions, fraud_transactions))
    y = np.array([0]*900 + [1]*100)

    # Split dataset and normalize features
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    # Train the SVM with RBF kernel
    svm = SVC(kernel='rbf', gamma='scale', C=1.0, random_state=42)
    svm.fit(X_train, y_train)

    # Predict and evaluate
    y_pred = svm.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    conf_matrix = confusion_matrix(y_test, y_pred)

    # Plot the confusion matrix
    plt.figure(figsize=(5, 4))
    sns.heatmap(conf_matrix, annot=True, cmap="Blues", fmt="d", xticklabels=["Legit", "Fraud"], yticklabels=["Legit", "Fraud"])
    plt.xlabel("Predicted Label")
    plt.ylabel("True Label")
    plt.title("Confusion Matrix - SVM Fraud Detection")
    plt.show()

    # Print classification report and accuracy
    print(classification_report(y_test, y_pred, target_names=["Legit", "Fraud"]))
    print(f"Model Accuracy: {round(accuracy * 100, 2)}%")
"""

FQ("FP12", PF, "W12",
   "In the provided SVM code for fraud detection, what would be a potential consequence of setting the 'C' "
   "parameter to a very high value?",
   ["The model would become more robust to outliers in the data.",
    "The training time of the model would significantly increase.",
    "The model might overfit the training data, resulting in poor performance on unseen data.",
    "The model might underfit the training data, failing to capture the underlying patterns."],
   "The model might overfit the training data, resulting in poor performance on unseen data.",
   "C is the penalty for misclassifying training points. Week 12 lab: 'A large C value (e.g., C = 1000) means the "
   "model will try to classify all training examples correctly', which squeezes the margin and bends the boundary "
   "around noise = overfitting. 'A small C value (e.g., C = 0.01) ... will allow some misclassifications in the "
   "training data, encouraging a wider margin and potentially better generalization.'",
   context=FRAUD_CONTEXT, src=FRAUD_CODE,
   source="Practice final Q12; Week 12 lab (C); review page: C hyperparameter in SVM", skills=("nbsvmnn", "build"),
   traps={"The model would become more robust to outliers in the data.":
          "The opposite: with a very high C every training point, outliers included, has to be classified "
          "correctly, so outliers pull the boundary around.",
          "The training time of the model would significantly increase.":
          "Training can get slower with a huge C, but that is a side effect. What the course stresses about C is "
          "the trade-off between low training error and generalization, i.e. overfitting.",
          "The model might underfit the training data, failing to capture the underlying patterns.":
          "Underfitting is what a very SMALL C risks (too tolerant of mistakes, boundary too simple). A very high "
          "C does the reverse."})

FQ("FP13", PF, "W12",
   "What is the primary objective of a Support Vector Machine (SVM) algorithm in a classification task?",
   ["To minimize the overall classification error on the training data",
    "To cluster data points into different groups based on similarity.",
    "To identify and remove outliers from the dataset.",
    "To find the decision boundary that maximizes the margin between classes."],
   "To find the decision boundary that maximizes the margin between classes.",
   "An SVM looks for the boundary (hyperplane) that separates the classes with the WIDEST margin. The training "
   "points closest to the boundary are the support vectors; they are the ones that define it. Week 12 demo: SVM "
   "'works by finding a hyperplane that best separates the classes.'",
   context=FRAUD_CONTEXT, src=FRAUD_CODE,
   source="Practice final Q13; Week 12 demo; review page: support vector, margin", skills=("nbsvmnn",),
   traps={"To minimize the overall classification error on the training data":
          "Tempting, but what defines an SVM is the widest MARGIN, not the fewest training mistakes. Chasing zero "
          "training error (a huge C) is what leads to overfitting.",
          "To cluster data points into different groups based on similarity.":
          "That is clustering (K-Means), which is unsupervised. An SVM is supervised: it needs the labels.",
          "To identify and remove outliers from the dataset.":
          "Removing outliers is a data-preparation step, not what the SVM algorithm is trying to do."})

FQ("FP14", PF, "MB",
   "In the code, the dataset is split into training and testing sets using test_size=0.3. What is the primary "
   "reason for choosing this specific split ratio?",
   ["To minimize the computational cost of training the model by using a smaller training set.",
    "To prevent overfitting by using a larger testing set.",
    "To allocate 30% of the data for testing and 70% for training, providing a reasonable balance between model "
    "training and evaluation.",
    "To ensure that the training set has a significantly larger number of data points than the testing set, "
    "allowing the model to fit the training data perfectly."],
   "To allocate 30% of the data for testing and 70% for training, providing a reasonable balance between model "
   "training and evaluation.",
   "test_size=0.3 holds back 30% of the 1,000 transactions (300 rows, which is why the report's support adds up to "
   "300) and trains on the other 70%: enough data to learn from and enough unseen data to judge the model fairly. "
   "Week 10 lab: 'Train/test splitting ensures our model is evaluated on unseen data.'",
   context=FRAUD_CONTEXT, src=FRAUD_CODE,
   source="Practice final Q14; Week 10 lab; review page: training + testing split", skills=("build",),
   traps={"To minimize the computational cost of training the model by using a smaller training set.":
          "The split is about a fair evaluation, not about saving computer time.",
          "To prevent overfitting by using a larger testing set.":
          "A test set does not PREVENT overfitting. It lets you DETECT it, by checking the model on data it has "
          "never seen.",
          "To ensure that the training set has a significantly larger number of data points than the testing set, "
          "allowing the model to fit the training data perfectly.":
          "Fitting the training data perfectly is overfitting. That is something to avoid, not a goal."})

FQ("FP15", PF, "MB",
   "In the context of Support Vector Machines (SVM), the process of selecting and adjusting parameters like gamma, "
   "kernel, and C to optimize model performance is known as:",
   ["Feature scaling", "Hyperparameter tuning", "Cross-validation", "Model evaluation"],
   "Hyperparameter tuning",
   "gamma, kernel and C are HYPERPARAMETERS: settings you choose before training (the model does not learn them from "
   "the data). Trying different values to get the best performance is hyperparameter tuning (model tuning).",
   context=FRAUD_CONTEXT, src=FRAUD_CODE,
   source="Practice final Q15; review page: model tuning - C hyperparameter in SVM", skills=("build", "nbsvmnn"),
   traps={"Feature scaling": "Feature scaling is the StandardScaler step: putting the features on the same scale. "
                             "It does not choose gamma, kernel or C.",
          "Cross-validation": "Cross-validation is a way to EVALUATE a model on several train/test folds. It is "
                              "often used while tuning, but it is not the adjusting itself.",
          "Model evaluation": "Evaluation is measuring performance (accuracy, precision, recall). Tuning is changing "
                              "the settings to improve that performance."})

# --- the one sample question on the Week 15 review page -------------------------------------------------------------
FQ("FR1", "Final Review Page", "PY",
   "Which code will show the average value for the \"leave_flag\" variable?",
   ["df['leave_flag'].mean()", "mean.df['leave_flag']", "df.mean(['leave_flag'])"],
   "df['leave_flag'].mean()",
   "Pick the column with df['leave_flag'], then call the .mean() method ON it: object.method(). Because leave_flag "
   "is 1 for customers who left and 0 for those who stayed, its mean is also the share of customers who left.",
   data="megatelco", setup="df['leave_flag'] = (df['leave'] == 'LEAVE').astype(int)",
   src="df['leave_flag'].mean()", hide_src=True,
   source="Final review page: compare Python code snippets", skills=("prep",),
   traps={"mean.df['leave_flag']": "There is no object called mean. A method comes AFTER the thing it works on: "
                                   "df['leave_flag'].mean().",
          "df.mean(['leave_flag'])": "df.mean() averages every column, and what goes in its parentheses is the "
                                     "axis, not a list of column names, so this raises an error."})

# --- the professor's short answer (practice final Q11) -------------------------------------------------------------
FESSAYS += [
    {"id": "FE1", "source": "Practice Final Q11",
     "prompt": "You are using a classification tree to predict customer churn. You have two potential features to "
               "split on: Monthly_Bill and Contract_Type. The algorithm chooses Contract_Type for the first split. "
               "In 1-2 sentences, explain why the algorithm might have selected Contract_Type over Monthly_Bill.",
     "points": [("It gives the highest information gain", ["information gain", "info gain", "highest gain", "more gain",
                                                            "most gain"]),
                ("...which means the biggest drop in entropy / impurity", ["entropy", "impurit", "impure", "gini"]),
                ("The groups after the split are purer: it separates churners from non-churners best",
                 ["pure", "separat", "homogen", "distinguish", "best split", "better split", "divides", "cleaner"])],
     "model": "The tree picks the split with the highest information gain, meaning the largest drop in entropy "
              "(impurity). Splitting on Contract_Type separates churners from non-churners into purer groups than "
              "any split on Monthly_Bill does, so it is used first."},
]

# ---------------------------------------------------------------------------
# FINAL content: final_concepts_a.py
# ---------------------------------------------------------------------------
# FINAL - concept drills, part A: Week 9 clustering, Week 10 classification, building models (practice material)
C = "Concepts"
NONE = "<None of the provided answers>"

# ---------------------------------------------------------------------------
# Week 9 - Clustering (K-Means, GMM, WCSS / silhouette / Davies-Bouldin)
# ---------------------------------------------------------------------------
FQ("F9-01", C, "W9",
   "A hotel chain has booking data (lead time, nights stayed, special requests, average daily rate) but no column "
   "that says what type of guest each booking is. Marketing wants to discover natural groups of similar guests. "
   "Which approach fits?",
   ["Supervised classification, because each guest ends up in a class",
    "Unsupervised clustering, because there is no target variable to predict",
    "Supervised regression, because the average daily rate is a number",
    "Logistic regression, because the groups are categories"],
   "Unsupervised clustering, because there is no target variable to predict",
   "Clustering is unsupervised: 'There is no target variable!' (Week 9 demo). The model looks for hidden patterns "
   "and groups similar rows, which is why Assignment 9 uses it to find hotel guest segments. Supervised models "
   "(classification, regression) need a labeled target column to learn from.",
   source="Week 9 demo; Assignment 9 (hotels)", skills=("cluster",),
   traps={"Supervised classification, because each guest ends up in a class":
          "Classification needs a labeled target column (for example canceled yes/no) to learn from. Here no label "
          "exists; the groups have to be discovered.",
          "Supervised regression, because the average daily rate is a number":
          "Regression predicts a known numeric target. Nobody asked to predict the daily rate; the goal is to find groups.",
          "Logistic regression, because the groups are categories":
          "Logistic regression is a supervised classifier. It needs a known yes/no target, and there is none here."})

FQ("F9-02", C, "W9",
   "Which description matches how K-Means forms its clusters?",
   ["Assign each point to the nearest centroid, move each centroid to the center of its points, and repeat until "
    "the solution stabilizes",
    "Split the data on the feature with the highest information gain until the groups are pure",
    "Find the boundary that leaves the widest margin between two labeled classes",
    "Sort the rows by one column and cut them into k bins with fixed thresholds"],
   "Assign each point to the nearest centroid, move each centroid to the center of its points, and repeat until "
   "the solution stabilizes",
   "Week 9 demo: K-Means 'iteratively assigns points to the nearest centroid and updates centroids until the "
   "solution stabilizes,' grouping the data into k clusters by minimizing the distance between points and their "
   "cluster's center.",
   source="Week 9 demo (customer segmentation)", skills=("cluster",),
   traps={"Split the data on the feature with the highest information gain until the groups are pure":
          "That is a decision tree, a supervised model that needs a target to measure information gain.",
          "Find the boundary that leaves the widest margin between two labeled classes":
          "That is a support vector machine (SVM), a supervised classifier.",
          "Sort the rows by one column and cut them into k bins with fixed thresholds":
          "That is manual binning (pd.cut): one variable and cutoffs chosen by the analyst, with no centroids."})

FQ("F9-03", C, "W9",
   "K-Means on the retail shoppers data adds a Cluster column with the values 0, 1 and 2. What should the analyst "
   "do next to make the result useful to marketing?",
   ["Treat cluster 2 as the best customers, because it has the highest number",
    "Compute accuracy by comparing the Cluster column with the true labels",
    "Compare each cluster's average income, spending and visits, then describe each group as a customer segment",
    "Drop the Cluster column, because the numbers were assigned at random"],
   "Compare each cluster's average income, spending and visits, then describe each group as a customer segment",
   "The cluster numbers are only names. The value comes from interpreting them: profile each cluster on its "
   "features (the demo plots the centroids in original units) and turn the groups into segments the business can "
   "target, like Assignment 9's solo travelers, families and bargain shoppers.",
   source="Week 9 demo; Assignment 9", skills=("cluster",),
   traps={"Treat cluster 2 as the best customers, because it has the highest number":
          "Cluster numbers are arbitrary labels, not a ranking. Cluster 2 is not 'more' than cluster 0.",
          "Compute accuracy by comparing the Cluster column with the true labels":
          "There are no true labels in clustering, so there is nothing to compute accuracy against.",
          "Drop the Cluster column, because the numbers were assigned at random":
          "Which number a group gets is arbitrary, but the grouping itself is the result you wanted."})

FQ("F9-04", C, "W9",
   "What does WCSS (within-cluster sum of squares, called inertia in scikit-learn) measure?",
   ["How far apart the cluster centers are from each other",
    "The share of points that were assigned to the correct class",
    "The number of clusters that fits the data best",
    "The total squared distance between each point and the center of its own cluster",
    NONE],
   "The total squared distance between each point and the center of its own cluster",
   "WCSS adds up how far points sit from their own centroid, so it measures how tight the clusters are. Lab 9: "
   "'Lower WCSS = tighter, better-defined clusters.' It is exactly the quantity K-Means tries to make small.",
   source="Week 9 lab; Final review page: WCSS", skills=("cluster",),
   traps={"How far apart the cluster centers are from each other":
          "That is separation BETWEEN clusters. WCSS only looks inside each cluster, at how tightly its points sit "
          "around the center.",
          "The share of points that were assigned to the correct class":
          "Clustering has no correct class to check against; there is no target variable.",
          "The number of clusters that fits the data best":
          "WCSS is a score for one solution. You compare it across several values of k (the elbow method) to "
          "choose the number of clusters."})

FQ("F9-05", C, "W9",
   "An analyst runs K-Means for k = 1 to 10 and plots WCSS against k. How does the elbow method choose k?",
   ["Pick the k with the lowest WCSS on the chart",
    "Pick the k where the curve stops dropping sharply and starts to flatten",
    "Pick the k where WCSS first rises above 1",
    "Pick the k where WCSS begins to climb again"],
   "Pick the k where the curve stops dropping sharply and starts to flatten",
   "The 'elbow' is the bend in the curve: before it, each extra cluster cuts WCSS a lot; after it, extra clusters "
   "add complexity for little gain. The analyst still makes the choice; K-Means does not pick k.",
   source="Final review page: WCSS and elbow method", skills=("cluster",),
   traps={"Pick the k with the lowest WCSS on the chart":
          "WCSS keeps falling as k grows, so the lowest value is always at the largest k. That rule would always "
          "pick k = 10.",
          "Pick the k where WCSS first rises above 1":
          "WCSS is not on a fixed scale (the -1 to 1 range belongs to the silhouette score). Its size depends on the data.",
          "Pick the k where WCSS begins to climb again":
          "WCSS does not climb as clusters are added; it keeps shrinking. There is no turning point to wait for."})

FQ("F9-06", C, "W9",
   "Lab 9 asks: if you double the number of clusters, do the scores get better? What happens to WCSS, and what "
   "does it mean?",
   ["WCSS rises, because more clusters means more distances to add up",
    "WCSS stays the same, because the data did not change",
    "WCSS falls, because points sit closer to a center when there are more centers, even if the extra "
    "clusters are not meaningful",
    "WCSS falls only when the extra clusters are real customer segments"],
   "WCSS falls, because points sit closer to a center when there are more centers, even if the extra "
   "clusters are not meaningful",
   "More centroids always means shorter distances, so WCSS drops with every added cluster (with one cluster per "
   "row it would be 0). That is why a lower WCSS alone cannot tell you the best k: look for the elbow and check "
   "the silhouette score and the Davies-Bouldin index too.",
   source="Week 9 lab (reflection question)", skills=("cluster",),
   traps={"WCSS rises, because more clusters means more distances to add up":
          "The number of points does not change. Each point is just measured to a closer center, so the total shrinks.",
          "WCSS falls only when the extra clusters are real customer segments":
          "WCSS falls whether or not the new clusters mean anything. That is exactly why it cannot choose k by itself."})

FQ("F9-07", C, "W9",
   "Two K-Means solutions for the same data have silhouette scores of 0.62 (k = 3) and 0.21 (k = 6). Which "
   "reading is correct?",
   ["k = 6 is better, because a lower silhouette score means tighter clusters",
    "k = 6 is better, because more clusters always describe the data better",
    "Neither can be judged, because the silhouette score needs the true labels",
    "k = 3 is better, because a higher silhouette score means points fit their own cluster well and are well "
    "separated from the other clusters"],
   "k = 3 is better, because a higher silhouette score means points fit their own cluster well and are well "
   "separated from the other clusters",
   "Lab 9: 'Silhouette score ranges from -1 to 1. Higher values = better clustering.' It compares how close each "
   "point is to its own cluster with how close it is to the nearest other cluster, so 0.62 beats 0.21.",
   source="Week 9 lab; Final review page: silhouette", skills=("cluster",),
   traps={"k = 6 is better, because a lower silhouette score means tighter clusters":
          "Lower-is-better applies to WCSS and the Davies-Bouldin index. For silhouette, higher is better.",
          "k = 6 is better, because more clusters always describe the data better":
          "More clusters always lowers WCSS, but that does not make the solution better. The silhouette score "
          "says these 6 clusters overlap more.",
          "Neither can be judged, because the silhouette score needs the true labels":
          "Silhouette is computed from the distances between points only. No labels are needed, which is why it "
          "works for unsupervised models."})

FQ("F9-08", C, "W9",
   "Which statement about the Davies-Bouldin index is correct?",
   ["Lower is better: it is small when clusters are compact and far apart from each other",
    "Higher is better: it runs from -1 to 1 like the silhouette score",
    "It is the percent of points placed in the correct cluster",
    "It can only be calculated when a target variable is available"],
   "Lower is better: it is small when clusters are compact and far apart from each other",
   "Lab 9: 'Lower Davies-Bouldin Index = better clustering.' It compares how spread out each cluster is with how "
   "far it is from its most similar neighbor, so compact, well-separated clusters score low. Remember the "
   "directions: WCSS lower, Davies-Bouldin lower, silhouette higher.",
   source="Week 9 lab; Final review page: Davies-Bouldin", skills=("cluster",),
   traps={"Higher is better: it runs from -1 to 1 like the silhouette score":
          "That describes the silhouette score. Davies-Bouldin starts at 0 and smaller values are better.",
          "It is the percent of points placed in the correct cluster":
          "There is no 'correct cluster' to compare with; clustering has no labels.",
          "It can only be calculated when a target variable is available":
          "Like WCSS and silhouette, it uses only the features and the cluster assignments, never a target."})

FQ("F9-09", C, "W9",
   "Lab 9 clusters apartments on price (500 to 20,000), beds (0 to 10), baths and sqft. Why are the features "
   "standardized with StandardScaler before K-Means runs?",
   ["K-Means can only read values between 0 and 1",
    "Otherwise price and sqft, with their much larger numbers, would dominate the distance calculation",
    "Scaling removes the outliers and fills in the missing values",
    "Scaling creates the target variable that K-Means needs"],
   "Otherwise price and sqft, with their much larger numbers, would dominate the distance calculation",
   "K-Means groups by distance, and distance is driven by the features with the biggest numbers. Lab 9: "
   "'Standardization avoids giving larger-scale variables (like price) more influence.' After scaling, every "
   "feature counts about equally.",
   source="Week 9 lab", skills=("cluster",),
   traps={"K-Means can only read values between 0 and 1":
          "K-Means accepts any numbers. And StandardScaler produces mean 0 and standard deviation 1, not a 0-to-1 range.",
          "Scaling removes the outliers and fills in the missing values":
          "Scaling only changes the units. Outliers are still outliers and missing values are still missing; "
          "Lab 9 handles those in a separate cleaning step.",
          "Scaling creates the target variable that K-Means needs":
          "K-Means has no target variable at all."})

FQ("F9-10", C, "W9",
   "Assignment 9 follows K-Means with a Gaussian Mixture Model (GMM) using the same number of clusters. What does "
   "the GMM give you that K-Means does not?",
   ["A probability of belonging to each cluster (soft clustering) instead of one hard label per point",
    "A target variable, which turns the problem into supervised learning",
    "The best number of clusters, so k no longer has to be chosen",
    "Clusters that are guaranteed to be the same size"],
   "A probability of belonging to each cluster (soft clustering) instead of one hard label per point",
   "Assignment 9: 'soft clustering deals with probabilities, not labels,' and 'GMM lets us capture uncertainty - "
   "useful if customers behave similarly across groups.' K-Means is hard clustering: every point gets exactly one "
   "cluster.",
   source="Assignment 9 (hotels); Final review page: Gaussian (GMM)", skills=("cluster",),
   traps={"A target variable, which turns the problem into supervised learning":
          "GMM is still unsupervised. Nothing is labeled and nothing is predicted.",
          "The best number of clusters, so k no longer has to be chosen":
          "You still choose the number of clusters (components) yourself; the assignment reuses the k from K-Means.",
          "Clusters that are guaranteed to be the same size":
          "Neither model forces the clusters to be the same size."})

FQ("F9-11", C, "W9",
   "Which statement correctly compares K-Means and Gaussian Mixture Models (GMM)?",
   ["K-Means is supervised, while GMM is unsupervised",
    "GMM is always the better choice, because probabilities are always more accurate than labels",
    "K-Means handles overlapping, stretched clusters better, while GMM needs round clusters",
    "K-Means is simpler and faster but gives one hard label per point; GMM handles overlapping, stretched "
    "clusters but is more complex to fit and explain"],
   "K-Means is simpler and faster but gives one hard label per point; GMM handles overlapping, stretched "
   "clusters but is more complex to fit and explain",
   "Review page: know the pros and cons of each clustering model. K-Means is easy to run and explain, but every "
   "point is forced into exactly one cluster built around a center. GMM models each cluster as a Gaussian, so "
   "clusters can be elliptical and a point can partly belong to several, at the cost of a more complex model.",
   source="Final review page: cluster models - pros and cons", skills=("cluster",),
   traps={"K-Means is supervised, while GMM is unsupervised":
          "Both are unsupervised; neither uses a target variable.",
          "GMM is always the better choice, because probabilities are always more accurate than labels":
          "No model is always better. When clusters are clean and well separated, K-Means is simpler to run and "
          "easier to explain to a manager.",
          "K-Means handles overlapping, stretched clusters better, while GMM needs round clusters":
          "It is the other way around: K-Means works best on compact, round clusters, and GMM is the one that "
          "handles overlap and stretched shapes."})

FQ("F9-12", C, "W9",
   "Lab 9 creates price_segment with pd.cut(df['price'], bins=[0, 2000, 4000, float('inf')], "
   "labels=['Low', 'Mid', 'High']). How is this different from segmenting with K-Means?",
   ["pd.cut is unsupervised machine learning, while K-Means is supervised",
    "pd.cut finds the cutoffs that minimize WCSS, while K-Means uses fixed cutoffs",
    "pd.cut applies cutoffs the analyst chose for one variable, while K-Means finds groups from the data using "
    "several variables at once",
    "pd.cut needs standardized data, while K-Means does not"],
   "pd.cut applies cutoffs the analyst chose for one variable, while K-Means finds groups from the data using "
   "several variables at once",
   "Lab 9: 'Manual bins based on thresholds offer simple segmentation - useful when business rules exist.' "
   "K-Means is the opposite: no thresholds are given, and the algorithm finds hidden patterns across price, beds, "
   "baths, sqft and location together.",
   source="Week 9 lab", skills=("cluster",),
   traps={"pd.cut is unsupervised machine learning, while K-Means is supervised":
          "pd.cut is not machine learning at all (it just applies your thresholds), and K-Means is unsupervised.",
          "pd.cut finds the cutoffs that minimize WCSS, while K-Means uses fixed cutoffs":
          "Reversed. The analyst types the cutoffs into pd.cut; K-Means is the one that minimizes within-cluster distance.",
          "pd.cut needs standardized data, while K-Means does not":
          "Reversed. Binning one variable needs no scaling; K-Means is the distance-based method that needs it."})

FQ("F9-13", C, "W9",
   "Which statements about K-Means clustering are correct? (Select all that apply)",
   ["Extreme outliers can pull a centroid toward them and distort the clusters",
    "Rows with missing values in the clustering features have to be dropped or filled in first",
    "Clusters built on more than 3 variables are hard to show in a single chart",
    "K-Means gives every point a probability of belonging to each cluster",
    "K-Means needs a labeled target column to learn from"],
   ["Extreme outliers can pull a centroid toward them and distort the clusters",
    "Rows with missing values in the clustering features have to be dropped or filled in first",
    "Clusters built on more than 3 variables are hard to show in a single chart"],
   "Centroids are averages, so extreme values drag them, and K-Means cannot measure a distance to a missing value "
   "(Lab 9 drops incomplete rows and filters extreme prices and sizes before clustering). Lab 9 also notes that "
   "'clusters are difficult to visualize when they are based on more than 3 variables.' Probabilities are GMM's "
   "soft clustering, and no clustering model uses a target.",
   kind="multi", source="Week 9 lab", skills=("cluster",),
   traps={"K-Means gives every point a probability of belonging to each cluster":
          "That is soft clustering with a Gaussian Mixture Model. K-Means is hard clustering: one cluster per point.",
          "K-Means needs a labeled target column to learn from":
          "K-Means is unsupervised. There is no target variable."})

FQ("F9-14", C, "W9",
   "K-Means works out the best number of clusters by itself, so the analyst does not have to choose k.",
   None, "False",
   "k is an input: KMeans(n_clusters=3) forms exactly the number of clusters you ask for. The analyst chooses k by "
   "trying several values and comparing WCSS (the elbow method), the silhouette score and the Davies-Bouldin "
   "index, plus what makes sense for the business.",
   kind="tf", source="Week 9 demo and lab", skills=("cluster",),
   traps={"True": "K-Means never tests different values of k. Whatever number you put in n_clusters is the number "
                  "of clusters you get."})

# ---------------------------------------------------------------------------
# Week 10 - Classification: trees, ensembles, confusion matrix and metrics
# ---------------------------------------------------------------------------
FQ("F10-01", C, "W10",
   "Which business question is a classification problem that a decision tree classifier could answer?",
   ["How many dollars will this customer spend next month?",
    "Will this prospect answer the scheduled sales call, yes or no?",
    "Which natural groups exist among our customers?",
    "What was the total revenue in each region last year?"],
   "Will this prospect answer the scheduled sales call, yes or no?",
   "Lab 10: 'To use classification trees, we need a target variable with a limited number of classes.' Answered "
   "yes/no (AdviseInvest) is a categorical target with two classes. A dollar amount is a regression target, "
   "natural groups are clustering, and last year's totals are descriptive reporting.",
   source="Week 10 lab; Assignment 10 (AdviseInvest)", skills=("trees",),
   traps={"How many dollars will this customer spend next month?":
          "A dollar amount is a continuous number, so this is regression, not classification.",
          "Which natural groups exist among our customers?":
          "No target exists here. Finding natural groups is unsupervised clustering.",
          "What was the total revenue in each region last year?":
          "Summarizing what already happened is descriptive analytics; nothing is being predicted."})

FQ("F10-02", C, "W10",
   "A classification tree predicting churn compares two candidate splits. Split A creates two groups that are each "
   "a 50/50 mix of churners and non-churners. Split B creates one group that is 95% churners and another that is "
   "90% non-churners. Which split does the tree choose, and why?",
   ["Split A, because evenly mixed groups have the lowest entropy",
    "Split A, because trees prefer groups with an even balance of classes",
    "Split B, because its groups are purer, so it reduces entropy the most (the highest information gain)",
    "Either one, because a single decision tree picks its splits at random"],
   "Split B, because its groups are purer, so it reduces entropy the most (the highest information gain)",
   "At every node the tree tests the possible splits and keeps the one with the highest information gain, meaning "
   "the biggest drop in entropy (impurity). The best first split becomes the root node at the top; the end nodes "
   "that hold the predictions are the leaves. Lab 10: trees split 'using rules that reduce impurity.'",
   source="Week 10 lab; Final review page: information gain / entropy", skills=("trees",),
   traps={"Split A, because evenly mixed groups have the lowest entropy":
          "A 50/50 mix is the HIGHEST entropy (the most uncertain a group can be), not the lowest. Entropy is 0 "
          "when a group holds only one class.",
          "Split A, because trees prefer groups with an even balance of classes":
          "The tree wants the opposite: groups dominated by one class, because those give confident predictions.",
          "Either one, because a single decision tree picks its splits at random":
          "A single tree evaluates the candidate splits and takes the best one. Randomness belongs to random "
          "forests (random rows and features for each tree)."})

FQ("F10-03", C, "W10",
   "A decision tree with no depth limit scores 99% accuracy on the training data but 78% on the test data. Which "
   "changes are reasonable ways to reduce this overfitting? (Select all that apply)",
   ["Limit the tree's depth, for example max_depth=3",
    "Use a random forest that combines many trees",
    "Let the tree grow even deeper until it fits every training row",
    "Report the training accuracy instead of the test accuracy"],
   ["Limit the tree's depth, for example max_depth=3",
    "Use a random forest that combines many trees"],
   "A big gap between training and test accuracy is the sign of overfitting: the deep tree memorized the training "
   "data. Limiting max_depth makes the tree simpler, and Lab 10 notes that 'a single decision tree can overfit the "
   "training data' while a random forest combines the predictions of many trees. Growing deeper makes it worse, "
   "and hiding the test score fixes nothing.",
   kind="multi", source="Week 10 lab; Final review page: max tree depth", skills=("trees", "build"),
   traps={"Let the tree grow even deeper until it fits every training row":
          "More depth means more memorizing. The gap between training and test accuracy would get wider, not smaller.",
          "Report the training accuracy instead of the test accuracy":
          "That hides the problem instead of fixing it. The test score is the honest estimate of how the model "
          "does on new data."})

FQ("F10-04", C, "W10",
   "Suppose a fitted tree's feature importances (clf.feature_importances_) are sqft 0.62, beds 0.25 and baths "
   "0.13. What does this tell you?",
   ["sqft did the most to reduce impurity in the tree's splits, so it has the most influence on the predictions",
    "The tree classified 62% of the test rows correctly",
    "Each extra square foot raises the predicted class by 0.62",
    "62% of the rows are missing a value for sqft"],
   "sqft did the most to reduce impurity in the tree's splits, so it has the most influence on the predictions",
   "Lab 10: 'Tree plots explain the model's logic. Feature importance shows what drives predictions.' The "
   "importances are shares that add up to 1; a bigger share means the feature's splits removed more impurity. "
   "They show how much a feature matters, not in which direction.",
   source="Week 10 lab", skills=("trees",),
   traps={"The tree classified 62% of the test rows correctly":
          "That would be accuracy, which comes from accuracy_score(y_test, y_pred), not from the importances.",
          "Each extra square foot raises the predicted class by 0.62":
          "That is how you read a regression coefficient. Importances have no direction and no 'per unit' meaning.",
          "62% of the rows are missing a value for sqft":
          "Importances say nothing about missing data."})

FQ("F10-05", C, "W10",
   "Lab 10 asks which model is easiest to explain to a landlord: the decision tree, the random forest or the "
   "gradient boosting model. Which answer is best?",
   ["The random forest, because 200 trees give 200 separate explanations",
    "The gradient boosting model, because each tree corrects the one before it",
    "All three are equally easy to explain, because all of them are built from trees",
    "The single decision tree, because its if-then rules can be plotted and followed from top to bottom"],
   "The single decision tree, because its if-then rules can be plotted and followed from top to bottom",
   "A single tree can be drawn with plot_tree and read as a short list of if-then rules ('tree plots explain the "
   "model's logic'). Random forests and boosted models combine many trees, which often predicts better but can no "
   "longer be followed by hand. That is the usual tradeoff: accuracy vs. interpretability.",
   source="Week 10 lab (reflection question)", skills=("trees",),
   traps={"The random forest, because 200 trees give 200 separate explanations":
          "Nobody can read 200 trees and their vote. More trees usually means better predictions but a harder explanation.",
          "The gradient boosting model, because each tree corrects the one before it":
          "A chain of 100 trees that each fix earlier errors is the hardest of the three to walk through.",
          "All three are equally easy to explain, because all of them are built from trees":
          "One tree is readable; hundreds of combined trees are not."})

FQ("F10-06", C, "W10",
   "How does a random forest build and combine its trees (bagging)?",
   ["It grows one very deep tree and then removes the weakest branches",
    "It builds trees one after another, each one trained to fix the errors of the tree before it",
    "It builds many trees independently, each on a random sample of the rows and features, and combines them by "
    "majority vote",
    "It builds one tree for each feature and keeps only the most accurate tree",
    NONE],
   "It builds many trees independently, each on a random sample of the rows and features, and combines them by "
   "majority vote",
   "Bagging = bootstrap aggregating: each tree sees a different random sample of the data (and random subsets of "
   "the features), so the trees make different mistakes. Voting (or averaging) across them cancels much of the "
   "overfitting of any single tree. Lab 10: 'A random forest combines predictions from many decision trees.'",
   source="Week 10 lab; Final review page: bagging (Random Forest)", skills=("trees",),
   traps={"It grows one very deep tree and then removes the weakest branches":
          "That describes pruning a single tree, not an ensemble of many trees.",
          "It builds trees one after another, each one trained to fix the errors of the tree before it":
          "That is boosting (GradientBoostingClassifier). In a random forest the trees are independent of each other.",
          "It builds one tree for each feature and keeps only the most accurate tree":
          "A forest keeps ALL of its trees and lets them vote; it does not pick one winner."})

FQ("F10-07", C, "W10",
   "Which statement describes gradient boosting (GradientBoostingClassifier in Lab 10)?",
   ["Trees are built one at a time, and each new tree focuses on the errors made by the earlier trees",
    "Many independent trees are trained on random samples of the data and then vote",
    "One tree is grown with no depth limit so that it fits the training data exactly",
    "A single tree is trained 100 times on the same data and the results are averaged"],
   "Trees are built one at a time, and each new tree focuses on the errors made by the earlier trees",
   "Lab 10: 'Unlike a random forest, which builds many independent trees, gradient boosting builds trees one at a "
   "time. Each new tree focuses on improving errors made by the earlier trees.' It is powerful but 'may require "
   "careful tuning to avoid overfitting.'",
   source="Week 10 lab; Final review page: boosting", skills=("trees",),
   traps={"Many independent trees are trained on random samples of the data and then vote":
          "That is bagging, the random forest approach. Boosted trees depend on each other; forest trees do not.",
          "One tree is grown with no depth limit so that it fits the training data exactly":
          "That is just one overfit decision tree, not an ensemble.",
          "A single tree is trained 100 times on the same data and the results are averaged":
          "Training the same tree on the same data gives the same tree every time, so averaging would change nothing."})

FQ("F10-08", C, "W10",
   "Lab 10 compares a gradient boosting model with learning_rate=0.1 and 100 trees against a 'slow' version with "
   "learning_rate=0.05 and 200 trees. What is the tradeoff of a smaller learning rate?",
   ["Each tree makes a bigger correction, so fewer trees are needed",
    "The trees stop depending on each other, so the model becomes a random forest",
    "The model no longer needs a test set, because it cannot overfit",
    "Each tree makes a smaller correction, so more trees (and more training time) are needed to reach the same fit"],
   "Each tree makes a smaller correction, so more trees (and more training time) are needed to reach the same fit",
   "The learning rate sets how much each new tree is allowed to change the prediction. Small steps learn more "
   "gradually, so a smaller learning rate is paired with more trees (0.05 with 200 instead of 0.1 with 100). The "
   "cost is longer training; the hoped-for benefit is a model that generalizes a little better.",
   source="Week 10 lab (reflection question)", skills=("trees", "build"),
   traps={"Each tree makes a bigger correction, so fewer trees are needed":
          "Reversed. A smaller learning rate shrinks each tree's contribution, which is why the lab doubles the "
          "number of trees.",
          "The trees stop depending on each other, so the model becomes a random forest":
          "Boosting is sequential at any learning rate; each tree still works on the earlier trees' errors.",
          "The model no longer needs a test set, because it cannot overfit":
          "Any model can overfit, and every model still has to be checked on unseen data."})

FQ("F10-09", C, "W10",
   "A fraud model (positive class = fraud) flags a transaction as fraud, but the transaction was actually "
   "legitimate. Which cell of the confusion matrix does it fall in?",
   ["True positive", "False positive", "True negative", "False negative"],
   "False positive",
   "The second word is what the model PREDICTED (positive = fraud); the first word says whether that prediction "
   "was right. It predicted fraud and was wrong, so it is a false positive (a false alarm). A false negative "
   "would be real fraud that the model called legitimate.",
   source="Final review page: confusion matrix", skills=("metrics",),
   traps={"True positive": "A true positive is a fraud prediction that really was fraud.",
          "True negative": "A true negative is a legitimate transaction correctly predicted as legitimate.",
          "False negative": "A false negative is the opposite mistake: real fraud that the model predicted as "
                            "legitimate (a miss)."})

FQ("F10-10", C, "W10",
   "Only 2% of a bank's transactions are fraud. A model that labels EVERY transaction as legitimate scores 98% "
   "accuracy. What does this show?",
   ["Accuracy can mislead on unbalanced data: the score looks great, but the model catches no fraud at all",
    "The model is excellent and ready to be deployed",
    "Accuracy is the most reliable metric when one class is rare",
    "The model is overfitting to the fraud cases"],
   "Accuracy can mislead on unbalanced data: the score looks great, but the model catches no fraud at all",
   "With unbalanced classes, always guessing the majority class already gives high accuracy, so accuracy alone "
   "says little (this limitation is on the review page). Here recall for fraud is 0: none of the fraud is caught. "
   "Check the confusion matrix, precision, recall and F1 instead.",
   source="Final review page: accuracy and its limitation for unbalanced data", skills=("metrics",),
   traps={"The model is excellent and ready to be deployed":
          "It never predicts fraud, so it finds zero fraud cases. Its recall for the class the bank cares about is 0.",
          "Accuracy is the most reliable metric when one class is rare":
          "The opposite: a rare class is exactly when accuracy is least trustworthy.",
          "The model is overfitting to the fraud cases":
          "An overfit model memorizes the training data. This model has learned nothing about fraud; it ignores "
          "that class completely."})

FQ("F10-11", C, "W10",
   "A model predicts which prospects will answer a sales call. On 200 test prospects it gets TP = 60, FP = 20, "
   "FN = 40 and TN = 80. What is its PRECISION?",
   ["0.60 (60 / 100)", "0.70 (140 / 200)", "0.75 (60 / 80)", "0.30 (60 / 200)"],
   "0.75 (60 / 80)",
   "Precision = TP / (TP + FP) = 60 / (60 + 20) = 0.75: of the 80 prospects the model said would answer, 60 "
   "really did. For AdviseInvest, low precision means paying agents for calls nobody answers. (Recall here is "
   "60 / 100 = 0.60 and accuracy is 140 / 200 = 0.70.)",
   source="Final review page: precision / recall / F-1", skills=("metrics",),
   traps={"0.60 (60 / 100)": "That is RECALL: TP / (TP + FN) = 60 / 100, the share of the real answerers that the "
                             "model found.",
          "0.70 (140 / 200)": "That is ACCURACY: all correct predictions (60 + 80) out of 200.",
          "0.30 (60 / 200)": "That divides the true positives by all 200 prospects, which is not precision. "
                             "Precision divides by the predicted positives only (TP + FP = 80)."})

FQ("F10-12", C, "W10",
   "A fraud model is tested on 1,000 transactions: TP = 30 (fraud caught), FN = 20 (fraud missed), FP = 10 "
   "(legitimate but flagged) and TN = 940. What is its RECALL for fraud?",
   ["0.97 (970 / 1,000)", "0.75 (30 / 40)", "0.03 (30 / 1,000)", "0.60 (30 / 50)"],
   "0.60 (30 / 50)",
   "Recall = TP / (TP + FN) = 30 / (30 + 20) = 0.60: the model caught 30 of the 50 real fraud cases. Notice that "
   "accuracy is 97% even though 40% of the fraud slipped through, which is why accuracy alone is not enough on "
   "unbalanced data.",
   source="Final review page: precision / recall / F-1", skills=("metrics",),
   traps={"0.97 (970 / 1,000)": "That is ACCURACY: (30 + 940) / 1,000. It looks great only because fraud is rare.",
          "0.75 (30 / 40)": "That is PRECISION: TP / (TP + FP) = 30 / 40, the share of flagged transactions that "
                            "really were fraud.",
          "0.03 (30 / 1,000)": "That divides by every transaction. Recall divides by the real fraud cases only "
                               "(TP + FN = 50)."})

FQ("F10-13", C, "W10",
   "Match each classification metric to what it measures.",
   None, None,
   "Accuracy = (TP + TN) / all predictions. Precision = TP / (TP + FP). Recall = TP / (TP + FN). F1 combines "
   "precision and recall, so it is low if either one is low. AUC summarizes the ROC curve: 0.5 is random guessing "
   "and 1.0 is perfect.",
   kind="match", source="Final review page: classification metrics", skills=("metrics",),
   pairs=[("Accuracy", "The share of all predictions that were correct"),
          ("Precision", "Of the cases predicted positive, the share that really were positive"),
          ("Recall", "Of the cases that really were positive, the share the model found"),
          ("F1 score", "One number that balances precision and recall (their harmonic mean)"),
          ("AUC", "Area under the ROC curve: how well the model ranks positives above negatives across all thresholds")])

FQ("F10-14", C, "W10",
   "A classifier's ROC curve has an AUC (area under the curve) of 0.50. What does that mean?",
   ["The model is perfect, because 0.50 is the best possible AUC",
    "The model separates the two classes no better than random guessing",
    "Exactly half of the model's positive predictions are correct (precision = 0.50)",
    "The model finds half of the real positive cases (recall = 0.50)"],
   "The model separates the two classes no better than random guessing",
   "The ROC curve plots the true positive rate against the false positive rate at every possible cutoff, and AUC "
   "is the area under it. 0.5 = no better than a coin flip, 1.0 = perfect separation. Because it covers all "
   "thresholds, AUC measures how well the model ranks positives above negatives, not the result at one cutoff.",
   source="Final review page: AUC of ROC curve", skills=("metrics",),
   traps={"The model is perfect, because 0.50 is the best possible AUC":
          "The best possible AUC is 1.0. A value of 0.5 is the random-guessing benchmark.",
          "Exactly half of the model's positive predictions are correct (precision = 0.50)":
          "Precision is measured at ONE cutoff from the confusion matrix. AUC is not precision; it summarizes all cutoffs.",
          "The model finds half of the real positive cases (recall = 0.50)":
          "Recall is also a single-cutoff number. An AUC of 0.5 says the model's scores do not rank positives "
          "above negatives at all."})

FQ("F10-15", C, "W10",
   "A bank says that MISSING a fraudulent transaction costs far more than double-checking a legitimate one. Which "
   "metric for the fraud class should it watch most closely?",
   ["Precision", "Accuracy", "Recall", "Davies-Bouldin index"],
   "Recall",
   "A missed fraud is a false negative, and recall = TP / (TP + FN) is the metric that drops when false negatives "
   "rise. If false alarms were the expensive mistake (for example, paying agents to call prospects who never "
   "answer), precision would be the one to watch. Pick the metric that matches the costly error.",
   source="Final review page: precision / recall", skills=("metrics",),
   traps={"Precision": "Precision punishes false alarms (legitimate transactions flagged as fraud), which the bank "
                       "says is the cheaper mistake.",
          "Accuracy": "Fraud is rare, so accuracy stays high even when most of the fraud is missed.",
          "Davies-Bouldin index": "That scores clustering solutions. It has nothing to do with a classifier's errors."})

FQ("F10-16", C, "W10",
   "Suppose 55% of the prospects in a call dataset answered the phone. A decision tree scores 57% accuracy on the "
   "test set. What is the right way to read that result?",
   ["It barely beats the baseline: predicting 'answers' for everyone would already be right about 55% of the time",
    "Any accuracy above 50% shows the model is ready to deploy",
    "The model is overfit, because 57% is higher than 55%",
    "The model's precision must also be 57%"],
   "It barely beats the baseline: predicting 'answers' for everyone would already be right about 55% of the time",
   "Always compare a classifier with the baseline (the majority class, or base probability). Assignment 10 says "
   "the tree's accuracy 'should be better than the base probability' of answering. Two points above a 55% "
   "baseline is a very small gain.",
   source="Assignment 10 (AdviseInvest): baseline", skills=("metrics",),
   traps={"Any accuracy above 50% shows the model is ready to deploy":
          "50% only matters when the classes are perfectly balanced. The bar to beat is the majority-class rate, here 55%.",
          "The model is overfit, because 57% is higher than 55%":
          "Overfitting is judged by comparing TRAINING accuracy with TEST accuracy, not test accuracy with the baseline.",
          "The model's precision must also be 57%":
          "Accuracy and precision are different calculations and rarely match. Precision needs the confusion matrix."})

FQ("F10-17", C, "W10",
   "AdviseInvest earns $75 on each true positive (a $100 sale minus $25 of agent time) and loses $25 on each "
   "false positive (agent time spent on a call nobody answers). The calls a model recommends produce TP = 200 "
   "and FP = 100. What is the profit?",
   ["$10,000", "$12,500", "$15,000", "$17,500"],
   "$12,500",
   "Profit = TP x 75 - FP x 25 = 200 x 75 - 100 x 25 = 15,000 - 2,500 = $12,500 (the Assignment 10 formula). True "
   "negatives and false negatives add nothing here, because no call is made to those prospects.",
   source="Assignment 10 (AdviseInvest): profit", skills=("metrics",),
   traps={"$10,000": "That nets the counts first (200 - 100) and multiplies by $100. Each outcome has its own "
                     "value: +75 for a true positive and -25 for a false positive.",
          "$15,000": "That counts only the true positives (200 x 75) and forgets the $2,500 lost on the 100 false positives.",
          "$17,500": "That ADDS the false-positive cost. Wasted calls are a loss, so the $2,500 is subtracted."})

FQ("F10-18", C, "W10",
   "Assignment 10 asks why a business might select a model with slightly LOWER accuracy. Which is the best reason?",
   ["Lower accuracy proves the model is not overfit",
    "Accuracy only matters for regression models",
    "A lower-accuracy model must have been trained on more data",
    "Accuracy counts every mistake the same, but false positives and false negatives cost the business different "
    "amounts, so another model can earn more profit"],
   "Accuracy counts every mistake the same, but false positives and false negatives cost the business different "
   "amounts, so another model can earn more profit",
   "Assignment 10: 'Accuracy is useful, but AdviseInvest ultimately cares about staffing and profit.' With a true "
   "positive worth +75 and a false positive costing -25, the model with the best mix of errors (the highest "
   "profit) can beat the model with the most correct predictions. A simpler model that is easier to explain can "
   "be another good reason.",
   source="Assignment 10 (AdviseInvest)", skills=("metrics",),
   traps={"Lower accuracy proves the model is not overfit":
          "Overfitting shows up as a gap between training and test accuracy. A lower score by itself proves nothing.",
          "Accuracy only matters for regression models":
          "Accuracy is a classification metric. Regression uses R-squared, RMSE and MAE.",
          "A lower-accuracy model must have been trained on more data":
          "Accuracy does not tell you how much data was used."})

# ---------------------------------------------------------------------------
# Building models - split, leakage, cross-validation, bias-variance, regularization, tuning
# ---------------------------------------------------------------------------
FQ("FM-01", C, "MB",
   "Which sequence is the correct order for building and checking a supervised model?",
   ["Fit the model on all the data, evaluate on that same data, then split off a test set",
    "Predict on the test set, fit the model on the test set, then evaluate on the training set",
    "Split into training and test sets, fit the model on the training set, predict on the test set, then "
    "evaluate the predictions",
    "Evaluate the predictions, predict on the test set, fit the model, then choose the target variable"],
   "Split into training and test sets, fit the model on the training set, predict on the test set, then "
   "evaluate the predictions",
   "Every supervised lab follows the same steps: choose the target (y) and the features (X), train_test_split, "
   "model.fit(X_train, y_train), y_pred = model.predict(X_test), then score y_pred against y_test (accuracy, "
   "confusion matrix, R-squared and so on). The model must never learn from the rows it is graded on.",
   source="Final review page: steps in supervised learning", skills=("build",),
   traps={"Fit the model on all the data, evaluate on that same data, then split off a test set":
          "If the model is graded on rows it trained on, the score is inflated and says nothing about new data.",
          "Predict on the test set, fit the model on the test set, then evaluate on the training set":
          "The test set is only for predicting and scoring. Fitting on it defeats its purpose."})

FQ("FM-02", C, "MB",
   "Why is part of the data held out as a test set instead of training the model on every row?",
   ["To check how well the model performs on data it has never seen",
    "To give the model more examples to learn from",
    "To raise the model's accuracy on the training data",
    "To remove the outliers from the training data"],
   "To check how well the model performs on data it has never seen",
   "Lab 10: 'Train/test splitting ensures our model is evaluated on unseen data.' The goal is a model that "
   "generalizes to new cases, and the only honest way to estimate that is to score it on rows that were kept out "
   "of training.",
   source="Week 10 lab; Final review page: training + testing split", skills=("build",),
   traps={"To give the model more examples to learn from":
          "Holding rows out gives the model FEWER rows to learn from. That is the price of an honest evaluation.",
          "To raise the model's accuracy on the training data":
          "The split does not improve training accuracy. It exists to measure performance on unseen data.",
          "To remove the outliers from the training data":
          "The split is random; it does not look for or remove outliers."})

FQ("FM-03", C, "MB",
   "In train_test_split(X, y, test_size=0.2, random_state=42, stratify=y), what does stratify=y do?",
   ["Sorts the rows by the target before splitting",
    "Standardizes the features to mean 0 and standard deviation 1",
    "Makes the training set and the test set the same size",
    "Keeps the same class balance in both the training set and the test set"],
   "Keeps the same class balance in both the training set and the test set",
   "Lab 10: 'Stratify tells the split to preserve the same class balance in both the training and testing "
   "datasets.' With a rare class (10% fraud), a plain random split could leave the test set with too few fraud "
   "cases; stratifying keeps 10% in each set.",
   source="Week 10 lab", skills=("build",),
   traps={"Sorts the rows by the target before splitting":
          "Nothing is sorted. The split is still random, just balanced within each class.",
          "Standardizes the features to mean 0 and standard deviation 1":
          "That is StandardScaler, a separate step.",
          "Makes the training set and the test set the same size":
          "Size is set by test_size (0.2 = 20% test, 80% training). stratify is about class proportions, not set sizes."})

FQ("FM-04", C, "MB",
   "Which of these are examples of data leakage? (Select all that apply)",
   ["Using AdviseInvest's Product column, which is only known after the call, to predict whether a prospect will answer",
    "Adding price as a feature when the target, affordable, was created from price",
    "Fitting the StandardScaler on all the rows before the train/test split",
    "Using stratify=y so both sets keep the same class balance",
    "Setting random_state=42 so the split can be reproduced"],
   ["Using AdviseInvest's Product column, which is only known after the call, to predict whether a prospect will answer",
    "Adding price as a feature when the target, affordable, was created from price",
    "Fitting the StandardScaler on all the rows before the train/test split"],
   "Leakage means the model gets information it would not have when the real prediction is made, or information "
   "from the test set. Product is only filled in after a call happens, price literally defines affordable (the "
   "Lab 10 reflection question), and a scaler fit on every row lets the test data shape the training step (Labs "
   "11 and 12 fit the scaler on the training data only). Stratifying and setting a random seed leak nothing.",
   kind="multi", source="Assignment 10; Week 10 lab; Week 11 and 12 labs", skills=("build",),
   traps={"Using stratify=y so both sets keep the same class balance":
          "Stratifying only controls how rows are divided between the two sets. No information about the answers "
          "reaches the model.",
          "Setting random_state=42 so the split can be reproduced":
          "A random seed just makes the same split happen every time the code runs."})

FQ("FM-05", C, "MB",
   "A churn model's test accuracy jumps from 81% to 99.8% after a column called cancellation_reason is added as a "
   "feature. What is the most likely explanation?",
   ["The model finally has enough features to generalize well",
    "Data leakage: the column is only filled in after a customer has already churned, so it gives away the answer",
    "Underfitting: the model has become too simple",
    "The test set became smaller when the column was added"],
   "Data leakage: the column is only filled in after a customer has already churned, so it gives away the answer",
   "A score that is suddenly too good to be true is the classic sign of leakage. A cancellation reason only "
   "exists for customers who already left, so the model is reading the answer instead of predicting it, and that "
   "information will not exist when predicting for current customers. It is the same problem as AdviseInvest's "
   "Product column.",
   source="Final review page: data leakage; Assignment 10", skills=("build",),
   traps={"The model finally has enough features to generalize well":
          "Real improvements are rarely this dramatic. A near-perfect score from one new column should make you "
          "ask when that column's value becomes known.",
          "Underfitting: the model has become too simple":
          "An underfit model scores LOW on both training and test data. This one scores almost perfectly."})

FQ("FM-06", C, "MB",
   "How does 5-fold cross-validation work?",
   ["The data is divided into 5 parts; the model is trained 5 times, each time tested on a different part, and "
    "the 5 scores are averaged",
    "The model is trained once and then tested 5 times on the same test set",
    "The data is grouped into 5 clusters and one model is trained per cluster",
    "Five different algorithms are trained and the most accurate one is kept"],
   "The data is divided into 5 parts; the model is trained 5 times, each time tested on a different part, and "
   "the 5 scores are averaged",
   "In k-fold cross-validation the data is cut into k folds. Each fold takes one turn as the test set while the "
   "model trains on the other k-1 folds, so every row is used for testing exactly once, and the k scores are "
   "averaged. (LassoCV(cv=5) in Lab 11 uses 5 folds this way to choose its penalty.)",
   source="Final review page: cross-validation, k-fold", skills=("build",),
   traps={"The model is trained once and then tested 5 times on the same test set":
          "Testing on the same rows 5 times gives the same score 5 times. In k-fold the held-out part changes every round.",
          "The data is grouped into 5 clusters and one model is trained per cluster":
          "Folds are random slices of the rows, not clusters. K-Means is not involved.",
          "Five different algorithms are trained and the most accurate one is kept":
          "That is comparing models. Cross-validation is a way to SCORE one model more reliably."})

FQ("FM-07", C, "MB",
   "Why use k-fold cross-validation instead of relying on a single train/test split?",
   ["It guarantees that the model will not overfit",
    "It trains faster, because the model is only fit once",
    "It gives a more reliable estimate of performance, because the score does not depend on one lucky or unlucky split",
    "It removes the need for a target variable",
    NONE],
   "It gives a more reliable estimate of performance, because the score does not depend on one lucky or unlucky split",
   "One split can happen to put easy or hard rows in the test set. Cross-validation tests on every part of the "
   "data in turn and averages the scores, so the estimate of how the model generalizes is more stable. That also "
   "makes it a good way to compare hyperparameter settings.",
   source="Final review page: CV basics - why used?", skills=("build",),
   traps={"It guarantees that the model will not overfit":
          "Cross-validation measures performance more reliably; it does not stop a model from overfitting. It "
          "helps you SEE overfitting.",
          "It trains faster, because the model is only fit once":
          "It is slower: the model is fit k times instead of once.",
          "It removes the need for a target variable":
          "It is still supervised evaluation; each fold's predictions are compared with the known target."})

FQ("FM-08", C, "MB",
   "Which statement best describes the bias-variance tradeoff?",
   ["Bias and variance always fall together, so the most complex model is always the best",
    "Bias is the error on the test set, and variance is the error on the training set",
    "Bias only affects classification models, and variance only affects regression models",
    "Models that are too simple miss real patterns (high bias), models that are too complex chase noise in the "
    "training data (high variance), and the goal is the balance that works best on new data"],
   "Models that are too simple miss real patterns (high bias), models that are too complex chase noise in the "
   "training data (high variance), and the goal is the balance that works best on new data",
   "Bias is error from a model too simple to capture the pattern (underfitting). Variance is error from a model so "
   "flexible that it changes with every quirk of the training sample (overfitting). Reducing one tends to raise "
   "the other, which is why it is a tradeoff: you look for the level of complexity that generalizes best.",
   source="Final review page: bias-variance tradeoff", skills=("build",),
   traps={"Bias and variance always fall together, so the most complex model is always the best":
          "They move in opposite directions as complexity changes. That is why it is called a tradeoff.",
          "Bias is the error on the test set, and variance is the error on the training set":
          "Both are sources of error on new data. High bias shows up as poor scores on BOTH training and test "
          "data; high variance shows up as a big gap between them.",
          "Bias only affects classification models, and variance only affects regression models":
          "Both apply to every kind of supervised model."})

FQ("FM-09", C, "MB",
   "A team raises a tree's max_depth step by step from 2 to 20. Training accuracy keeps rising, while test "
   "accuracy rises at first and then falls. In bias-variance terms, what is happening as the tree gets more complex?",
   ["Bias increases and variance decreases, so the tree is underfitting more and more",
    "Bias decreases but variance increases, so the deeper trees start to overfit",
    "Bias and variance both decrease, so the deepest tree is the best choice",
    "Bias and variance stay the same; only the training time changes"],
   "Bias decreases but variance increases, so the deeper trees start to overfit",
   "Review page: 'as complexity increases, bias decreases but variance increases (as overfitting occurs).' A "
   "deeper tree can fit the training data more closely (less bias) but starts memorizing noise (more variance), "
   "so test accuracy peaks and then drops. The best max_depth is near that peak.",
   source="Final review page: understanding how to improve prediction", skills=("build", "trees"),
   traps={"Bias increases and variance decreases, so the tree is underfitting more and more":
          "Reversed. That is what happens when a model gets SIMPLER, not more complex.",
          "Bias and variance both decrease, so the deepest tree is the best choice":
          "If both fell, test accuracy would keep rising. It falls because variance is growing."})

FQ("FM-10", C, "MB",
   "A model scores 98% accuracy on the training data and 71% on the test data. Using the definitions from "
   "Assignment 10, the model is:",
   ["Overfit: training accuracy is much higher than test accuracy",
    "Underfit: both training and test accuracy are low",
    "Balanced: the two accuracies are fairly close",
    "Unsupervised: the model did not use the target"],
   "Overfit: training accuracy is much higher than test accuracy",
   "Assignment 10: 'Overfit: Training accuracy is much higher than test accuracy. Underfit: Both training and test "
   "accuracy are low. Balanced: fairly close and test accuracy meaningfully better than the baseline.' A 27-point "
   "gap means the model memorized the training data and does not generalize.",
   source="Assignment 10 (overfit check)", skills=("build",),
   traps={"Underfit: both training and test accuracy are low":
          "Underfit models are weak everywhere. This one is nearly perfect on the training data.",
          "Balanced: the two accuracies are fairly close":
          "98% and 71% are far apart. Balanced means the two scores are close."})

FQ("FM-11", C, "MB",
   "The baseline (majority class) for a dataset is 55%. A tree with max_depth=1 scores 56% on the training data "
   "and 55% on the test data. Which description fits best?",
   ["Overfit: the model memorized the training data",
    "Leakage: the model has seen the test answers",
    "Underfit: the model is too simple, so it scores low on both training and test data",
    "Balanced: the scores are close, so the model generalizes well and is ready to use"],
   "Underfit: the model is too simple, so it scores low on both training and test data",
   "Assignment 10: 'Underfit: Both training and test accuracy are low.' The two scores are close, but 'balanced' "
   "also requires test accuracy to be meaningfully better than the baseline, and this model is no better than "
   "guessing the majority class. A one-split tree has high bias; let it be more complex (a larger max_depth).",
   source="Assignment 10 (overfit check)", skills=("build",),
   traps={"Overfit: the model memorized the training data":
          "An overfit model would score much higher on training than on test. Here both are equally low.",
          "Leakage: the model has seen the test answers":
          "Leakage makes scores suspiciously HIGH, not stuck at the baseline.",
          "Balanced: the scores are close, so the model generalizes well and is ready to use":
          "Close scores are only half of 'balanced.' The test accuracy also has to clearly beat the baseline, "
          "and 55% only equals it."})

FQ("FM-12", C, "MB",
   "A model that generalizes well performs about as well on new, unseen data as it did on the data it was trained on.",
   None, "True",
   "Generalization is the whole goal of supervised learning: the patterns the model learned should hold for new "
   "cases, not just the training rows. That is why models are judged on a held-out test set (or with "
   "cross-validation), and why a large gap between training and test scores signals overfitting.",
   kind="tf", source="Final review page: generalization", skills=("build",),
   traps={"False": "This is the definition of generalizing well. A model that only does well on its training data "
                   "has overfit."})

FQ("FM-13", C, "MB",
   "What does regularization do to a model?",
   ["It adds more features so the model can fit the training data more closely",
    "It adds a penalty for complexity, which discourages overfitting",
    "It removes the rows with missing values before training",
    "It shuffles the rows before the train/test split",
    NONE],
   "It adds a penalty for complexity, which discourages overfitting",
   "Review page: regularization is 'adding a penalty for overfitting / model getting too complex.' The penalty "
   "pushes the model toward a simpler solution that generalizes better, for example Lasso (L1) and Ridge (L2) "
   "shrinking regression coefficients. More regularization = a simpler model (less variance, more bias).",
   source="Final review page: regularization", skills=("build",),
   traps={"It adds more features so the model can fit the training data more closely":
          "That makes the model MORE complex and more likely to overfit. Regularization pushes the other way.",
          "It removes the rows with missing values before training":
          "That is data cleaning, done before modeling.",
          "It shuffles the rows before the train/test split":
          "Shuffling is part of splitting the data; it puts no limit on the model's complexity."})

FQ("FM-14", C, "MB",
   "Which of these is NOT a hyperparameter (a setting the analyst chooses before training)?",
   ["max_depth of a decision tree",
    "C in a support vector machine",
    "K, the number of neighbors in KNN",
    "The coefficients (betas) of a linear regression"],
   "The coefficients (betas) of a linear regression",
   "Hyperparameters are set by the analyst before fit() and control how the model learns: max_depth, n_estimators, "
   "learning_rate, C, K. Parameters such as regression coefficients, a tree's split points or a neural network's "
   "weights are learned FROM the data during fit(). (test_size and random_state belong to train_test_split; they "
   "control the split, not a model.)",
   source="Final review page: model tuning, hyperparameters", skills=("build",),
   traps={"max_depth of a decision tree":
          "You type max_depth=3 yourself before training, so it is a hyperparameter.",
          "C in a support vector machine":
          "C is chosen before training (C=1.0 in the Week 12 demo), so it is a hyperparameter.",
          "K, the number of neighbors in KNN":
          "The number of neighbors is picked by the analyst, not learned, so it is a hyperparameter."})

FQ("FM-15", C, "MB",
   "What is the best way to choose a value for a hyperparameter such as max_depth?",
   ["Try several values and compare how each performs on data the model was not trained on, for example with "
    "cross-validation",
    "Pick the value that gives the highest accuracy on the training data",
    "Always use the largest value, because a more complex model is always more accurate",
    "Let the model learn the value from the data when fit() runs"],
   "Try several values and compare how each performs on data the model was not trained on, for example with "
   "cross-validation",
   "Hyperparameter tuning means trying different settings (max_depth 3 vs unlimited, C of 0.1 / 1 / 10, 50 vs 200 "
   "trees) and keeping the one that generalizes best. The comparison must use data held out from training; "
   "cross-validation is the standard tool. Training accuracy cannot be the judge, because it always rewards the "
   "most complex setting.",
   source="Final review page: model tuning", skills=("build",),
   traps={"Pick the value that gives the highest accuracy on the training data":
          "Training accuracy keeps rising as the model gets more complex, so this rule always picks the most "
          "overfit setting.",
          "Always use the largest value, because a more complex model is always more accurate":
          "More complexity lowers bias but raises variance. Past some point the model overfits and does worse on new data.",
          "Let the model learn the value from the data when fit() runs":
          "fit() learns parameters (splits, coefficients, weights). Hyperparameters are fixed before fit() runs, "
          "which is why they have to be tuned from outside."})

FQ("FM-16", C, "MB",
   "Match each model-building term to its definition.",
   None, None,
   "Overfitting = too complex, memorizes (high variance). Underfitting = too simple, misses the pattern (high "
   "bias). Leakage = information the model should not have. Cross-validation = a more reliable way to score a "
   "model. Regularization = a penalty that keeps the model simple enough to generalize.",
   kind="match", source="Final review page: steps in supervised learning; improving prediction", skills=("build",),
   pairs=[("Overfitting", "The model memorizes the training data, noise included, and does worse on new data"),
          ("Underfitting", "The model is too simple, so it scores poorly on both training and test data"),
          ("Data leakage", "The model is given information it would not have when the real prediction is made"),
          ("Cross-validation", "The data is split into k folds and each fold takes a turn as the test set"),
          ("Regularization", "A penalty on complexity is added to keep the model from overfitting")])

# ---------------------------------------------------------------------------
# FINAL content: final_concepts_b.py
# ---------------------------------------------------------------------------
# FINAL concept drills, part B: Week 11 regression, Week 12 Naive Bayes / SVM / neural nets, Week 13 text, Week 14 APIs & LLMs
C = "Concepts"

# ---------------------------------------------------------------------------
# Week 11 - Regression: linear, logistic, K-NN, R2 / RMSE / MSE / MAE, L1 / L2
# ---------------------------------------------------------------------------
FQ("F11-01", C, "W11",
   "Which business question is a job for LINEAR REGRESSION rather than a classification model?",
   ["Will this customer cancel next month - yes or no?",
    "What nightly price should we expect this Airbnb listing to charge?",
    "Is this incoming email spam or not spam?",
    "Will this hotel booking be canceled or kept?"],
   "What nightly price should we expect this Airbnb listing to charge?",
   "Linear regression predicts a continuous NUMBER. Week 11 used it for exactly that: next-day stock price in the "
   "demo, YearsAtCompany in the lab and Airbnb price in the assignment. The other three have a yes/no target, "
   "which makes them classification problems.",
   skills=("regress",), source="Week 11 demo, lab and assignment",
   traps={"Will this customer cancel next month - yes or no?":
              "Yes/no is a category, so this is classification (for example logistic regression or a tree).",
          "Is this incoming email spam or not spam?":
              "Spam / not spam is a two-class target: classification (the Week 12 Naive Bayes demo).",
          "Will this hotel booking be canceled or kept?":
              "Canceled / kept is a class label (Assignment 12), not an amount on a number scale."})

FQ("F11-02", C, "W11",
   "A linear regression that predicts an Airbnb listing's nightly price has a coefficient of 25 on the feature "
   "bedrooms. What does that coefficient mean?",
   ["Bedrooms explains 25% of the variation in nightly price across the listings",
    "The model's price predictions are off by about $25 on average",
    "Each additional bedroom raises the predicted price by about $25, holding the other features constant",
    "A listing needs 25 bedrooms before its predicted price starts to rise"],
   "Each additional bedroom raises the predicted price by about $25, holding the other features constant",
   "A coefficient (beta) is the change in the prediction for a one-unit increase in that feature while the other "
   "features stay the same. A positive sign means price goes up with bedrooms; a negative sign would mean it goes down.",
   skills=("regress",), source="Final review page: linear models - coefficients / betas",
   traps={"Bedrooms explains 25% of the variation in nightly price across the listings":
              "Share of variation explained is R-squared, a score for the whole model, not one feature's coefficient.",
          "The model's price predictions are off by about $25 on average":
              "The average size of the miss is an error metric (MAE / RMSE), not a coefficient."})

FQ("F11-03", C, "W11",
   "What does fitting a linear regression (model.fit(X_train, y_train)) actually estimate?",
   ["An intercept plus one coefficient (beta) per feature, chosen so the predictions land as close as possible "
    "to the actual values",
    "A set of yes/no splitting rules arranged from a root node down to the leaves",
    "The K training rows that sit nearest to each new row, based on distance",
    "A cluster label for every row in the training data, based on similarity"],
   "An intercept plus one coefficient (beta) per feature, chosen so the predictions land as close as possible "
   "to the actual values",
   "Linear regression learns a straight-line equation: prediction = intercept + b1 x feature1 + b2 x feature2 + ... "
   "The betas are picked to make the squared gaps between actual and predicted values as small as possible "
   "(least squares). The intercept is the prediction when every feature is 0.",
   skills=("regress",), source="Final review page: linear models - estimate coefficients / betas",
   traps={"A set of yes/no splitting rules arranged from a root node down to the leaves":
              "Splitting rules from a root down to leaves describe a decision tree.",
          "The K training rows that sit nearest to each new row, based on distance":
              "Looking up the nearest rows is K-NN, which learns no coefficients at all.",
          "A cluster label for every row in the training data, based on similarity":
              "Cluster labels come from unsupervised models such as K-Means. Regression has a target to predict."})

FQ("F11-04", C, "W11",
   "A regression model for monthly apartment rent scores R-squared = 0.82 on the test data. What does that tell you?",
   ["82% of its rent predictions are exactly right",
    "A typical rent prediction is off by about $82",
    "Rent rises by $0.82 for every extra square foot",
    "The model explains about 82% of the variation in rent"],
   "The model explains about 82% of the variation in rent",
   "R-squared is the share of the variation in the target that the model accounts for. It usually runs from 0 to 1, "
   "and closer to 1 means the regression line fits better. It is not a percent-correct score: regression "
   "predictions are almost never exactly right.",
   skills=("regress",), source="Final review page: R squared",
   traps={"82% of its rent predictions are exactly right":
              "Percent exactly right is accuracy, a CLASSIFICATION metric. Regression is judged by how close the numbers are.",
          "A typical rent prediction is off by about $82":
              "Dollars off per prediction is what MAE or RMSE measures.",
          "Rent rises by $0.82 for every extra square foot":
              "Change in the prediction per unit of a feature is a coefficient, not R-squared."})

FQ("F11-05", C, "W11",
   "A model that predicts house prices has an RMSE of 15,000 on the test set. What is the best reading of that number?",
   ["It is the model's accuracy score, so a higher number would be better",
    "Exactly 15,000 of the test predictions were wrong",
    "A typical prediction misses the real price by roughly $15,000",
    "Prices rise by $15,000 for each feature added to the model"],
   "A typical prediction misses the real price by roughly $15,000",
   "RMSE (root mean squared error) is the square root of the average squared error, so it is back in the target's "
   "own units - dollars here. Lower is better. Because the errors are squared first, big misses count extra.",
   skills=("regress",), source="Final review page: RMSE / MSE / MAE",
   traps={"It is the model's accuracy score, so a higher number would be better":
              "RMSE is an ERROR measure: lower is better, and it is not a percent-correct score.",
          "Exactly 15,000 of the test predictions were wrong":
              "RMSE is the SIZE of the error in dollars, not a count of wrong rows."})

FQ("F11-06", C, "W11",
   "Two models predict employees' years at the company. Both have MAE = 2.0 years, but Model B's RMSE is much "
   "higher than Model A's. What does that suggest about Model B?",
   ["It makes a few very large misses, which squaring the errors punishes heavily",
    "It explains more of the variation in the target than Model A does",
    "Its errors are all almost exactly the same size, with no big misses",
    "It is the better model, because a higher RMSE means a better fit"],
   "It makes a few very large misses, which squaring the errors punishes heavily",
   "MAE averages the plain sizes of the errors. MSE and RMSE square each error first, so one miss of 10 counts far "
   "more than ten misses of 1. Same MAE with a higher RMSE means Model B's errors are uneven: mostly small, with "
   "some big ones.",
   skills=("regress",), source="Final review page: RMSE / MSE / MAE",
   traps={"Its errors are all almost exactly the same size, with no big misses":
              "If every error were the same size, RMSE would EQUAL MAE. A gap between the two signals some large errors.",
          "It is the better model, because a higher RMSE means a better fit":
              "RMSE is an error, so lower is better.",
          "It explains more of the variation in the target than Model A does":
              "Explaining more variation would show up as a higher R-squared and LOWER errors."})

FQ("F11-07", C, "W11",
   "Despite its name, what is logistic regression used for?",
   ["Predicting a continuous number such as next month's sales in dollars",
    "Classifying an outcome such as yes/no by estimating its probability",
    "Grouping unlabeled customers into segments of similar people",
    "Shrinking the number of columns in a dataset before modeling"],
   "Classifying an outcome such as yes/no by estimating its probability",
   "Logistic regression is a CLASSIFICATION model. It builds a linear combination of the features and passes it "
   "through the sigmoid curve to get a probability between 0 and 1; a cutoff (usually 0.5) turns that into a class.",
   skills=("regress",), source="Final review page: logistic regression",
   traps={"Predicting a continuous number such as next month's sales in dollars":
              "That is linear regression. Logistic regression's output is the probability of a class, not an amount.",
          "Grouping unlabeled customers into segments of similar people":
              "No target and groups by similarity is clustering (K-Means), which is unsupervised."})

FQ("F11-08", C, "W11",
   "Why is the logistic regression curve S-shaped (a sigmoid) instead of a straight line?",
   ["Because the training data has to be sorted before the model is fit",
    "Because the model fits a separate straight line for each class and joins them",
    "Because the curve is drawn through every training point in turn",
    "Because the sigmoid squeezes any number into the range 0 to 1, so the output can be read as a probability",
    "<None of the provided answers>"],
   "Because the sigmoid squeezes any number into the range 0 to 1, so the output can be read as a probability",
   "A straight line can run below 0 or above 1, which makes no sense as a probability. The sigmoid flattens out "
   "near 0 at one end and near 1 at the other, giving the S shape, so every output is a valid probability of the "
   "positive class.",
   skills=("regress",), source="Final review page: why is logistic regression an S-shaped / sigmoid curve?",
   traps={"Because the model fits a separate straight line for each class and joins them":
              "There is one equation, not one line per class. The sigmoid bends that single equation's output into the 0-1 range.",
          "<None of the provided answers>":
              "One of the answers is right: the sigmoid keeps the output between 0 and 1 so it works as a probability."})

FQ("F11-09", C, "W11",
   "A logistic regression predicts churn (1 = the customer leaves). The coefficient on years_as_customer is "
   "NEGATIVE. What does that indicate?",
   ["The longer someone has been a customer, the lower their predicted probability of leaving",
    "The longer someone has been a customer, the higher their predicted probability of leaving",
    "The number of years as a customer has no relationship with leaving",
    "The model must be overfitting on the years_as_customer feature"],
   "The longer someone has been a customer, the lower their predicted probability of leaving",
   "In logistic regression the sign of a coefficient gives the direction: positive pushes the probability of the "
   "positive class (here, leaving) up as the feature grows, negative pushes it down. A coefficient near 0 would "
   "mean little relationship.",
   skills=("regress",), source="Final review page: logistic regression - coefficients / betas",
   traps={"The longer someone has been a customer, the higher their predicted probability of leaving":
              "That would be a POSITIVE coefficient.",
          "The number of years as a customer has no relationship with leaving":
              "No relationship would show up as a coefficient close to 0, not a clearly negative one.",
          "The model must be overfitting on the years_as_customer feature":
              "The sign of a coefficient says nothing about overfitting. You check that by comparing training and test performance."})

FQ("F11-10", C, "W11",
   "K-NN has to decide which training rows are a new customer's 'nearest neighbors'. How is nearness (similarity) measured?",
   ["By which rows were added to the dataset most recently",
    "By which rows have the same target value as the new customer",
    "By a distance between the feature values, such as Euclidean (straight-line) distance",
    "By the size of each feature's regression coefficient"],
   "By a distance between the feature values, such as Euclidean (straight-line) distance",
   "K-NN treats each row as a point and measures how far apart the points are, most often with Euclidean distance. "
   "Smaller distance = more similar. That is also why features should be scaled first: otherwise a large-number "
   "feature such as income swamps the distance.",
   skills=("regress",), source="Final review page: KNN - measures of similarity",
   traps={"By which rows have the same target value as the new customer":
              "The new customer's target is unknown - it is the thing being predicted - so neighbors cannot be picked by target.",
          "By the size of each feature's regression coefficient":
              "K-NN has no coefficients. It only compares distances between rows."})

FQ("F11-11", C, "W11",
   "What usually happens to a K-NN model when K is very LOW (for example K = 1) compared with a very HIGH K?",
   ["Low K makes it smoother and more likely to underfit; high K makes it follow noise",
    "K has no effect on the predictions, only on how long training takes",
    "Low K uses every row in the dataset; high K uses only a single row",
    "Low K makes it follow noise in the training data (overfit); high K makes it smoother and more likely to underfit"],
   "Low K makes it follow noise in the training data (overfit); high K makes it smoother and more likely to underfit",
   "With K = 1 each prediction copies a single neighbor, so one odd point can flip it: high variance, overfitting. "
   "With a very large K the vote is averaged over so many rows that local patterns wash out and the model drifts "
   "toward predicting the most common class: underfitting. K is a hyperparameter you tune.",
   skills=("regress", "build"), source="Final review page: KNN - high K vs low K",
   traps={"Low K makes it smoother and more likely to underfit; high K makes it follow noise":
              "This has it backwards: FEW neighbors = jumpy and overfit, MANY neighbors = smooth and possibly underfit.",
          "Low K uses every row in the dataset; high K uses only a single row":
              "K is the number of neighbors that vote, so low K uses few rows and high K uses many."})

FQ("F11-12", C, "W11",
   "Which statements about K-NN are correct? (Select all that apply)",
   ["For classification, it predicts the most common class among the K nearest neighbors",
    "A very large K makes the model follow every noisy point in the training data",
    "Features should be scaled first, because the model relies on distance",
    "For a numeric target, it can average the values of the K nearest neighbors",
    "It estimates a coefficient (beta) for each feature during training"],
   ["For classification, it predicts the most common class among the K nearest neighbors",
    "Features should be scaled first, because the model relies on distance",
    "For a numeric target, it can average the values of the K nearest neighbors"],
   "K-NN keeps the training data and, for a new row, finds the K closest rows by distance. It takes a majority "
   "vote for a class or an average for a number. Distance is sensitive to scale, so standardize first. It learns "
   "no coefficients, and it is a SMALL K, not a large one, that chases noise.",
   kind="multi", skills=("regress",), source="Final review page: K-NN",
   traps={"A very large K makes the model follow every noisy point in the training data":
              "Following noise is what a very SMALL K does. A large K smooths things out and can underfit.",
          "It estimates a coefficient (beta) for each feature during training":
              "Coefficients belong to linear and logistic regression. K-NN just compares distances."})

FQ("F11-13", C, "W11",
   "Lasso (L1) and ridge (L2) regression both add a penalty that keeps a linear model from getting too complex. "
   "What is the key difference between them?",
   ["Ridge can only be used for classification, while lasso is only for regression",
    "Lasso can shrink some coefficients all the way to 0, dropping those features; ridge shrinks coefficients "
    "toward 0 but keeps them all",
    "Lasso makes every coefficient larger, while ridge makes every coefficient smaller",
    "Lasso needs a train/test split, while ridge is fit on the test data"],
   "Lasso can shrink some coefficients all the way to 0, dropping those features; ridge shrinks coefficients "
   "toward 0 but keeps them all",
   "Regularization adds a penalty for large coefficients so the model cannot overfit by leaning hard on many "
   "features. L1 (lasso) can push weak features' coefficients to exactly 0, which works as feature selection. "
   "L2 (ridge) shrinks them but leaves every feature in. Lab 11 used LassoCV(cv=5), which picks the penalty "
   "strength by cross-validation.",
   skills=("regress", "build"), source="Week 11 lab (LassoCV); final review page: L1 lasso / L2 ridge",
   traps={"Ridge can only be used for classification, while lasso is only for regression":
              "Both are regression models. The difference is the kind of penalty, not the kind of problem.",
          "Lasso makes every coefficient larger, while ridge makes every coefficient smaller":
              "Both penalties SHRINK coefficients. Neither one makes them larger."})

FQ("F11-14", C, "W11",
   "In the Week 11 lab the StandardScaler was fit on the TRAINING data only and then used to transform the test "
   "data. Why not fit it on all the data?",
   ["Fitting on all rows would let information from the test set (its mean and spread) leak into training, "
    "making the test score too optimistic",
    "StandardScaler is only able to process 80% of a dataset at one time",
    "The test data does not need to be scaled, because the model never sees it",
    "Fitting the scaler on the test data would delete the target column"],
   "Fitting on all rows would let information from the test set (its mean and spread) leak into training, "
   "making the test score too optimistic",
   "The test set stands in for future, unseen data. If its values help set the scaler's mean and standard "
   "deviation, the model has peeked at it: that is data leakage. So: fit_transform on the training set, then "
   "transform (never fit) on the test set.",
   skills=("regress", "build"), source="Week 11 lab; Week 12 lab",
   traps={"The test data does not need to be scaled, because the model never sees it":
              "The test data DOES get scaled - with transform(), using the training set's mean and spread - or the "
              "model would be scored on numbers in a different scale.",
          "StandardScaler is only able to process 80% of a dataset at one time":
              "There is no such limit. 80/20 is just the train/test split the lab chose."})

# ---------------------------------------------------------------------------
# Week 12 - Naive Bayes, SVM, neural networks and deep learning
# ---------------------------------------------------------------------------
FQ("F12-01", C, "W12",
   "What is the 'naive' assumption that gives Naive Bayes its name?",
   ["That the two classes appear equally often in the data",
    "That the features are independent of one another, given the class",
    "That the features and the target are related by a straight line",
    "That the training data contains no errors or missing values",
    "<None of the provided answers>"],
   "That the features are independent of one another, given the class",
   "Naive Bayes multiplies together the probability of each feature given the class, as if the features had "
   "nothing to do with one another. The Week 12 lab: 'It assumes independence between features, which isn't "
   "always true - but it works surprisingly well for text and binary features.'",
   skills=("nbsvmnn",), source="Week 12 lab; final review page: Naive Bayes - what is the naive assumption",
   traps={"That the two classes appear equally often in the data":
              "Class balance is not assumed. Naive Bayes uses how common each class is as its starting probability.",
          "That the features and the target are related by a straight line":
              "A straight-line relationship is the idea behind linear regression, not Naive Bayes.",
          "<None of the provided answers>":
              "One of the answers is right: the naive assumption is that the features are independent of each other."})

FQ("F12-02", C, "W12",
   "The Week 12 demo flagged spam emails. After CountVectorizer turned each email into word counts, which model "
   "did it fit?",
   ["KMeans, to group the emails into clusters",
    "LinearRegression, to predict a continuous number",
    "GaussianMixture, to give soft cluster memberships",
    "MultinomialNB, a Naive Bayes classifier"],
   "MultinomialNB, a Naive Bayes classifier",
   "Naive Bayes is the classic quick baseline for text such as spam filtering: simple, fast and surprisingly "
   "effective. MultinomialNB works with word COUNTS; the lab's BernoulliNB is the version for yes/no features "
   "such as the Super Bowl ad flags (funny, celebrity, animals...).",
   skills=("nbsvmnn",), source="Week 12 demo (spam) and lab",
   traps={"KMeans, to group the emails into clusters":
              "K-Means is unsupervised. The emails came with spam / not spam labels, so a supervised classifier was used.",
          "GaussianMixture, to give soft cluster memberships":
              "A Gaussian mixture is a clustering model (Week 9). Spam detection here had labels, so it is classification.",
          "LinearRegression, to predict a continuous number":
              "Spam / not spam is a class, not a continuous number."})

FQ("F12-03", C, "W12",
   "How does a Naive Bayes classifier decide which class to predict for a new email?",
   ["It draws the boundary that leaves the widest margin between the classes",
    "It asks a sequence of yes/no questions about the features until it reaches a leaf",
    "It uses Bayes' theorem to estimate each class's probability from the email's features and picks the most "
    "probable class",
    "It takes a vote among the K most similar emails in the training data"],
   "It uses Bayes' theorem to estimate each class's probability from the email's features and picks the most "
   "probable class",
   "Naive Bayes is a probabilistic model: it starts from how common each class is, updates that with how likely "
   "each word is under each class (Bayes' theorem), and predicts the class with the highest probability.",
   skills=("nbsvmnn",), source="Week 12 demo; final review page: Probabilistic - Naive Bayes",
   traps={"It draws the boundary that leaves the widest margin between the classes":
              "The widest margin is the support vector machine's idea.",
          "It asks a sequence of yes/no questions about the features until it reaches a leaf":
              "A chain of yes/no questions ending in a leaf is a decision tree.",
          "It takes a vote among the K most similar emails in the training data":
              "A vote among the nearest neighbors is K-NN."})

FQ("F12-04", C, "W12",
   "In a support vector machine, what are the 'support vectors'?",
   ["The training points closest to the decision boundary, which determine where the boundary sits",
    "The features that end up with the largest coefficients",
    "The test rows that the model classifies incorrectly",
    "The center point (average) of each of the classes",
    "<None of the provided answers>"],
   "The training points closest to the decision boundary, which determine where the boundary sits",
   "An SVM looks for the boundary with the widest margin between the classes. The few training points that sit "
   "right at the edge of that margin are the support vectors: move one and the boundary moves, while points far "
   "from the boundary do not affect it.",
   skills=("nbsvmnn",), source="Final review page: SVM - what is a support vector?",
   traps={"The center point (average) of each of the classes":
              "A center point per group is a centroid, the K-Means idea. An SVM cares about the points at the EDGE between classes.",
          "The test rows that the model classifies incorrectly":
              "Support vectors are TRAINING points near the boundary, not test errors.",
          "<None of the provided answers>":
              "One of the answers is right: support vectors are the training points closest to the boundary."})

FQ("F12-05", C, "W12",
   "What is the 'margin' that an SVM tries to make as wide as possible?",
   ["The gap between the model's training accuracy and its test accuracy",
    "The share of the rows that is held out for the test set",
    "The number of features that are left after scaling",
    "The distance between the decision boundary and the nearest training points of each class"],
   "The distance between the decision boundary and the nearest training points of each class",
   "The margin is the empty 'street' on either side of the decision boundary. A wide margin means the classes are "
   "separated with room to spare, which tends to generalize better to new data.",
   skills=("nbsvmnn",), source="Final review page: SVM - margin",
   traps={"The gap between the model's training accuracy and its test accuracy":
              "A gap between training and test accuracy is a sign of overfitting. It is not what 'margin' means in an SVM.",
          "The share of the rows that is held out for the test set":
              "That is test_size in train_test_split."})

FQ("F12-06", C, "W12",
   "In a scatter plot the fraud cases form a ring around the legitimate transactions, so no straight line can "
   "separate the two classes. What lets an SVM still separate them?",
   ["Dropping the StandardScaler step so the original units are kept",
    "Switching the model to kernel='linear'",
    "The kernel trick, for example kernel='rbf', which lets it draw a non-linear boundary",
    "Lowering test_size so that more rows are used for training"],
   "The kernel trick, for example kernel='rbf', which lets it draw a non-linear boundary",
   "A kernel implicitly maps the data into a space where a flat boundary CAN split the classes; back in the "
   "original space that boundary is curved. The Week 12 demo and lab used kernel='rbf'. kernel='linear' gives "
   "only a straight boundary.",
   skills=("nbsvmnn",), source="Week 12 demo (SVM); final review page: linear vs non-linear boundary (kernel trick)",
   traps={"Switching the model to kernel='linear'":
              "A linear kernel can only draw a straight boundary, which is exactly what fails here.",
          "Dropping the StandardScaler step so the original units are kept":
              "SVMs work best with scaled features. Removing scaling does not make a curved boundary possible."})

FQ("F12-07", C, "W12",
   "What does a SMALL value of C (for example C = 0.01) do in an SVM?",
   ["It forces the model to classify every single training point correctly",
    "It lets some training points be misclassified in exchange for a wider margin, which can generalize better",
    "It switches the decision boundary from non-linear to linear",
    "It removes the need to scale the features before fitting"],
   "It lets some training points be misclassified in exchange for a wider margin, which can generalize better",
   "From the Week 12 lab: a large C 'will try to classify all training examples correctly'; a small C 'will allow "
   "some misclassifications in the training data, encouraging a wider margin and potentially better "
   "generalization.' So C works like a regularization dial: too large risks overfitting, too small can underfit.",
   skills=("nbsvmnn", "build"), source="Week 12 lab - the C hyperparameter",
   traps={"It forces the model to classify every single training point correctly":
              "That is what a LARGE C pushes toward (narrow margin, overfitting risk).",
          "It switches the decision boundary from non-linear to linear":
              "Linear vs non-linear is set by the kernel, not by C."})

FQ("F12-08", C, "W12",
   "The Week 12 SVM demo and lab ran the features through StandardScaler before fitting. Why does scaling matter "
   "so much for an SVM?",
   ["The SVM works with distances between points, so a feature with big numbers (like transaction amount) would "
    "otherwise dominate the boundary",
    "An SVM is only able to accept feature values that fall between 0 and 1",
    "Scaling is the step that turns the target variable into a category",
    "Scaling removes the fraud cases that are outliers from the data"],
   "The SVM works with distances between points, so a feature with big numbers (like transaction amount) would "
   "otherwise dominate the boundary",
   "The margin is a distance, and a distance is dominated by whichever feature has the largest numbers. "
   "Standardizing puts amount, frequency and account age on the same footing. The lab notes the scaler is fit "
   "only on the training data and is 'important for SVM performance.'",
   skills=("nbsvmnn",), source="Week 12 demo and lab",
   traps={"An SVM is only able to accept feature values that fall between 0 and 1":
              "StandardScaler does not squeeze values into 0-1 (that is min-max scaling). It centers each feature "
              "at 0 with a standard deviation of 1.",
          "Scaling removes the fraud cases that are outliers from the data":
              "Scaling changes the units, not the rows. Nothing is removed."})

FQ("F12-09", C, "W12",
   "scikit-learn offers both SVC and SVR. What is the difference?",
   ["SVC always uses a linear kernel; SVR always uses the rbf kernel",
    "SVC is a supervised model; SVR is an unsupervised model",
    "SVC is for classification (predicting a class); SVR is for regression (predicting a number)",
    "SVC is for small datasets; SVR is for large datasets"],
   "SVC is for classification (predicting a class); SVR is for regression (predicting a number)",
   "The C in SVC stands for classifier and the R in SVR for regressor. The fraud demo used SVC because the target "
   "was a class (legit / fraud). Both are supervised, and both can use any kernel.",
   skills=("nbsvmnn",), source="Final review page: SVM - SVC / SVR",
   traps={"SVC always uses a linear kernel; SVR always uses the rbf kernel":
              "Either one can use a linear, rbf or poly kernel. The kernel is a separate setting.",
          "SVC is a supervised model; SVR is an unsupervised model":
              "Both learn from a labeled target, so both are supervised."})

FQ("F12-10", C, "W12",
   "The Week 12 demo network was built as Dense(16) -> Dense(8) -> Dense(1). What are the layers with 16 and 8 "
   "neurons called?",
   ["Output layers", "Hidden layers", "Support vectors", "Epochs"],
   "Hidden layers",
   "A neural network has an input layer (the features: amount, frequency, account age), one or more HIDDEN layers "
   "of neurons in the middle, and an output layer that gives the prediction (the single final neuron). Each "
   "neuron combines its inputs using weights and passes the result through an activation function.",
   skills=("nbsvmnn",), source="Week 12 demo (neural network)",
   traps={"Output layers": "The output layer is the LAST one - the single neuron that gives the fraud probability.",
          "Epochs": "An epoch is one pass through the training data, not a layer.",
          "Support vectors": "Support vectors belong to SVMs: the training points nearest the decision boundary."})

FQ("F12-11", C, "W12",
   "The demo's fraud network ends in one neuron with a sigmoid activation. Why is that a sensible output layer for "
   "a fraud / not fraud target?",
   ["Sigmoid makes the network finish training in a single epoch",
    "Sigmoid removes the need for any hidden layers in the network",
    "Sigmoid puts the three input features on the same scale",
    "Sigmoid gives a value between 0 and 1 that can be read as the probability of fraud"],
   "Sigmoid gives a value between 0 and 1 that can be read as the probability of fraud",
   "It is the same S-curve as logistic regression: any number in, a 0-1 value out. The demo then labeled a "
   "transaction as fraud when that probability was above 0.5.",
   skills=("nbsvmnn",), source="Week 12 demo (neural network)",
   traps={"Sigmoid puts the three input features on the same scale":
              "Scaling the inputs is StandardScaler's job, done before the network ever sees the data."})

FQ("F12-12", C, "W12",
   "What does backpropagation (the backward pass) do when a neural network is trained?",
   ["It works backward from the prediction error and adjusts the weights so the next predictions are better",
    "It sends the input features forward through the layers to produce a prediction",
    "It randomly switches off neurons so the network cannot memorize the training data",
    "It splits the data into a training set and a validation set before fitting"],
   "It works backward from the prediction error and adjusts the weights so the next predictions are better",
   "Training repeats two steps. Forward pass: inputs flow through the layers to a prediction, and the loss "
   "measures how wrong it is. Backward pass (backpropagation): that error is sent back through the network and "
   "each weight is nudged in the direction that reduces it.",
   skills=("nbsvmnn",), source="Final review page: forward pass and backward pass / backpropagation",
   traps={"It sends the input features forward through the layers to produce a prediction":
              "That is the FORWARD pass. Backpropagation is the step that comes after the error is measured.",
          "It randomly switches off neurons so the network cannot memorize the training data":
              "That is dropout, a regularization technique."})

FQ("F12-13", C, "W12",
   "Which statements about how a neural network learns are correct? (Select all that apply)",
   ["The forward pass sends the inputs through the layers to produce a prediction",
    "The analyst types in the final weights by hand before training starts",
    "The loss measures how far the predictions are from the actual values",
    "Backpropagation adjusts the weights based on the prediction error",
    "Adding more hidden layers always makes the model easier to explain"],
   ["The forward pass sends the inputs through the layers to produce a prediction",
    "The loss measures how far the predictions are from the actual values",
    "Backpropagation adjusts the weights based on the prediction error"],
   "Weights start out random and are LEARNED: forward pass, then loss, then backpropagation, repeated over many "
   "epochs. More layers make a network more flexible but harder to explain, which is the 'black box' problem.",
   kind="multi", skills=("nbsvmnn",), source="Final review page: neural networks - how it works at a high level",
   traps={"The analyst types in the final weights by hand before training starts":
              "Weights are learned from the data during training. Nobody sets them by hand.",
          "Adding more hidden layers always makes the model easier to explain":
              "More layers make the model MORE of a black box, not easier to explain."})

FQ("F12-14", C, "W12",
   "In the Week 12 lab you added a Dropout layer to the network. What is dropout for?",
   ["It deletes the rows of the dataset that have missing values",
    "It permanently removes the least important input features",
    "It randomly switches off some neurons during training, which helps reduce overfitting",
    "It stops the training as soon as accuracy reaches 100%"],
   "It randomly switches off some neurons during training, which helps reduce overfitting",
   "Dropout is a regularization technique for neural networks. Because random neurons are ignored on each "
   "training step, the network cannot lean on any one of them to memorize the training data, so it tends to "
   "generalize better. The lab asks you to check its effect on the loss plot.",
   skills=("nbsvmnn", "build"), source="Week 12 lab (Dropout exercise)",
   traps={"It permanently removes the least important input features":
              "Dropout is temporary and random, and it acts on neurons, not on the dataset's columns.",
          "It deletes the rows of the dataset that have missing values":
              "Dropping rows with missing values is data cleaning (dropna), not the Dropout layer."})

FQ("F12-15", C, "W12",
   "Over 50 epochs a network's TRAINING loss keeps falling, but its VALIDATION loss starts rising after epoch 15. "
   "What is happening?",
   ["The network is underfitting: it is too simple to learn the pattern",
    "The network is overfitting: it is memorizing the training data instead of learning patterns that generalize",
    "The network is at its best at epoch 50, because the training loss is lowest there",
    "The network is leaking data: validation rows are being used to update the weights"],
   "The network is overfitting: it is memorizing the training data instead of learning patterns that generalize",
   "Training loss shows how well the network fits data it has seen; validation loss shows how it does on data it "
   "has not. When the two split apart - training still improving, validation getting worse - the extra training "
   "is only memorizing. Fixes include stopping earlier, dropout, or a simpler network.",
   skills=("nbsvmnn", "build"), source="Week 12 demo and lab (loss curves)",
   traps={"The network is underfitting: it is too simple to learn the pattern":
              "Underfitting would show BOTH losses staying high. Here the training loss is doing fine.",
          "The network is at its best at epoch 50, because the training loss is lowest there":
              "The lowest TRAINING loss is not the goal. Performance on unseen data was best around epoch 15.",
          "The network is leaking data: validation rows are being used to update the weights":
              "If validation rows were leaking into training, the validation loss would look too GOOD, not get worse."})

FQ("F12-16", C, "W12",
   "True or False: One epoch means the network has made one complete pass through the training data.",
   None, "True",
   "The demo trained with epochs=50: the network went through the whole training set 50 times, adjusting its "
   "weights along the way. (batch_size=16 is how many rows it looks at between weight updates.)",
   kind="tf", skills=("nbsvmnn",), source="Week 12 demo: fit(epochs=50, batch_size=16)",
   traps={"False": "It is true. An epoch is one full pass over the training data; the demo used 50 of them."})

FQ("F12-17", C, "W12",
   "Match each type of network to what it is mainly used for.",
   None, None,
   "FNN: information flows straight from the inputs to the output, the kind used in the Week 12 fraud demo on "
   "tabular data. CNN: built to find patterns in images. RNN: carries a memory of earlier steps, so it suits "
   "sequences such as text or a time series. Transformers use attention and are the basis of BERT and LLMs.",
   kind="match", skills=("nbsvmnn",), source="Final review page: what are FNN, CNN, RNN each used for",
   pairs=[("FNN (feed-forward network)", "Ordinary tabular data, such as rows of customer records"),
          ("CNN (convolutional network)", "Images, such as sorting product photos"),
          ("RNN (recurrent network)", "Sequences handled one step at a time, such as a time series"),
          ("Transformer (for example BERT)", "Language, using attention to read a whole sentence in context")])

FQ("F12-18", C, "W12",
   "Why are deep learning models often called a 'black box'?",
   ["Their code is kept secret, so nobody is allowed to look inside them",
    "They can only be trained on images, never on tables of numbers",
    "They make their predictions without using any training data",
    "Their predictions come from many layers and a huge number of weights, so it is hard to explain why a "
    "particular prediction was made"],
   "Their predictions come from many layers and a huge number of weights, so it is hard to explain why a "
   "particular prediction was made",
   "A decision tree can be read as rules and a regression as coefficients. A deep network spreads its 'reasoning' "
   "across thousands or millions of weights, so even though you can see them all, you cannot easily say WHY a "
   "booking was flagged. Assignment 12 asks whether the business would be comfortable with that.",
   skills=("nbsvmnn",), source="Final review page: deep learning - why is it a black box?; Assignment 12",
   traps={"Their code is kept secret, so nobody is allowed to look inside them":
              "Nothing is hidden - every weight can be inspected. The problem is that there are too many, too "
              "tangled together, to interpret."})

FQ("F12-19", C, "W12",
   "How does deep learning differ from traditional machine learning models such as a decision tree or logistic "
   "regression?",
   ["It learns its own features from the raw input, instead of relying on features that a person engineered",
    "It needs far less data and computing power than traditional models do",
    "It is easier to explain to managers, because it has more layers",
    "It can only be used for regression problems, never classification"],
   "It learns its own features from the raw input, instead of relying on features that a person engineered",
   "With traditional models an analyst prepares the features (bins, dummies, ratios). A deep network's many hidden "
   "layers build up their own features from raw inputs such as pixels or words. The price: it usually needs a lot "
   "of data and computing power, and it is harder to explain.",
   skills=("nbsvmnn",), source="Final review page: deep learning - generates its own features from input data",
   traps={"It needs far less data and computing power than traditional models do":
              "The opposite: deep learning usually needs MUCH more data and computing power.",
          "It is easier to explain to managers, because it has more layers":
              "Deep networks are the hardest models to explain (the black box problem)."})

FQ("F12-20", C, "W12",
   "A hotel compared three models for predicting cancellations. The neural network was about 1 point more "
   "accurate than Naive Bayes and the SVM, but managers say they must be able to explain to staff why a booking "
   "was flagged. What is the best conclusion?",
   ["Always deploy the most accurate model, whatever else is true about it",
    "Choose the neural network, because neural networks are the easiest models to explain",
    "Accuracy is not the only criterion; a slightly less accurate model that is easier to explain may be the "
    "better business choice",
    "None of the models can be used until all three reach the same accuracy"],
   "Accuracy is not the only criterion; a slightly less accurate model that is easier to explain may be the "
   "better business choice",
   "Assignment 12 compares the models on accuracy, training time, interpretability and ease of use. Naive Bayes "
   "is 'a quick, baseline model'; neural networks are 'flexible and powerful, though they are harder to explain.' "
   "The right model depends on what the business needs, not just the top score.",
   skills=("nbsvmnn",), source="Assignment 12 (hotel cancellations)",
   traps={"Always deploy the most accurate model, whatever else is true about it":
              "A 1-point gain may not be worth a model nobody can explain or trust. The assignment asks you to "
              "weigh interpretability and training time too.",
          "Choose the neural network, because neural networks are the easiest models to explain":
              "Neural networks are the HARDEST of the three to explain (black box)."})

# ---------------------------------------------------------------------------
# Week 13 - Text analytics, transformers, self-supervised learning, LLMs
# ---------------------------------------------------------------------------
FQ("F13-01", C, "W13",
   "Which lists the usual order of work in a text analytics project?",
   ["Preprocess the text (lowercase, tokenize, remove stopwords, lemmatize), then extract features such as word "
    "counts, then analyze or model",
    "Train the model, then tokenize the text, then collect the reviews and clean them",
    "Extract the word counts, then remove stopwords from the counts, then lowercase the text",
    "Lemmatize the words, then collect the reviews, then split the text into tokens"],
   "Preprocess the text (lowercase, tokenize, remove stopwords, lemmatize), then extract features such as word "
   "counts, then analyze or model",
   "Raw text has to be cleaned first (Week 13 demo: lowercase, tokenize, drop stopwords, lemmatize). Then feature "
   "extraction turns the cleaned words into numbers (for example CountVectorizer word counts). Only then can you "
   "run sentiment, topic models or a classifier.",
   skills=("text",), source="Final review page: text analytics steps - preprocessing and feature extraction",
   traps={"Extract the word counts, then remove stopwords from the counts, then lowercase the text":
              "Cleaning comes BEFORE counting. Count first and 'The', 'the' and all the stopwords are already in your features.",
          "Train the model, then tokenize the text, then collect the reviews and clean them":
              "You cannot train on text you have not collected and prepared yet. Modeling is the last step."})

FQ("F13-02", C, "W13",
   "Match each text analytics step to what it does.",
   None, None,
   "The first three are preprocessing steps from the Week 13 demo (word_tokenize, stopwords, WordNetLemmatizer). "
   "Feature extraction (CountVectorizer in Week 12) makes the text numeric. Sentiment analysis is one of the "
   "analyses you run afterward.",
   kind="match", skills=("text",), source="Week 13 demo",
   pairs=[("Tokenization", "Breaks text into smaller pieces such as words"),
          ("Stopword removal", "Drops very common words like 'the' and 'and' that add little meaning"),
          ("Lemmatization", "Reduces a word to its base form, such as 'running' to 'run'"),
          ("Feature extraction (bag of words)", "Turns text into numbers, such as a count of each word"),
          ("Sentiment analysis", "Scores how positive or negative a piece of text is")])

FQ("F13-03", C, "W13",
   "Why is a feature extraction step (for example CountVectorizer) needed before a model such as Naive Bayes can "
   "learn from customer reviews?",
   ["It translates every review into English so the model can read it",
    "Models work on numbers, so the text has to be turned into numeric features such as word counts",
    "It labels each review as positive or negative for the model",
    "It deletes the reviews that are too short to be useful"],
   "Models work on numbers, so the text has to be turned into numeric features such as word counts",
   "A model cannot do arithmetic on raw sentences. Bag-of-words feature extraction builds a column for each word "
   "and fills in how many times it appears in each document. Those counts are what the Week 12 spam model was "
   "trained on.",
   skills=("text",), source="Week 12 demo (CountVectorizer); final review page: feature extraction",
   traps={"It labels each review as positive or negative for the model":
              "Labels are the TARGET and have to come from somewhere else (people, or a column like Liked). Feature "
              "extraction only builds the input columns."})

FQ("F13-04", C, "W13",
   "A plain bag-of-words model treats 'not good' as two unrelated words, 'not' and 'good'. Which technique keeps "
   "short word sequences like 'not good' together as a single feature?",
   ["Stopword removal", "Lowercasing", "Lemmatization", "N-grams (for example two-word bigrams)"],
   "N-grams (for example two-word bigrams)",
   "An n-gram is a run of n words in a row. Counting bigrams such as 'not good' or 'customer service' keeps a "
   "little of the word order that single-word counts throw away.",
   skills=("text",), source="Week 13 demo (n-grams)",
   traps={"Stopword removal":
              "Removing stopwords can make this worse: 'not' is often on the stopword list, which would leave just 'good'.",
          "Lemmatization": "Lemmatization changes a word to its base form. It does not join words together.",
          "Lowercasing": "Lowercasing only makes 'Good' and 'good' the same word. The two words still count separately."})

FQ("F13-05", C, "W13",
   "A company has 10,000 customer reviews, and none of them are labeled positive or negative. Which sentiment "
   "approach can it use right away?",
   ["A supervised classifier trained on the company's own labeled reviews",
    "A linear regression on the number of words in each review",
    "A rule-based lexicon tool such as VADER, which scores text from a built-in dictionary and needs no training",
    "K-fold cross-validation of the text of the reviews"],
   "A rule-based lexicon tool such as VADER, which scores text from a built-in dictionary and needs no training",
   "Sentiment analysis can be done two ways. Unsupervised / rule-based: tools such as VADER and TextBlob come with "
   "word scores built in, so no labels or training are needed (Lab 13). Supervised: train a classifier on reviews "
   "that already carry labels, as you could with the Liked column in Assignment 13.",
   skills=("text",), source="Week 13 lab; final review page: sentiment analysis - supervised and unsupervised",
   traps={"A supervised classifier trained on the company's own labeled reviews":
              "A supervised model needs labeled examples to learn from, and this company has none yet.",
          "K-fold cross-validation of the text of the reviews":
              "Cross-validation is a way to TEST a model, not a way to score sentiment."})

FQ("F13-06", C, "W13",
   "True or False: Before VADER can score the sentiment of your reviews, it has to be trained on a labeled sample "
   "of those reviews.",
   None, "False",
   "VADER is a ready-made, rule-based (lexicon) analyzer: it looks words up in its own dictionary of positive and "
   "negative scores. Lab 13 used it and TextBlob straight out of the box. Training on labeled reviews is the "
   "SUPERVISED approach to sentiment.",
   kind="tf", skills=("text",), source="Week 13 demo and lab (VADER)",
   traps={"True": "No training is needed. VADER scores text from a built-in dictionary and rules; only a "
                  "supervised classifier needs labeled reviews."})

FQ("F13-07", C, "W13",
   "VADER gives a customer review a compound score of -0.85. How should that be read?",
   ["The review is strongly positive", "The review is strongly negative", "The review is neutral",
    "85% of the review's words were stopwords"],
   "The review is strongly negative",
   "The compound score runs from -1 (most negative) to +1 (most positive), with values near 0 meaning neutral. "
   "-0.85 is close to the negative end. Lab 13 mapped scores of -0.6 and below to its most negative class.",
   skills=("text",), source="Week 13 demo and lab (VADER compound score)",
   traps={"The review is neutral": "Neutral scores sit near 0. -0.85 is almost at the negative extreme.",
          "The review is strongly positive": "Positive reviews get scores above 0, up to +1. The minus sign means negative."})

FQ("F13-08", C, "W13",
   "What does topic modeling (LDA) produce when it is run on 1,000 restaurant reviews?",
   ["A positive or negative label for each of the reviews",
    "A predicted star rating for each of the restaurants",
    "A cleaned copy of each review with the spelling corrected",
    "Groups of words that tend to appear together, which a person then names as topics (for example 'slow service')"],
   "Groups of words that tend to appear together, which a person then names as topics (for example 'slow service')",
   "LDA is unsupervised: nobody tells it the topics. It finds sets of words that keep showing up together, and the "
   "analyst reads each word list and gives it a short name - Assignment 13 asks for a 2-3 word name per topic.",
   skills=("text",), source="Assignment 13 (LDA with 5 topics)",
   traps={"A positive or negative label for each of the reviews":
              "Positive / negative labels are SENTIMENT analysis. Topic modeling is about what the text is about, "
              "not how it feels."})

FQ("F13-09", C, "W13",
   "How does topic modeling differ from clustering documents?",
   ["Topic modeling lets one document be a mix of several topics, while clustering places each document in one group",
    "Topic modeling is supervised, while clustering documents is unsupervised",
    "Topic modeling works only on numbers, while clustering works only on raw text",
    "They are two different names for exactly the same method"],
   "Topic modeling lets one document be a mix of several topics, while clustering places each document in one group",
   "Both are unsupervised. A clustering method such as K-Means puts each review into a single cluster. A topic "
   "model describes each review as a blend - say 70% 'food quality' and 30% 'slow service' - and describes each "
   "topic by its most typical words.",
   skills=("text", "cluster"), source="Final review page: topic modeling vs clustering documents",
   traps={"Topic modeling is supervised, while clustering documents is unsupervised":
              "Neither one uses a target variable, so both are unsupervised."})

FQ("F13-10", C, "W13",
   "Why are transformer-based models such as BERT more powerful than traditional bag-of-words text techniques?",
   ["They ignore word order, which removes noise from the text",
    "They use attention to read each word in the context of the whole sentence, so meaning and word order are kept",
    "They only count how often each word appears in a document",
    "They work without ever being trained on any text",
    "<None of the provided answers>"],
   "They use attention to read each word in the context of the whole sentence, so meaning and word order are kept",
   "Bag of words just counts words, so 'bank' in 'the bank raised rates' and in 'the river bank' looks the same. "
   "A transformer's attention mechanism looks at all the words in a sentence together, so each word's meaning "
   "depends on its context. Models like BERT are pre-trained on huge amounts of text and then fine-tuned for a task.",
   skills=("text",), source="Final review page: transformer-based models, e.g. BERT",
   traps={"They ignore word order, which removes noise from the text":
              "Ignoring word order is the WEAKNESS of bag of words. Transformers keep it.",
          "They only count how often each word appears in a document":
              "Counting words is the traditional approach that transformers improve on.",
          "They work without ever being trained on any text":
              "They are trained on enormous amounts of text (pre-training) before being fine-tuned.",
          "<None of the provided answers>":
              "One of the answers is right: attention lets the model read each word in context."})

FQ("F13-11", C, "W13",
   "What makes the training of a model like BERT 'self-supervised'?",
   ["People hand-label every sentence before the training begins",
    "The model has no objective at all and simply groups similar sentences",
    "The labels come from the text itself, for example hiding a word and having the model predict it",
    "The model grades its own test set and reports its own accuracy"],
   "The labels come from the text itself, for example hiding a word and having the model predict it",
   "Self-supervised learning creates its own practice questions from unlabeled data: hide a word (or the next "
   "word) and ask the model to fill it in. The right answer is already in the text, so no human labeling is "
   "needed, which is how these models can learn from billions of sentences.",
   skills=("text",), source="Final review page: self-supervised learning",
   traps={"People hand-label every sentence before the training begins":
              "Hand-labeling is ordinary SUPERVISED learning, and it would be impossible at this scale.",
          "The model has no objective at all and simply groups similar sentences":
              "There IS a target - the hidden word. It just comes from the data instead of from people."})

FQ("F13-12", C, "W13",
   "Which best describes a large language model (LLM)?",
   ["A dictionary that lists a positive or negative score for each word",
    "A table of word counts for every document in a collection",
    "A decision tree that was grown with a very large max_depth",
    "A very large transformer-based model, pre-trained on huge amounts of text, that can interpret and generate language"],
   "A very large transformer-based model, pre-trained on huge amounts of text, that can interpret and generate language",
   "LLMs such as the Gemini model used in Lab 14 are transformer networks trained (self-supervised) on enormous "
   "text collections. That is why they can summarize, classify and write text from a plain-language prompt.",
   skills=("text",), source="Final review page: LLMs; Week 14 lab",
   traps={"A dictionary that lists a positive or negative score for each word":
              "A scored word dictionary is a lexicon, the idea behind VADER.",
          "A table of word counts for every document in a collection":
              "A table of word counts is a bag of words, the traditional feature extraction step."})

# ---------------------------------------------------------------------------
# Week 14 - APIs and using LLMs
# ---------------------------------------------------------------------------
FQ("F14-01", C, "W14",
   "In Lab 14 your code sent each Megatelco review to an LLM through an API. What is an API in this setting?",
   ["A Python library that trains a language model on your own laptop",
    "A file format that is used for storing customer reviews",
    "A way for your code to send a request (the prompt) to a model hosted by someone else and get the result back",
    "A chart type that is used for showing the most common themes"],
   "A way for your code to send a request (the prompt) to a model hosted by someone else and get the result back",
   "API = application programming interface. Your program sends the prompt over the internet to the provider's "
   "servers, their model does the work, and the text comes back. You do not have to build, train or run the model "
   "yourself.",
   skills=("text",), source="Week 14 lab (Gemini API)",
   traps={"A Python library that trains a language model on your own laptop":
              "With an API nothing is trained or run locally. The provider hosts the model."})

FQ("F14-02", C, "W14",
   "The course's advice for prompts is: set the context, specify the output, explain the objective. Which prompt "
   "follows it best?",
   ["You are helping a telecom company understand customer complaints. For the review below, return the sentiment "
    "(positive, negative or neutral) and a two-word theme, so we can decide which problems to fix first.",
    "Here is a review. Thoughts?",
    "Do sentiment.",
    "Tell me everything you know about telecom companies."],
   "You are helping a telecom company understand customer complaints. For the review below, return the sentiment "
   "(positive, negative or neutral) and a two-word theme, so we can decide which problems to fix first.",
   "It gives the context (a telecom company's complaints), the exact output wanted (a sentiment label and a "
   "two-word theme) and the objective (decide what to fix first). Vague prompts get vague, inconsistent answers "
   "that are hard to chart or compare.",
   skills=("text",), source="Assignment 13 (write a prompt); Week 14 lab",
   traps={"Here is a review. Thoughts?":
              "No context, no output format and no objective: the model has to guess what you want.",
          "Do sentiment.":
              "It names a task but gives no context, no output format and no objective, so answers will be inconsistent.",
          "Tell me everything you know about telecom companies.":
              "This is not even about the review, and it specifies no output or objective."})

FQ("F14-03", C, "W14",
   "Compared with scoring 1,000 reviews with a lexicon tool such as VADER, which are real drawbacks of sending "
   "them to an LLM through an API? (Select all that apply)",
   ["Requests can cost money, and free tiers limit how many you can send",
    "The LLM cannot pick up tone or sarcasm in a review",
    "Answers can vary from run to run, and can simply be wrong",
    "Customer text is sent to an outside company, which raises privacy questions",
    "The LLM has to be trained on your own labeled reviews first"],
   ["Requests can cost money, and free tiers limit how many you can send",
    "Answers can vary from run to run, and can simply be wrong",
    "Customer text is sent to an outside company, which raises privacy questions"],
   "Lab 14 has you think about free-tier rate limits and the time and cost of 1,000 requests. LLM output is not "
   "guaranteed to be consistent or correct, and the data leaves your company. Understanding tone, context and "
   "sarcasm is the LLM's STRENGTH, and a pre-trained LLM needs no training by you.",
   kind="multi", skills=("text",), source="Week 14 lab; Assignment 13 (pros and cons of using an LLM)",
   traps={"The LLM cannot pick up tone or sarcasm in a review":
              "That is the LLM's main advantage: it reads language more like a person, where lexicon tools just "
              "follow dictionary rules.",
          "The LLM has to be trained on your own labeled reviews first":
              "The LLM is already pre-trained. You only send it a prompt."})

FQ("F14-04", C, "W14",
   "A review says: 'Great, another dropped call. Just what I needed.' Why might an LLM label it correctly when a "
   "lexicon tool gets it wrong?",
   ["The LLM counts the words in the review faster than the lexicon tool",
    "The lexicon tool is not able to read reviews written in English",
    "The LLM removes the stopwords from the review before scoring it",
    "The LLM reads the whole sentence in context and can catch the sarcasm, while the lexicon tool scores words "
    "like 'great' as positive"],
   "The LLM reads the whole sentence in context and can catch the sarcasm, while the lexicon tool scores words "
   "like 'great' as positive",
   "Lexicon tools 'rely on predefined rules or dictionaries', so a sarcastic 'Great' counts as praise. Lab 14's "
   "point is that LLMs 'can understand language more like a human' - tone, context and sarcasm.",
   skills=("text",), source="Week 14 lab",
   traps={"The LLM counts the words in the review faster than the lexicon tool":
              "Speed is not the advantage (the lexicon tool is actually faster and cheaper). Understanding context is."})

FQ("F14-05", C, "W14",
   "The Week 14 demo had a model write captions for images. Which is a realistic business use of that capability?",
   ["Forecasting next quarter's revenue from past sales figures",
    "Automatically tagging and cataloging product photos so they can be searched",
    "Segmenting customers into groups by income and spending",
    "Choosing the best value of K for a K-Means clustering model"],
   "Automatically tagging and cataloging product photos so they can be searched",
   "Turning a picture into words lets a business tag content for search, catalog large image collections and flag "
   "offensive content without a person having to look at every image.",
   skills=("text",), source="Week 14 demo (image captioning)",
   traps={"Forecasting next quarter's revenue from past sales figures":
              "Revenue forecasting is a regression problem on numeric history. No images are involved.",
          "Segmenting customers into groups by income and spending":
              "That is clustering on numeric customer data (Week 9), not something an image-captioning model does."})

# ---------------------------------------------------------------------------
# FINAL content: final_review_code.py
# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# FINAL - first-half review (F1-01..F1-12), code questions (FK1..FK22) and flashcards.
# All practice material, written from the professor's Week 15 review page and course notebooks.
# ---------------------------------------------------------------------------

# ----- First-half review: "more high level and conceptual" -----
FQ("F1-01", "Concepts", "F1",
   "A retail analytics team is planning a project with CRISP-DM. Which list puts the six phases in the correct order?",
   ["Data Understanding, Business Understanding, Modeling, Data Preparation, Evaluation, Deployment",
    "Business Understanding, Data Preparation, Data Understanding, Modeling, Deployment, Evaluation",
    "Business Understanding, Data Understanding, Data Preparation, Modeling, Evaluation, Deployment",
    "Business Understanding, Data Understanding, Modeling, Data Preparation, Evaluation, Deployment"],
   "Business Understanding, Data Understanding, Data Preparation, Modeling, Evaluation, Deployment",
   "CRISP-DM starts with the business problem, then looks at the data, then cleans and transforms it, then models, "
   "then evaluates against the business goal, and only then deploys. You cannot prepare data you have not explored, "
   "and you cannot model data you have not prepared.",
   source="Final review page: CRISP-DM phases", skills=("prep",),
   traps={"Data Understanding, Business Understanding, Modeling, Data Preparation, Evaluation, Deployment":
          "The business question comes first. Without it you do not know which data matters.",
          "Business Understanding, Data Preparation, Data Understanding, Modeling, Deployment, Evaluation":
          "Two swaps: you explore the data (Data Understanding) before you clean it, and you evaluate BEFORE you deploy.",
          "Business Understanding, Data Understanding, Modeling, Data Preparation, Evaluation, Deployment":
          "Modeling needs prepared data, so Data Preparation comes before Modeling."})

FQ("F1-02", "Concepts", "F1",
   "A churn model scores well on the test data. Before anything is rolled out, the team checks whether its results "
   "actually meet the retention goal the business set at the start. Which CRISP-DM phase is this?",
   ["Data Preparation", "Evaluation", "Deployment", "Business Understanding"],
   "Evaluation",
   "Evaluation asks whether the model answers the business objective well enough to use. The goal was written during "
   "Business Understanding, but checking the finished model against it is the Evaluation phase, and it comes before "
   "Deployment.",
   source="Final review page: CRISP-DM phases", skills=("prep",),
   traps={"Business Understanding": "That is where the retention goal was WRITTEN (phase 1). Checking a finished model "
                                    "against that goal happens in Evaluation.",
          "Deployment": "Deployment is putting the model to work in the business. Nothing has been rolled out yet.",
          "Data Preparation": "Data Preparation is cleaning, transforming and encoding the data BEFORE modeling."})

FQ("F1-03", "Concepts", "F1",
   "A grocery chain has two years of loyalty-card purchases but no labels of any kind. It wants to discover natural "
   "groups of shoppers for marketing. Which approach fits?",
   ["Unsupervised learning, such as K-Means clustering",
    "Supervised classification with a yes/no target",
    "Supervised regression with a numeric target",
    "A train/test split followed by an accuracy score"],
   "Unsupervised learning, such as K-Means clustering",
   "With no target variable there is nothing to predict, so this is unsupervised learning. Clustering finds groups of "
   "similar customers (market segmentation), the Week 9 use case. Supervised models need a labeled target.",
   source="Final review page: unsupervised vs supervised", skills=("prep", "cluster"),
   traps={"Supervised classification with a yes/no target":
          "Classification needs a labeled categorical target (for example churned yes/no). Here there are no labels.",
          "Supervised regression with a numeric target":
          "Regression needs a numeric target to predict. The chain wants groups, not a predicted number.",
          "A train/test split followed by an accuracy score":
          "Accuracy compares predictions with known answers. With no labels there are no known answers to compare with."})

FQ("F1-04", "Concepts", "F1",
   "Which business question calls for a REGRESSION model rather than a classification model?",
   ["Will this hotel booking be canceled or kept?",
    "Is this card transaction fraud or legitimate?",
    "Will this prospect answer the scheduled phone call?",
    "What nightly price should this Airbnb listing be able to charge?"],
   "What nightly price should this Airbnb listing be able to charge?",
   "Regression predicts a continuous number (a price). The other three predict a category with two classes (canceled / "
   "kept, fraud / legitimate, answered / not answered), which makes them classification problems.",
   source="Final review page: classification vs regression", skills=("prep",),
   traps={"Will this hotel booking be canceled or kept?":
          "Canceled vs kept is a category with two classes, so it is classification (Week 12 assignment).",
          "Is this card transaction fraud or legitimate?": "Fraud vs legitimate is a yes/no label: classification.",
          "Will this prospect answer the scheduled phone call?":
          "Answered vs not answered is a 0/1 label: classification (AdviseInvest, Week 10)."})

FQ("F1-05", "Concepts", "F1",
   "Which value is correctly matched with its Python data type?",
   ["3.0 is an int", "[1, 2, 3] is a dict", '"84101" (inside quotes) is a str', "True is a str"],
   '"84101" (inside quotes) is a str',
   "Anything inside quotes is a string (str), even when it looks like a number. 3.0 has a decimal point so it is a "
   "float, square brackets make a list, and True / False are bool values.",
   source="Final review page: Python data types", skills=("prep",),
   traps={"3.0 is an int": "A number with a decimal point is a float. The int would be 3.",
          "[1, 2, 3] is a dict": "Square brackets make a list. A dict uses curly braces with key: value pairs.",
          "True is a str": 'True and False without quotes are bool values. "True" in quotes would be a str.'})

FQ("F1-06", "Concepts", "F1",
   "A store_number column (101, 102, 205, ...) was read in as an integer. Why would an analyst convert it to a "
   "category before analysis?",
   ["Categories use decimals, which makes the store numbers more precise",
    "The numbers are labels, so averaging or ranking them has no meaning",
    "Integer columns cannot be used in a groupby",
    "Converting to a category fills in the missing store numbers"],
   "The numbers are labels, so averaging or ranking them has no meaning",
   "A store number identifies a store; it does not measure anything. Left as a number, a summary or a model would act "
   "as if store 205 were 'more' than store 101. The data type should follow what the values MEAN, not how they look.",
   source="Final review page: data types", skills=("prep",),
   traps={"Categories use decimals, which makes the store numbers more precise":
          "A category is a set of labels, not a more precise number.",
          "Integer columns cannot be used in a groupby":
          "You can group by an integer column. The issue is the meaning of the values, not what pandas allows.",
          "Converting to a category fills in the missing store numbers":
          "Changing the data type does not fill in anything. Missing values need fillna or dropna."})

FQ("F1-07", "Concepts", "F1",
   "Which of these is a MULTIVARIATE (two or more variables) analysis rather than a univariate one?",
   ["A scatter plot of square footage against rent price", "A histogram of rent price",
    "The median number of bedrooms", "A count of listings in each city"],
   "A scatter plot of square footage against rent price",
   "Univariate analysis describes ONE variable at a time (its distribution, center or counts). A scatter plot looks at "
   "the relationship between TWO variables, so it is multivariate (bivariate).",
   source="Final review page: EDA, univariate vs multivariate", skills=("prep",),
   traps={"A histogram of rent price": "A histogram shows the distribution of one variable.",
          "The median number of bedrooms": "A median summarizes one variable.",
          "A count of listings in each city": "Counting the categories of one variable (city) is still univariate."})

FQ("F1-08", "Concepts", "F1",
   "You want to compare the spread of nightly prices across five room types and spot unusually expensive listings in "
   "each. Which chart fits best?",
   ["A pie chart of the five room types", "A line chart of price by listing id",
    "One histogram of all prices together", "Box plots of price, one for each room type"],
   "Box plots of price, one for each room type",
   "Side-by-side box plots compare a numeric variable across categories: each box shows the median and the spread, and "
   "the points beyond the whiskers are the outliers.",
   source="Final review page: data visualization basic concepts", skills=("prep",),
   traps={"A pie chart of the five room types":
          "A pie chart shows each room type's share of the listings. It says nothing about price.",
          "A line chart of price by listing id":
          "A line chart is for a trend over time. Listing id is only a label, so the line would be meaningless.",
          "One histogram of all prices together":
          "One combined histogram shows the overall distribution but hides the comparison between room types."})

FQ("F1-09", "Concepts", "F1",
   "Which of these tasks belong to the Data Preparation phase? (Select all that apply)",
   ["Removing duplicate rows", "Writing the business objective and success criteria",
    "Filling in or dropping missing values", "One-hot encoding a categorical column",
    "Rolling the finished model out to the call center"],
   ["Removing duplicate rows", "Filling in or dropping missing values", "One-hot encoding a categorical column"],
   "Data Preparation is cleaning (duplicates, missing values, outliers, data types) and transforming (scaling, binning, "
   "encoding, merging) so a model can use the data. Objectives belong to Business Understanding and rollout belongs to "
   "Deployment.",
   kind="multi", source="Final review page: data preparation and transformation", skills=("prep",),
   traps={"Writing the business objective and success criteria": "That is Business Understanding, the first phase.",
          "Rolling the finished model out to the call center": "That is Deployment, the last phase."})

FQ("F1-10", "Concepts", "F1",
   "Why are outliers examined before a model is built?",
   ["Models refuse to run when a column contains a very large value",
    "Outliers are always data-entry errors, so they must always be deleted",
    "Extreme values may be errors, and they can pull the mean and many models toward them",
    "Outliers only matter for categorical columns such as city"],
   "Extreme values may be errors, and they can pull the mean and many models toward them",
   "An outlier can be a mistake (a negative price) or a real but rare case. Either way it can distort averages, scaling "
   "and distance-based or regression models, so you look at it, check it against business rules, and then decide to "
   "fix, cap, remove or keep it.",
   source="Final review page: outliers", skills=("prep",),
   traps={"Models refuse to run when a column contains a very large value":
          "Most models run fine with extreme values. The risk is a distorted result, not an error message.",
          "Outliers are always data-entry errors, so they must always be deleted":
          "Some outliers are real (one very large customer). You check business rules before deleting anything.",
          "Outliers only matter for categorical columns such as city":
          "Outliers are NUMERIC values far from the rest of the data."})

FQ("F1-11", "Concepts", "F1",
   "A team trains a model on all 10,000 customers and then reports 99% accuracy measured on those same 10,000 "
   "customers. What is the problem?",
   ["Nothing is wrong: 99% proves the model is ready to deploy",
    "The score cannot show how the model does on new customers, because it was graded on data it had already seen",
    "Accuracy can only be calculated on training data, so the real number is even higher",
    "The dataset is too large, so the model must be underfitting"],
   "The score cannot show how the model does on new customers, because it was graded on data it had already seen",
   "A model can memorize its training data. Holding out a test set (for example 20-30% of the rows) and scoring the "
   "model there estimates how it will do on unseen data, which is what the business cares about.",
   source="Final review page: splitting data - training/testing", skills=("prep", "build"),
   traps={"Nothing is wrong: 99% proves the model is ready to deploy":
          "A high score on the training rows may only mean the model memorized them (overfitting).",
          "Accuracy can only be calculated on training data, so the real number is even higher":
          "Accuracy can be calculated on any labeled data. The honest number comes from rows held out of training.",
          "The dataset is too large, so the model must be underfitting":
          "A near-perfect training score points toward overfitting, not underfitting, and more data is not a problem."})

FQ("F1-12", "Concepts", "F1",
   "Match each data transformation with what it does.",
   None, None,
   "Standardization puts features on a common scale (z-scores). Binning (pd.cut) turns numbers into ranges. One-hot "
   "encoding (pd.get_dummies) turns categories into 0/1 columns. Merging joins tables on a key. Imputation replaces "
   "missing values (fillna).",
   kind="match", source="Final review page: data transformation", skills=("prep",),
   pairs=[("Standardization", "Rescales a numeric column to mean 0 and standard deviation 1"),
          ("Binning", "Groups a numeric column into ranges such as Low / Mid / High"),
          ("One-hot encoding", "Creates a separate 0/1 column for each category"),
          ("Merging", "Combines two tables by matching rows on a shared key column"),
          ("Imputation", "Fills in missing values with a substitute such as the median")])


# ----- Code questions: "which Python code would work for a specific task?" -----
_FKC_BANK = """
bank = pd.DataFrame({
    'age': [25, 32, 47, 51, 38, 29, 60, 44, 35, 53, 41, 27, 58, 33, 49, 36, 62, 30, 45, 55],
    'balance': [500, 1200, 3000, 4100, 900, 300, 5200, 2500, 1500, 3900,
                2200, 400, 4800, 800, 3300, 1100, 5600, 700, 2700, 4300],
    'subscribed': [0, 0, 1, 1, 0, 0, 1, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1]})
X = bank[['age', 'balance']]
y = bank['subscribed']
"""
_FKC_BANK_SPLIT = _FKC_BANK + """
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
"""
_FKC_BANK_CONTEXT = ("BANK MARKETING (made-up sample in the style of the Week 10 demo): 20 customers. "
                     "X holds the features age and balance. y is subscribed (1 = yes, 0 = no).")
_FKC_SHOPPERS = """
from sklearn.preprocessing import StandardScaler
df = pd.DataFrame({'Annual Income (k$)': [15, 16, 17, 60, 62, 64, 120, 125, 130],
                   'Spending': [80, 85, 78, 50, 48, 52, 15, 20, 12],
                   'Visits': [12, 14, 11, 6, 7, 5, 2, 3, 1]})
X_scaled = StandardScaler().fit_transform(df[['Annual Income (k$)', 'Spending', 'Visits']])
from sklearn.cluster import KMeans
"""
_FKC_RENT_SPLIT = """
from sklearn.model_selection import train_test_split
rent = pd.DataFrame({'sqft': [450, 520, 600, 680, 750, 820, 900, 980, 1050, 1150, 1250, 1400],
                     'price': [1650, 1700, 1950, 2000, 2250, 2200, 2500, 2550, 2800, 2900, 3200, 3400]})
X = rent[['sqft']]
y = rent['price']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
"""

FQ("FK1", "Code Reading", "PY",
   "Which code shows the MEDIAN income of the Megatelco customers?",
   ["median(df['income'])", "df['income'].median()", "df.median['income']", "df['income'].middle()"],
   "df['income'].median()",
   "Pick the column with df['income'], then call the method with parentheses: .median(). It is the same pattern as "
   ".mean(), .max() and .sum() in the labs: DataFrame, then column, then the statistic.",
   data="megatelco", src="df['income'].median()", hide_src=True,
   source="Final review page: compare Python code snippets", skills=("prep",),
   traps={"median(df['income'])": "No stand-alone median() function is loaded. In pandas the statistic is a METHOD "
                                  "you call on the column.",
          "df.median['income']": "Square brackets right after df.median try to index the method itself. Select the "
                                 "column first, then call .median().",
          "df['income'].middle()": "pandas has no .middle() method. The middle value is .median()."})

FQ("FK2", "Code Reading", "PY",
   "Which code returns the AVERAGE income for the customers who left and for the customers who stayed?",
   ["df.groupby('income')['leave'].mean()", "df.groupby('leave')['income'].count()",
    "df.mean('income', by='leave')", "df.groupby('leave')['income'].mean()"],
   "df.groupby('leave')['income'].mean()",
   "groupby('leave') makes one group per value of leave (LEAVE, STAY), ['income'] picks the column to summarize, and "
   ".mean() averages it inside each group. Pattern: df.groupby(GROUP COLUMN)[VALUE COLUMN].statistic().",
   data="megatelco", src="df.groupby('leave')['income'].mean()", hide_src=True,
   source="Final review page: compare Python code snippets", skills=("prep",),
   traps={"df.groupby('income')['leave'].mean()": "The two columns are swapped: this groups by income and tries to "
                                                  "average the text column leave.",
          "df.groupby('leave')['income'].count()": "Right grouping, wrong statistic: .count() gives HOW MANY customers "
                                                   "have an income value in each group, not the average.",
          "df.mean('income', by='leave')": "DataFrame.mean() has no 'by' argument. Grouping is done with .groupby()."})

FQ("FK3", "Code Reading", "PY",
   "Before building a churn model you want the baseline: the SHARE (proportion) of customers who stayed vs left. "
   "Which code shows it?",
   ["df['leave'].value_counts(normalize=True)", "df['leave'].value_counts()", "df['leave'].mean()",
    "df['leave'].count(normalize=True)"],
   "df['leave'].value_counts(normalize=True)",
   "value_counts() counts each category, and normalize=True turns the counts into proportions that add up to 1. In the "
   "sample 55% stayed, so a model that always says STAY would be right 55% of the time. A useful model has to beat "
   "that baseline.",
   data="megatelco", src="df['leave'].value_counts(normalize=True)", hide_src=True,
   source="Week 10 assignment (AdviseInvest): base probability", skills=("prep", "build"),
   traps={"df['leave'].value_counts()": "Close, but this gives COUNTS (22 and 18), not shares. normalize=True is what "
                                        "converts them to proportions.",
          "df['leave'].mean()": "leave holds the text STAY / LEAVE, and text cannot be averaged. (The mean trick only "
                                "works on a 0/1 column.)",
          "df['leave'].count(normalize=True)": ".count() returns one number (how many non-missing values) and has no "
                                               "normalize option."})

FQ("FK4", "Code Reading", "PY",
   "Which code shows HOW MANY missing values each column has?",
   ["df.isnull().count()", "df.missing()", "df.isnull().sum()", "df.dropna().sum()"],
   "df.isnull().sum()",
   "df.isnull() turns every cell into True (missing) or False. Summing counts the Trues, because True counts as 1, so "
   "you get the number of missing values in each column.",
   data="megatelco", src="df.isnull().sum()", hide_src=True,
   source="Final review page: missing data", skills=("prep",),
   traps={"df.isnull().count()": ".count() counts every cell of the True/False table, so it returns the number of "
                                 "rows (40) for every column, not the number of missing values.",
          "df.missing()": "pandas has no .missing() method.",
          "df.dropna().sum()": "This first DROPS every row that has a missing value and then adds up what is left. It "
                               "never counts the missing values."})

FQ("FK5", "Code Reading", "PY",
   "What does the middle line of this code do?",
   ["Removes every row that has a missing value in any column",
    "Removes only the rows where income is missing",
    "Fills the missing income values with 0",
    "Deletes the income column because it has missing values"],
   "Removes only the rows where income is missing",
   "dropna() drops ROWS that have missing values. subset=['income'] tells it to look only at income, so a row is "
   "removed only when its income is missing. The sample goes from 40 rows to 38 because 2 incomes are missing.",
   data="megatelco",
   src="""
     print(len(df))
     df = df.dropna(subset=['income'])
     print(len(df))
   """,
   source="Final review page: missing data", skills=("prep",),
   traps={"Removes every row that has a missing value in any column":
          "That is df.dropna() with no subset. With subset=['income'] only a missing income removes a row, so rows "
          "with other gaps stay.",
          "Fills the missing income values with 0": "Filling is fillna(). dropna() removes rows instead of filling them.",
          "Deletes the income column because it has missing values":
          "Rows are removed, not the column. Dropping a column is df.drop(columns=['income'])."})

FQ("FK6", "Code Reading", "PY",
   "Two Megatelco customers have no income value. Which code fills those blanks with the median income and keeps the "
   "result in the DataFrame?",
   ["df['income'] == df['income'].fillna(df['income'].median())",
    "df['income'] = df['income'].dropna()",
    "df['income'] = df['income'].fillna(df['income'].median())",
    "df['income'] = df['income'].fillna('median')"],
   "df['income'] = df['income'].fillna(df['income'].median())",
   "fillna(value) replaces missing values with the value you give it, here the column's own median. The single = "
   "stores the filled column back in df, so the count of missing incomes drops from 2 to 0.",
   data="megatelco",
   src="""
     print(df['income'].isnull().sum())
     df['income'] = df['income'].fillna(df['income'].median())
     print(df['income'].isnull().sum())
   """, hide_src=True,
   source="Final review page: missing data", skills=("prep",),
   traps={"df['income'] == df['income'].fillna(df['income'].median())":
          "== only COMPARES the two sides and throws the result away. Nothing is stored, so the blanks are still there.",
          "df['income'] = df['income'].dropna()":
          "dropna() removes the missing entries, but when the shorter column is stored back those two rows have no "
          "value again. Nothing was filled.",
          "df['income'] = df['income'].fillna('median')":
          "This writes the WORD 'median' into the blanks instead of the median number, which also turns a numeric "
          "column into mixed text."})

FQ("FK7", "Code Reading", "PY",
   "What is the purpose of the first line of this code?",
   ["Stores reported_satisfaction as a categorical variable with a fixed set of levels",
    "Creates a separate 0/1 column for each satisfaction level",
    "Sorts the rows from low to high satisfaction",
    "Replaces the words low, avg and high with the numbers 1, 2 and 3"],
   "Stores reported_satisfaction as a categorical variable with a fixed set of levels",
   ".astype('category') changes the column's data type from plain text to category: the same labels, stored as a "
   "fixed set of levels (avg, high, low). The values you see do not change, and the = stores the converted column back.",
   data="megatelco",
   src="""
     df['reported_satisfaction'] = df['reported_satisfaction'].astype('category')
     print(df['reported_satisfaction'].dtype)
     print(df['reported_satisfaction'].cat.categories.tolist())
   """,
   source="Final review page: data types", skills=("prep",),
   traps={"Creates a separate 0/1 column for each satisfaction level":
          "That is one-hot encoding with pd.get_dummies(). astype('category') keeps ONE column.",
          "Sorts the rows from low to high satisfaction":
          "Changing a data type does not reorder rows. Sorting is sort_values().",
          "Replaces the words low, avg and high with the numbers 1, 2 and 3":
          "The labels stay as words. Changing the data type does not rewrite the values you see."})

FQ("FK8", "Code Reading", "PY",
   "A model needs numbers, but operating_system holds the text values Android and IOS. Which code one-hot encodes "
   "that column?",
   ["df.get_dummies('operating_system')", "pd.one_hot(df['operating_system'])",
    "df['operating_system'].astype('int')", "pd.get_dummies(df, columns=['operating_system'])"],
   "pd.get_dummies(df, columns=['operating_system'])",
   "get_dummies is a pandas FUNCTION (pd.get_dummies), not a DataFrame method. With columns=[...] it replaces that "
   "column with one 0/1 (True/False) column per category: operating_system_Android and operating_system_IOS.",
   data="megatelco",
   src="""
     encoded = pd.get_dummies(df, columns=['operating_system'])
     print(encoded.columns.tolist()[-2:])
     encoded[['operating_system_Android', 'operating_system_IOS']].head()
   """, hide_src=True,
   source="Final review page: encoding / one-hot", skills=("prep",),
   traps={"df.get_dummies('operating_system')": "A DataFrame has no .get_dummies() method. It is called from pandas: "
                                                "pd.get_dummies(df, ...).",
          "pd.one_hot(df['operating_system'])": "pandas has no one_hot function. Its one-hot encoder is get_dummies.",
          "df['operating_system'].astype('int')": "astype('int') tries to read the text 'IOS' as a whole number and "
                                                  "fails. Encoding categories needs get_dummies."})

FQ("FK9", "Code Reading", "PY",
   "A rental DataFrame df has a numeric price column. Which code adds a price_segment column that labels each listing "
   "Low (up to 2000), Mid (2000 to 4000) or High (above 4000)?",
   ["df['price_segment'] = pd.cut(df['price'], bins=[0, 2000, 4000, float('inf')], labels=['Low', 'Mid', 'High'])",
    "df['price_segment'] = pd.cut(df['price'], labels=['Low', 'Mid', 'High'])",
    "df['price_segment'] = df['price'].bins([0, 2000, 4000])",
    "df['price_segment'] = pd.get_dummies(df['price'])"],
   "df['price_segment'] = pd.cut(df['price'], bins=[0, 2000, 4000, float('inf')], labels=['Low', 'Mid', 'High'])",
   "pd.cut() bins a numeric column: bins lists the cut points (4 edges make 3 ranges) and labels names each range. This "
   "is the manual segmentation from the Week 9 lab, useful when the business already has its own thresholds.",
   setup="df = pd.DataFrame({'price': [1500, 2600, 4800, 3200, 1900, 5200], 'beds': [1, 2, 3, 2, 0, 4]})",
   src="""
     df['price_segment'] = pd.cut(df['price'], bins=[0, 2000, 4000, float('inf')], labels=['Low', 'Mid', 'High'])
     df
   """, hide_src=True,
   source="Week 9 lab: manual price segments", skills=("prep",),
   traps={"df['price_segment'] = pd.cut(df['price'], labels=['Low', 'Mid', 'High'])":
          "pd.cut has to be told where to cut. Without bins it stops with an error.",
          "df['price_segment'] = df['price'].bins([0, 2000, 4000])":
          "A column has no .bins() method. Binning is done with the pandas function pd.cut().",
          "df['price_segment'] = pd.get_dummies(df['price'])":
          "get_dummies makes a 0/1 column for every different price. It does not group prices into ranges."})

FQ("FK10", "Code Reading", "PY",
   "The Megatelco sample has 40 rows, and one customer appears twice with every column identical. What does this code "
   "print?",
   ["40 then 40", "40 then 38", "40 then 39", "39 then 39"],
   "40 then 39",
   "drop_duplicates() removes rows that are exact copies of an earlier row and keeps the first copy. One extra copy is "
   "removed, so 40 rows become 39. The first print runs before anything is removed.",
   data="megatelco",
   src="""
     print(len(df))
     df = df.drop_duplicates()
     print(len(df))
   """,
   source="Final review page: duplicate data", skills=("prep",),
   traps={"40 then 40": "That would happen if the result were not stored. Here df = ... saves the de-duplicated table, "
                        "so the second count changes.",
          "40 then 38": "Only the EXTRA copy is removed. The first occurrence of the duplicated customer is kept, so "
                        "one row disappears, not two.",
          "39 then 39": "The first print runs before drop_duplicates, so it still shows all 40 rows."})

FQ("FK11", "Code Reading", "PY",
   "Which code keeps only the customers who LEFT and whose income is above 100000?",
   ["df[df['leave'] == 'LEAVE' and df['income'] > 100000]",
    "df[(df['leave'] = 'LEAVE') & (df['income'] > 100000)]",
    "df['leave' == 'LEAVE' & 'income' > 100000]",
    "df[(df['leave'] == 'LEAVE') & (df['income'] > 100000)]"],
   "df[(df['leave'] == 'LEAVE') & (df['income'] > 100000)]",
   "Each condition goes in its own parentheses and the two are joined with & (and). == tests for equality. The "
   "True/False result inside df[...] keeps only the rows where both conditions are True.",
   data="megatelco",
   src="""
     left_high = df[(df['leave'] == 'LEAVE') & (df['income'] > 100000)]
     print(len(left_high))
     left_high[['leave', 'income']].head()
   """, hide_src=True,
   source="Final review page: compare Python code snippets", skills=("prep",),
   traps={"df[df['leave'] == 'LEAVE' and df['income'] > 100000]":
          "The Python word 'and' cannot compare whole columns row by row. pandas needs & with each condition in "
          "parentheses.",
          "df[(df['leave'] = 'LEAVE') & (df['income'] > 100000)]":
          "A single = is assignment, not a comparison, so this is a syntax error. Testing equality needs ==.",
          "df['leave' == 'LEAVE' & 'income' > 100000]":
          "The column names are bare text here instead of df['leave'] and df['income'], so no column is ever compared."})

FQ("FK12", "Code Reading", "PY",
   "customers has one row per customer (customer_id, plan_id). plans has one row per plan (plan_id, monthly_fee). "
   "Which code adds the monthly_fee to each customer row by matching on plan_id?",
   ["pd.concat([customers, plans])", "pd.merge(customers, plans, on='plan_id', how='left')",
    "customers.merge(plans, by='plan_id')", "pd.merge(customers, plans, on='customer_id')"],
   "pd.merge(customers, plans, on='plan_id', how='left')",
   "pd.merge() joins two tables on a shared key column. on='plan_id' names the key, and how='left' keeps every customer "
   "row and brings in the columns of the matching plan.",
   setup="""
     customers = pd.DataFrame({'customer_id': [1, 2, 3, 4], 'plan_id': ['A', 'B', 'A', 'B']})
     plans = pd.DataFrame({'plan_id': ['A', 'B'], 'monthly_fee': [30, 50]})
   """,
   src="""
     merged = pd.merge(customers, plans, on='plan_id', how='left')
     merged
   """, hide_src=True,
   source="Final review page: merging", skills=("prep",),
   traps={"pd.concat([customers, plans])": "concat STACKS the plans rows underneath the customer rows. It does not "
                                           "match anything on plan_id.",
          "customers.merge(plans, by='plan_id')": "The argument is called on, not by, so this stops with an error.",
          "pd.merge(customers, plans, on='customer_id')": "customer_id is not in the plans table, so it cannot be the "
                                                          "key. The column both tables share is plan_id."})

FQ("FK13", "Code Reading", "PY",
   "Which code holds out 20% of the rows for TESTING and stores the four pieces under the correct names?",
   ["X_train, y_train, X_test, y_test = train_test_split(X, y, test_size=0.2, random_state=42)",
    "X_train, X_test, y_train, y_test = train_test_split(X, y, train_size=0.2, random_state=42)",
    "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)",
    "train, test = train_test_split(X, y, test_size=0.2, random_state=42)"],
   "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)",
   "train_test_split returns four objects in a fixed order: X_train, X_test, y_train, y_test (both X pieces first, then "
   "both y pieces). test_size=0.2 puts 20% of the rows in the test set, and random_state makes the split repeatable.",
   context=_FKC_BANK_CONTEXT, setup=_FKC_BANK,
   src="""
     from sklearn.model_selection import train_test_split
     X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
     print(X_train.shape, X_test.shape)
   """, hide_src=True,
   source="Week 10 demo: train/test split", skills=("build",),
   traps={"X_train, y_train, X_test, y_test = train_test_split(X, y, test_size=0.2, random_state=42)":
          "The code runs, but the names are wrong: the second object returned is X_test, so 'y_train' would really "
          "hold test FEATURES.",
          "X_train, X_test, y_train, y_test = train_test_split(X, y, train_size=0.2, random_state=42)":
          "train_size=0.2 uses only 20% of the rows for training and leaves 80% for testing, the reverse of what was "
          "asked.",
          "train, test = train_test_split(X, y, test_size=0.2, random_state=42)":
          "With X and y the function returns FOUR objects, so unpacking into two names stops with an error."})

FQ("FK14", "Code Reading", "PY",
   "The data is already split into X_train, X_test, y_train and y_test, and clf is a DecisionTreeClassifier with "
   "max_depth=3. Which code trains the tree and then predicts the held-out customers?",
   ["clf.fit(X_train, y_train); y_pred = clf.predict(X_test)",
    "clf.fit(X_test, y_test); y_pred = clf.predict(X_test)",
    "clf.fit(X_train, y_train); y_pred = clf.predict(y_test)",
    "clf.predict(X_train, y_train); y_pred = clf.fit(X_test)"],
   "clf.fit(X_train, y_train); y_pred = clf.predict(X_test)",
   "fit() learns from the TRAINING features and labels. predict() then takes only FEATURES, here the test features, and "
   "returns predicted labels that you later compare with y_test. max_depth=3 limits the tree to 3 levels of splits.",
   context=_FKC_BANK_CONTEXT, setup=_FKC_BANK_SPLIT + """
from sklearn.tree import DecisionTreeClassifier
clf = DecisionTreeClassifier(max_depth=3, random_state=42)
""",
   src="""
     clf.fit(X_train, y_train)
     y_pred = clf.predict(X_test)
     print(y_pred)
   """, hide_src=True,
   source="Week 10 demo: DecisionTreeClassifier", skills=("build", "trees"),
   traps={"clf.fit(X_test, y_test); y_pred = clf.predict(X_test)":
          "This trains on the test data and then predicts the same rows, so the model is graded on answers it has "
          "already seen. The test set must stay unseen.",
          "clf.fit(X_train, y_train); y_pred = clf.predict(y_test)":
          "predict() needs features (X_test). y_test holds the true answers, which are only used afterward for scoring.",
          "clf.predict(X_train, y_train); y_pred = clf.fit(X_test)":
          "fit and predict are swapped: a model cannot predict before it has been fit, and fit needs both features "
          "and labels."})

FQ("FK15", "Code Reading", "PY",
   "Which code scales the features the way the Week 12 lab does: learn the mean and standard deviation from the "
   "TRAINING data only, then apply that same scaling to the test data?",
   ["X_train_s = scaler.fit_transform(X_train); X_test_s = scaler.fit_transform(X_test)",
    "X_train_s = scaler.fit_transform(X_train); X_test_s = scaler.transform(X_test)",
    "X_train_s = scaler.transform(X_train); X_test_s = scaler.fit(X_test)",
    "X_train_s = scaler.fit(X_train); X_test_s = scaler.fit(X_test)"],
   "X_train_s = scaler.fit_transform(X_train); X_test_s = scaler.transform(X_test)",
   "fit_transform() on the training data learns the mean and standard deviation and scales it. transform() on the test "
   "data reuses those training numbers. Fitting the scaler on test data would let information from the test set leak "
   "into the process.",
   context=_FKC_BANK_CONTEXT, setup=_FKC_BANK_SPLIT + """
from sklearn.preprocessing import StandardScaler
scaler = StandardScaler()
""",
   src="""
     X_train_s = scaler.fit_transform(X_train)
     X_test_s = scaler.transform(X_test)
     print(scaler.mean_)
     print(X_test_s.round(2))
   """, hide_src=True,
   source="Week 12 lab: scaler fit only on the training data", skills=("build",),
   traps={"X_train_s = scaler.fit_transform(X_train); X_test_s = scaler.fit_transform(X_test)":
          "The second fit_transform re-learns the mean and standard deviation from the TEST data, so train and test "
          "end up on different scales and test information is used.",
          "X_train_s = scaler.transform(X_train); X_test_s = scaler.fit(X_test)":
          "transform() cannot run before the scaler has been fit, and fitting on the test data is the leak the lab "
          "warns about.",
          "X_train_s = scaler.fit(X_train); X_test_s = scaler.fit(X_test)":
          "fit() only LEARNS the numbers and returns the scaler itself. Nothing gets scaled, and the second fit "
          "replaces the training numbers with test numbers."})

FQ("FK16", "Code Reading", "PY",
   "X_scaled holds the standardized income, spending and visits of the shoppers in df. Which code puts each shopper "
   "into one of 3 clusters and stores the cluster label in a new column?",
   ["df['Cluster'] = KMeans(k=3, random_state=42).fit_predict(X_scaled)",
    "df['Cluster'] = KMeans(n_clusters=3, random_state=42).predict(X_scaled)",
    "df['Cluster'] = KMeans(n_clusters=3, random_state=42).fit_predict(X_scaled)",
    "df['Cluster'] = KMeans(n_clusters=3, random_state=42).fit(X_scaled)"],
   "df['Cluster'] = KMeans(n_clusters=3, random_state=42).fit_predict(X_scaled)",
   "The number of clusters is set with n_clusters. fit_predict() finds the clusters AND returns a label (0, 1 or 2) for "
   "every row, which is what goes in the new column. There is no y, because clustering is unsupervised.",
   context="RETAIL SHOPPERS (made-up sample in the style of the Week 9 demo): 9 shoppers in df with the columns "
           "'Annual Income (k$)', 'Spending' and 'Visits'. X_scaled is those 3 columns after StandardScaler.",
   setup=_FKC_SHOPPERS,
   src="""
     df['Cluster'] = KMeans(n_clusters=3, random_state=42).fit_predict(X_scaled)
     df
   """, hide_src=True,
   source="Week 9 demo: customer segmentation with K-Means", skills=("cluster",),
   traps={"df['Cluster'] = KMeans(k=3, random_state=42).fit_predict(X_scaled)":
          "The argument is n_clusters, not k. KMeans(k=3) stops with an error.",
          "df['Cluster'] = KMeans(n_clusters=3, random_state=42).predict(X_scaled)":
          "predict() cannot run on a model that has not been fit yet. fit_predict() does both steps.",
          "df['Cluster'] = KMeans(n_clusters=3, random_state=42).fit(X_scaled)":
          "fit() returns the model object itself, not the labels, so the column would not hold cluster numbers."})

FQ("FK17", "Code Reading", "PY",
   "What do the two settings in the RandomForestClassifier line do?",
   ["Build 3 trees, each trained on 50 rows",
    "Build 50 trees and keep only the 3 most accurate",
    "Build one tree with 50 leaves that uses 3 features",
    "Build 50 trees, each limited to 3 levels of splits"],
   "Build 50 trees, each limited to 3 levels of splits",
   "n_estimators is the number of trees in the forest, and max_depth caps how many levels of splits each tree may have. "
   "A random forest combines the predictions of all its trees. feature_importances_ then shows how much each feature "
   "drove the splits (Week 10 lab).",
   context=_FKC_BANK_CONTEXT, setup=_FKC_BANK_SPLIT,
   src="""
     from sklearn.ensemble import RandomForestClassifier
     rf = RandomForestClassifier(n_estimators=50, max_depth=3, random_state=42)
     rf.fit(X_train, y_train)
     print(len(rf.estimators_))
     pd.Series(rf.feature_importances_, index=X.columns)
   """,
   source="Week 10 lab: RandomForestClassifier(n_estimators=50, max_depth=3)", skills=("trees",),
   traps={"Build 3 trees, each trained on 50 rows":
          "The two numbers are swapped, and max_depth is about levels of splits, not rows.",
          "Build 50 trees and keep only the 3 most accurate":
          "A random forest keeps ALL of its trees and combines their votes. max_depth has nothing to do with picking "
          "the best trees.",
          "Build one tree with 50 leaves that uses 3 features":
          "n_estimators counts trees, so there are 50 of them, not one. max_depth limits levels, not features."})

FQ("FK18", "Code Reading", "PY",
   "y_test holds the true classes and y_pred holds the model's predictions. Which line prints precision, recall and "
   "F1 for each class in one table?",
   ["print(accuracy_score(y_test, y_pred))", "print(confusion_matrix(y_test, y_pred))",
    "print(y_pred.describe())", "print(classification_report(y_test, y_pred))"],
   "print(classification_report(y_test, y_pred))",
   "classification_report(y_true, y_pred) prints precision, recall, f1-score and support for every class. "
   "accuracy_score returns one number, and confusion_matrix returns the table of counts those metrics are calculated "
   "from.",
   setup="""
     from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
     y_test = [1, 1, 1, 1, 0, 0, 0, 0, 0, 0]
     y_pred = [1, 1, 0, 0, 0, 0, 0, 0, 0, 1]
   """,
   src="print(classification_report(y_test, y_pred))", hide_src=True,
   source="Week 12 demo: classification_report", skills=("metrics",),
   traps={"print(accuracy_score(y_test, y_pred))":
          "accuracy_score gives a single number: the share of all predictions that were right. No precision, recall "
          "or F1.",
          "print(confusion_matrix(y_test, y_pred))":
          "The confusion matrix shows the COUNTS (true / false positives and negatives). You would still have to "
          "calculate precision and recall from it yourself.",
          "print(y_pred.describe())":
          "describe() is for summary statistics such as the mean and max. It is not a model metric, and it never "
          "looks at y_test."})

FQ("FK19", "Code Reading", "PY",
   "This code prints [[5 1] [2 2]]. scikit-learn puts the ACTUAL classes in the rows and the PREDICTED classes in the "
   "columns, with class 0 first. Which statement reads the result correctly?",
   ["2 cases that really were class 0 were predicted as class 1 (false positives)",
    "5 cases were correctly predicted as class 1 (true positives)",
    "2 cases that really were class 1 were predicted as class 0 (false negatives)",
    "The model got 5 of the 10 cases right"],
   "2 cases that really were class 1 were predicted as class 0 (false negatives)",
   "Row 1 is actual class 0: 5 predicted 0 (true negatives) and 1 predicted 1 (false positive). Row 2 is actual class "
   "1: 2 predicted 0 (false negatives) and 2 predicted 1 (true positives). Correct predictions sit on the diagonal: "
   "5 + 2 = 7 of 10.",
   src="""
     from sklearn.metrics import confusion_matrix
     y_test = [1, 1, 1, 1, 0, 0, 0, 0, 0, 0]
     y_pred = [1, 1, 0, 0, 0, 0, 0, 0, 0, 1]
     print(confusion_matrix(y_test, y_pred))
   """,
   source="Week 10 lab: confusion_matrix(y_test, y_pred)", skills=("metrics",),
   traps={"2 cases that really were class 0 were predicted as class 1 (false positives)":
          "The false positives are in row 1, column 2 (actual 0, predicted 1). That cell holds 1, not 2.",
          "5 cases were correctly predicted as class 1 (true positives)":
          "The 5 is in the actual-0, predicted-0 cell, so those are true NEGATIVES. The true positives are the 2 in "
          "the bottom-right cell.",
          "The model got 5 of the 10 cases right": "Correct predictions are on the diagonal: 5 + 2 = 7 of 10."})

FQ("FK20", "Code Reading", "PY",
   "A linear regression predicts apartment rent from square footage. What does the number printed by the last line "
   "tell you?",
   ["The average size of the prediction errors, in dollars",
    "The share of the variation in the test-set rents that the model explains",
    "The percent of test listings whose rent was predicted exactly right",
    "How many dollars the rent goes up for each extra square foot"],
   "The share of the variation in the test-set rents that the model explains",
   "r2_score(y_test, y_pred) is R-squared: the proportion of the variation in the actual values that the model's "
   "predictions account for. 1.0 is a perfect fit, and 0 is no better than always predicting the average rent.",
   context="RENTALS (made-up sample): 12 listings. X is sqft and y is price (the monthly rent in dollars). The "
           "data is already split into X_train, X_test, y_train and y_test with test_size=0.25.",
   setup=_FKC_RENT_SPLIT,
   src="""
     from sklearn.linear_model import LinearRegression
     from sklearn.metrics import r2_score
     model = LinearRegression()
     model.fit(X_train, y_train)
     y_pred = model.predict(X_test)
     print(round(r2_score(y_test, y_pred), 2))
   """,
   source="Week 11 demo: LinearRegression, R2 and MSE", skills=("regress",),
   traps={"The average size of the prediction errors, in dollars":
          "Error size in dollars is what MAE or RMSE reports. R-squared has no units.",
          "The percent of test listings whose rent was predicted exactly right":
          "That describes accuracy, a CLASSIFICATION metric. Regression predictions are almost never exactly right, "
          "so fit is measured with R-squared and error metrics.",
          "How many dollars the rent goes up for each extra square foot":
          "That is the coefficient (slope), which is stored in model.coef_."})

FQ("FK21", "Code Reading", "PY",
   "In this spam-filter code, what do the fit_transform and transform lines do?",
   ["Remove the stopwords and lemmatize every word in both sets of emails",
    "Train the Naive Bayes model on the training emails and predict the test emails",
    "Learn the vocabulary from the training emails and turn each email into word counts, then count those same words "
    "in the test emails",
    "Learn one vocabulary from the training emails and a separate vocabulary from the test emails"],
   "Learn the vocabulary from the training emails and turn each email into word counts, then count those same words "
   "in the test emails",
   "CountVectorizer builds a bag of words: fit_transform learns the list of words from the training emails and counts "
   "them in each email. transform reuses that same word list on the test emails, so both sets get identical columns "
   "and nothing is learned from the test data.",
   src="""
     from sklearn.feature_extraction.text import CountVectorizer
     X_train = ["win a free prize now", "meeting at noon tomorrow", "free money click now", "lunch with the team"]
     X_test = ["claim your free prize", "team meeting moved"]
     vectorizer = CountVectorizer()
     X_train_vec = vectorizer.fit_transform(X_train)
     X_test_vec = vectorizer.transform(X_test)
     print(X_train_vec.shape, X_test_vec.shape)
   """,
   source="Week 12 demo: CountVectorizer + MultinomialNB spam filter", skills=("text", "nbsvmnn"),
   traps={"Remove the stopwords and lemmatize every word in both sets of emails":
          "Those are preprocessing steps done with other tools (NLTK in Week 13). CountVectorizer's job here is "
          "turning text into counts.",
          "Train the Naive Bayes model on the training emails and predict the test emails":
          "No model is trained here. The vectorizer only converts text into numbers; MultinomialNB's fit and predict "
          "come afterward.",
          "Learn one vocabulary from the training emails and a separate vocabulary from the test emails":
          "transform does NOT learn a new vocabulary. It reuses the training vocabulary, which keeps the columns the "
          "same and avoids learning from test data."})

FQ("FK22", "Code Reading", "PY",
   "What does cv=5 make this code do?",
   ["Split the data into 5 folds, then train 5 times, each time testing on a different fold",
    "Train the model once and test it on 5 percent of the rows",
    "Build 5 trees and combine their votes",
    "Repeat the same 80/20 train/test split 5 times and return 5 identical scores"],
   "Split the data into 5 folds, then train 5 times, each time testing on a different fold",
   "This is k-fold cross-validation with k = 5: the data is cut into 5 parts, and each part takes one turn as the test "
   "set while the model trains on the other 4. You get 5 scores, and their average is a steadier estimate than one "
   "train/test split.",
   context=_FKC_BANK_CONTEXT, setup=_FKC_BANK,
   src="""
     from sklearn.model_selection import cross_val_score
     from sklearn.tree import DecisionTreeClassifier
     clf = DecisionTreeClassifier(max_depth=3, random_state=42)
     scores = cross_val_score(clf, X, y, cv=5)
     print(len(scores))
     print(scores.mean())
   """,
   source="Final review page: cross-validation, k-fold", skills=("build",),
   traps={"Train the model once and test it on 5 percent of the rows":
          "cv is the number of folds, not a percentage. Each fold here is 1/5 (20%) of the data, and every fold gets "
          "a turn as the test set.",
          "Build 5 trees and combine their votes":
          "Combining many trees is a random forest (n_estimators). Cross-validation re-trains the SAME kind of model "
          "on different splits in order to evaluate it.",
          "Repeat the same 80/20 train/test split 5 times and return 5 identical scores":
          "Each round holds out a DIFFERENT fold, so the 5 scores usually differ. That spread is part of what "
          "cross-validation shows."})


# ----- Flashcards for the Final -----
FFLASH += [
    # Week 9 - clustering
    ("K-Means", "An unsupervised algorithm that groups data into k clusters by minimizing the distance between points "
                "and their cluster's center. It assigns each point to the nearest centroid, updates the centroids, and "
                "repeats until the solution stabilizes. You choose k."),
    ("Centroid", "The center of a cluster: the average of the points assigned to it. K-Means moves the centroids each "
                 "round until they stop changing."),
    ("WCSS (inertia)", "Within-Cluster Sum of Squares: the total squared distance from each point to its own cluster's "
                       "centroid. Lower = tighter, better-defined clusters, but it always falls as k goes up, so it "
                       "cannot pick k by itself."),
    ("Elbow method", "Plot WCSS for several values of k and choose the k at the bend (the elbow), where adding another "
                     "cluster stops giving a big drop in WCSS."),
    ("Silhouette score", "How close each point is to its own cluster compared with the nearest other cluster. Ranges "
                         "from -1 to 1; higher = better clustering."),
    ("Davies-Bouldin index", "Compares how spread out each cluster is with how far it is from its most similar "
                             "neighbor. LOWER = better clustering (0 is the best possible)."),
    ("Gaussian Mixture Model (GMM)", "Soft clustering: treats the data as a mix of bell-shaped (Gaussian) groups and "
                                     "gives each point a PROBABILITY of belonging to each cluster instead of one fixed "
                                     "label. Useful when groups overlap or customers behave similarly across groups."),
    # Building and tuning models
    ("Steps in supervised learning", "Prepare the data, split it into training and testing sets, fit the model on the "
                                     "training set, predict the test set, evaluate with metrics, tune, and only then "
                                     "deploy."),
    ("Data leakage", "When the model is given information it would not have at prediction time, or information from "
                     "the test set, so results look too good. Examples: a column only known after the outcome (Product "
                     "in AdviseInvest), a feature the target was built from (price for 'affordable'), fitting a "
                     "scaler on all of the data."),
    ("Cross-validation (k-fold)", "Split the data into k folds; train on k-1 folds and test on the one left out; "
                                  "repeat so every fold is the test set once; average the scores. A more reliable "
                                  "estimate than a single train/test split."),
    ("Baseline (base rate)", "The score you would get with no model, for example by always predicting the most common "
                             "class. A model is only useful if it beats the baseline."),
    ("Bias (in a model)", "Error from a model that is too simple to capture the real pattern. High bias = "
                          "underfitting."),
    ("Variance (in a model)", "Error from a model that is too sensitive to its particular training data, noise "
                              "included. High variance = overfitting."),
    ("Bias-variance tradeoff", "As model complexity increases, bias decreases but variance increases. The goal is the "
                               "balance point where the error on NEW data is lowest."),
    ("Overfitting", "The model learns the training data too closely, noise included, and does poorly on new data. "
                    "Sign: training accuracy is much higher than test accuracy."),
    ("Underfitting", "The model is too simple to capture the pattern. Sign: both training and test accuracy are low."),
    ("Generalization", "How well a model performs on new, unseen data. It is the real goal of predictive modeling and "
                       "the reason for holding out a test set."),
    ("Regularization", "Adding a penalty for model complexity so the model does not overfit. Examples: the L1 / L2 "
                       "penalties in regression and the C setting in SVM; limiting tree depth has a similar effect."),
    ("Hyperparameter", "A setting you choose BEFORE training that controls how the model learns: max_depth, "
                       "n_estimators, learning_rate, C, kernel, K in KNN. Different from the parameters (coefficients, "
                       "weights) that the model learns from the data."),
    ("Hyperparameter tuning", "Trying different hyperparameter values and keeping the combination that performs best "
                              "on data held out from training, often using cross-validation."),
    # Classification metrics
    ("Confusion matrix", "A table of actual vs predicted classes that counts true negatives, false positives, false "
                         "negatives and true positives. In scikit-learn the rows are the actual classes and the "
                         "columns are the predicted classes."),
    ("False positive vs false negative", "False positive: predicted positive but actually negative (a false alarm). "
                                         "False negative: predicted negative but actually positive (a miss). Which "
                                         "one costs more depends on the business."),
    ("Accuracy", "Correct predictions divided by all predictions: (TP + TN) / total. Misleading for unbalanced data: "
                 "if 90% of transactions are legit, always predicting 'legit' scores 90% and catches no fraud."),
    ("Precision", "Of everything the model PREDICTED positive, the share that really is positive: TP / (TP + FP). "
                  "Matters when false alarms are costly."),
    ("Recall (sensitivity)", "Of everything that really IS positive, the share the model found: TP / (TP + FN). "
                             "Matters when missing a positive (fraud, a canceling customer) is costly."),
    ("F1 score", "The harmonic mean of precision and recall: 2 x P x R / (P + R). One number that is high only when "
                 "both are high; useful for unbalanced classes."),
    ("ROC curve / AUC", "The ROC curve plots the true positive rate against the false positive rate at every "
                        "classification threshold. AUC is the area under it: 0.5 = random guessing, 1.0 = perfect "
                        "separation of the classes."),
    # Trees and ensembles
    ("Decision tree", "A model that predicts by asking a series of if/then questions, splitting the data into branches "
                      "using rules that reduce impurity. Easy to explain; a deep tree can overfit."),
    ("Entropy", "A measure of impurity: how mixed the classes are in a node. 0 = pure (all one class); highest when "
                "the classes are evenly mixed."),
    ("Information gain", "The drop in entropy produced by a split. At each step the tree chooses the feature and split "
                         "with the highest information gain."),
    ("Max depth", "A tree hyperparameter that limits the number of levels of splits. Shallower = simpler and less "
                  "likely to overfit; too shallow can underfit."),
    ("Feature importance", "A score for how much each feature contributed to the splits of a tree or forest. It shows "
                           "what drives the predictions."),
    ("Ensemble model", "A model that combines the predictions of many models (usually trees) to get better, more "
                       "stable results than any single one. Bagging and boosting are the two main kinds."),
    ("Bagging", "Bootstrap aggregating: train many models on different random samples of the training data (drawn "
                "with replacement) and average or vote their predictions. Reduces variance (overfitting)."),
    ("Random forest", "A bagging ensemble of many decision trees, each built on a random sample of rows and a random "
                      "subset of features; the trees vote. Usually more accurate and less overfit than one tree, but "
                      "harder to explain."),
    ("Boosting (gradient boosting)", "An ensemble that builds trees one at a time; each new tree focuses on the errors "
                                     "made by the earlier trees. Powerful, but needs careful tuning (learning rate, "
                                     "number of trees) to avoid overfitting."),
    # Regression, logistic regression, KNN
    ("Linear regression", "Predicts a continuous number as a straight-line combination of the features. It estimates "
                          "an intercept and a coefficient (beta) for each feature by minimizing the squared errors."),
    ("Coefficient (beta)", "The number a linear model estimates for each feature: the expected change in the "
                           "prediction when that feature rises by one unit and the others stay the same. In logistic "
                           "regression a positive coefficient raises the likelihood of the positive class."),
    ("Logistic regression", "A CLASSIFICATION model despite its name: a linear function of the features is passed "
                            "through a sigmoid curve to give a probability between 0 and 1, which becomes a class "
                            "with a cutoff such as 0.5."),
    ("Sigmoid (S-curve)", "The S-shaped function that squeezes any number into the range 0 to 1. It is why the output "
                          "of logistic regression can be read as a probability."),
    ("R-squared", "The share of the variation in the target that the regression model explains. 1 = perfect fit; "
                  "0 = no better than always predicting the mean. Higher is better."),
    ("MSE / RMSE / MAE", "Regression error metrics (lower = better). MSE: the average squared error. RMSE: the square "
                         "root of MSE, in the target's own units; punishes large errors. MAE: the average absolute "
                         "error."),
    ("KNN (k-nearest neighbors)", "Predicts a new point from the K most similar (closest) training points: majority "
                                  "vote for classification, average for regression. Needs scaled features because it "
                                  "is based on distance."),
    ("High K vs low K", "In KNN a low K follows individual neighbors closely (flexible, noisy, can overfit). A high K "
                        "averages over many neighbors (smoother, can underfit)."),
    ("Similarity (distance) measures", "How KNN and clustering decide which points are close, most often Euclidean "
                                       "(straight-line) distance. Features are scaled first so that no single "
                                       "variable dominates."),
    ("L1 (Lasso) regularization", "Adds a penalty on the absolute size of the coefficients. It can shrink some "
                                  "coefficients to exactly 0, which works as automatic feature selection."),
    ("L2 (Ridge) regularization", "Adds a penalty on the squared size of the coefficients. It shrinks them toward 0 "
                                  "but does not set them exactly to 0."),
    # Naive Bayes, SVM, neural networks, deep learning
    ("Naive Bayes", "A simple, fast probabilistic classifier based on Bayes' Theorem. Especially effective for text "
                    "classification such as spam filtering; often used as a quick baseline model."),
    ("Naive assumption", "Naive Bayes assumes the features are independent of each other (given the class). That is "
                         "rarely true, but the model still works surprisingly well."),
    ("SVM (support vector machine)", "A model that finds the boundary (hyperplane) separating the classes with the "
                                     "widest possible margin. SVC is the classification version; SVR is the "
                                     "regression version."),
    ("Support vector", "The training points closest to the decision boundary. They alone determine where the boundary "
                       "and its margin are."),
    ("Margin", "The gap between the SVM decision boundary and the closest points of each class. SVM looks for the "
               "boundary that maximizes it."),
    ("Kernel trick", "Lets an SVM draw a NON-LINEAR boundary by treating the data as if it were mapped into a "
                     "higher-dimensional space (for example kernel='rbf' or 'poly') where a straight boundary works."),
    ("C (SVM)", "The SVM regularization hyperparameter. Large C: tries to classify every training point correctly "
                "(narrow margin, risk of overfitting). Small C: allows some misclassifications for a wider margin and "
                "better generalization."),
    ("Neural network", "Layers of interconnected nodes (neurons) that transform inputs through weighted connections. "
                       "Especially useful when the relationship between the inputs and the outcome is non-linear or "
                       "complex."),
    ("Neuron", "One node of a neural network: it takes a weighted sum of its inputs and passes it through an "
               "activation function to produce its output."),
    ("Layers (input, hidden, output)", "A neural network has an input layer (the features), one or more hidden layers "
                                       "(where patterns are learned) and an output layer (the prediction)."),
    ("Forward pass", "Data flows through the network from the input layer to the output layer to produce a "
                     "prediction."),
    ("Backpropagation (backward pass)", "The prediction error is sent backward through the network and the weights "
                                        "are adjusted to reduce it. Repeated over many passes, this is how the "
                                        "network learns."),
    ("Deep learning", "Neural networks with many hidden layers. They generate their own features from raw data "
                      "(images, text, sound) instead of relying on hand-built features, but need lots of data and "
                      "computing power."),
    ("FNN (feedforward neural network)", "The basic network: information moves one way, from input to output. Used "
                                         "for ordinary tabular (structured) data."),
    ("CNN (convolutional neural network)", "A deep network designed for images: it scans for local patterns such as "
                                           "edges and shapes. Used for image recognition."),
    ("RNN (recurrent neural network)", "A deep network designed for sequences: it keeps a memory of earlier items. "
                                       "Used for text, speech and time series."),
    ("Black box", "A model whose internal reasoning is hard to explain, such as a deep neural network: it generates "
                  "its own features across many layers, so you cannot easily say why it made a prediction."),
    # Text analytics, LLMs, APIs
    ("Text preprocessing", "Cleaning raw text before analysis: lowercase it, remove punctuation, tokenize, remove "
                           "stopwords and lemmatize. The first step of text analytics."),
    ("Tokenization", "Breaking text into smaller pieces (tokens), usually words or sentences."),
    ("Stopwords", "Very common words such as 'the', 'and' and 'to' that carry little analytical value and are usually "
                  "removed."),
    ("Lemmatization", "Reducing each word to its base or dictionary form: 'running' becomes 'run', 'better' becomes "
                      "'good'."),
    ("Bag of words (feature extraction)", "Turning text into numbers by counting how often each word appears in each "
                                          "document, ignoring word order (CountVectorizer). Feature extraction is "
                                          "the step that makes text usable by a model."),
    ("Sentiment analysis", "Scoring text as positive, negative or neutral. Lexicon (rule-based) tools such as VADER "
                           "and TextBlob use a built-in dictionary and need no training (unsupervised); a supervised "
                           "approach trains a classifier on labeled reviews."),
    ("VADER", "A rule-based (lexicon) sentiment analyzer that is especially good for short, informal text like "
              "reviews or tweets. Its compound score runs from -1 (most negative) to +1 (most positive)."),
    ("Topic modeling (LDA)", "An unsupervised technique that discovers topics in a set of documents. Each topic is a "
                             "group of words that tend to appear together, and each document can be a mix of several "
                             "topics."),
    ("Topic modeling vs clustering documents", "Clustering puts each document into exactly ONE group. Topic modeling "
                                               "lets a document belong to SEVERAL topics in different proportions."),
    ("Transformer", "A deep learning architecture that uses attention to look at all the words in a passage at once, "
                    "so each word is understood in its context. The basis of BERT and LLMs, and more powerful than "
                    "word-count techniques that ignore order and meaning."),
    ("BERT", "A transformer model pre-trained on huge amounts of text that reads context in both directions (to the "
             "left and right of each word). It can then be fine-tuned for tasks such as sentiment classification."),
    ("Self-supervised learning", "The model creates its own labels from unlabeled data, for example by hiding a word "
                                 "and learning to predict it. This is how BERT and LLMs are pre-trained without "
                                 "human labeling."),
    ("LLM (large language model)", "A very large transformer trained on massive amounts of text to predict the next "
                                   "word. It can understand tone, context and sarcasm more like a human, and is used "
                                   "through prompts (ChatGPT, Gemini)."),
    ("API", "Application Programming Interface: a way for your code to send a request (such as a prompt) to a hosted "
            "service or model and get a response back, without running the model yourself. Often has rate limits and "
            "costs."),
    ("Prompt", "The instructions you send to an LLM. A good prompt sets the context, specifies the output and "
               "explains the objective."),
    # First-half recap
    ("CRISP-DM", "The six-phase analytics process: Business Understanding, Data Understanding, Data Preparation, "
                 "Modeling, Evaluation, Deployment."),
    ("Supervised vs unsupervised learning", "Supervised learning predicts a known target variable from labeled "
                                            "examples (classification, regression). Unsupervised learning has no "
                                            "target variable and looks for patterns or groups, such as clusters."),
    ("Classification vs regression", "Both are supervised. Classification predicts a category (churn yes/no, fraud or "
                                     "legit). Regression predicts a continuous number (price, years at the company)."),
    ("Python data types", "int (whole number), float (decimal), str (text in quotes), bool (True / False), list "
                          "([1, 2, 3]), dict ({'key': value}). pandas columns also have types such as object "
                          "(text), category and datetime."),
    ("Univariate vs multivariate analysis", "Univariate EDA looks at one variable at a time (histogram, counts, "
                                            "mean). Multivariate EDA looks at relationships between two or more "
                                            "variables (scatter plot, grouped box plot, correlation)."),
    ("Missing and duplicate data", "Missing values are found with isnull().sum() and handled by dropping rows "
                                   "(dropna) or filling them (fillna with the median or mode). Exact duplicate rows "
                                   "are removed with drop_duplicates()."),
    ("Outlier", "A value far from the rest of the data. It may be an error or a real but rare case, and it can "
                "distort averages, scaling and models, so it is checked before modeling."),
    ("Train/test split", "Holding out part of the data (often 20-30%) that the model never sees during training, so "
                         "it can be evaluated on unseen data. stratify=y keeps the same class balance in both parts."),
    ("Standardization (z-score)", "Rescaling a numeric feature to mean 0 and standard deviation 1 so that "
                                  "larger-scale variables do not get more influence. Needed for distance-based "
                                  "models such as K-Means, KNN and SVM."),
    ("Merging (joining tables)", "Combining two tables by matching rows on a shared key column, for example "
                                 "pd.merge(customers, plans, on='plan_id')."),
    ("Binning", "Turning a numeric variable into ranges, such as Low / Mid / High price segments with pd.cut(). "
                "Simple segmentation that is useful when business rules already exist."),
    ("One-hot encoding", "Turning a categorical column into one 0/1 column per category so that a model can use it. "
                         "In pandas: pd.get_dummies()."),
]

FFLASH_EXTRA.update({
    "K-Means": ["kmeans"],
    "WCSS (inertia)": ["wcss", "inertia", "within-cluster"],
    "Elbow method": ["elbow"],
    "Silhouette score": ["silhouette"],
    "Davies-Bouldin index": ["davies-bouldin", "davies_bouldin"],
    "Gaussian Mixture Model (GMM)": ["gmm", "gaussian mixture", "gaussianmixture", "soft clustering"],
    "Steps in supervised learning": ["fit(x_train"],
    "Data leakage": ["leakage", "leak"],
    "Cross-validation (k-fold)": ["cross-validation", "cross validation", "k-fold", "cross_val_score", "cv=5"],
    "Baseline (base rate)": ["baseline", "base rate", "base probability", "majority class"],
    "Bias (in a model)": ["high bias", "low bias", "bias decreases", "bias-variance", "bias and variance"],
    "Variance (in a model)": ["high variance", "low variance", "variance increases", "bias-variance",
                              "bias and variance"],
    "Bias-variance tradeoff": ["bias-variance", "bias and variance", "complexity increases"],
    "Overfitting": ["overfit"],
    "Underfitting": ["underfit"],
    "Generalization": ["generaliz", "unseen data"],
    "Regularization": ["regulariz", "penalty"],
    "Hyperparameter tuning": ["tuning", "gridsearch", "grid search"],
    "Confusion matrix": ["confusion_matrix"],
    "False positive vs false negative": ["false positive", "false negative", "true positive", "true negative"],
    "Accuracy": ["accuracy_score"],
    "Recall (sensitivity)": ["recall"],
    "F1 score": ["f1-score", "f1_score", "f-1", " f1"],
    "ROC curve / AUC": ["roc curve", " auc", "auc "],
    "Decision tree": ["decisiontree", "classification tree"],
    "Max depth": ["max_depth", "tree depth"],
    "Feature importance": ["feature_importances_"],
    "Ensemble model": ["ensemble"],
    "Random forest": ["randomforest"],
    "Boosting (gradient boosting)": ["boosting", "gradientboosting", "learning_rate", "learning rate"],
    "Linear regression": ["linearregression"],
    "Coefficient (beta)": ["coefficient", "coef_", "betas"],
    "Logistic regression": ["logisticregression"],
    "Sigmoid (S-curve)": ["sigmoid", "s-shaped", "s-curve"],
    "R-squared": ["r2", "r squared"],
    "MSE / RMSE / MAE": ["rmse", " mse", " mae", "mean squared error", "mean absolute error"],
    "KNN (k-nearest neighbors)": ["knn", "nearest neighbor", "kneighbors"],
    "High K vs low K": ["high k", "low k", "number of neighbors", "n_neighbors"],
    "Similarity (distance) measures": ["euclidean", "similarity"],
    "L1 (Lasso) regularization": ["lasso", " l1"],
    "L2 (Ridge) regularization": ["ridge", " l2"],
    "Naive Bayes": ["multinomialnb", "bernoullinb"],
    "Naive assumption": ["naive", "independence between features", "independent of each other"],
    "SVM (support vector machine)": ["svm", "svc"],
    "Kernel trick": ["kernel"],
    "C (SVM)": [", c=", "(c=", "large c", "small c", "high c", "low c", "c value", "c parameter",
                "c hyperparameter", "'c'"],
    "Neural network": ["neural net", "mlpclassifier", "dense("],
    "Layers (input, hidden, output)": ["hidden layer", "input layer", "output layer", "layers"],
    "Backpropagation (backward pass)": ["backprop", "backward pass"],
    "FNN (feedforward neural network)": ["fnn", "feedforward", "feed-forward"],
    "CNN (convolutional neural network)": ["cnn", "convolutional"],
    "RNN (recurrent neural network)": ["rnn", "recurrent"],
    "Black box": ["black-box", "harder to explain"],
    "Text preprocessing": ["preprocess", "pre-process"],
    "Tokenization": ["tokeniz", "token"],
    "Stopwords": ["stopword", "stop word"],
    "Lemmatization": ["lemmatiz"],
    "Bag of words (feature extraction)": ["bag of words", "bag-of-words", "countvectorizer", "feature extraction",
                                          "word counts"],
    "Sentiment analysis": ["sentiment", "textblob"],
    "Topic modeling (LDA)": ["topic model", "lda"],
    "Topic modeling vs clustering documents": ["clustering documents", "cluster documents"],
    "Self-supervised learning": ["self-supervised"],
    "LLM (large language model)": ["llm", "chatgpt", "gemini"],
    "API": [" api"],
    "CRISP-DM": ["crisp"],
    "Supervised vs unsupervised learning": ["unsupervised", "no target variable"],
    "Python data types": ["data type", "dtype", "astype"],
    "Univariate vs multivariate analysis": ["univariate", "multivariate", "bivariate"],
    "Missing and duplicate data": ["missing value", "isnull", "dropna", "fillna", "duplicate"],
    "Train/test split": ["train_test_split", "test_size", "test set", "training set", "training and testing"],
    "Standardization (z-score)": ["standardiz", "standardscaler", "z-score", "scaler", "scaling", "scaled"],
    "Merging (joining tables)": ["pd.merge", "merge(", "merging"],
    "Binning": ["pd.cut", "bins"],
    "One-hot encoding": ["one-hot", "one hot", "get_dummies"],
})

# ---------------------------------------------------------------------------
# FINAL content: final_cases_essays.py
# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# FINAL - CASE STUDIES (practice material, modeled on the practice final's Fraud Detection block:
# a short scenario, the code, the printed output, then 4 questions) and SHORT ANSWERS FE2-FE15.
# Every case is built on one of the course's own Week 9-14 cases. The data is a small synthetic
# stand-in generated inline (the Code Lab has no files or internet); every number shown under
# "--- OUTPUT ---" in FS1-FS5 was copied from a real run of the code through the Code Lab engine.
# FS6 has no code: its output is illustrative and says so.
# ---------------------------------------------------------------------------
FS = "Case Studies"

# ----- FS1: AdviseInvest (Week 10 assignment) ---------------------------------------------------
FS1_CONTEXT = """
ADVISEINVEST (Week 10 assignment). AdviseInvest is a venture-backed startup that sells investment advice.
Prospects schedule a free phone call with a sales rep, but about half never pick up. Target: Answered
(1 = the customer answered the scheduled call, 0 = did not). Product is the product the customer bought,
which is only filled in after a call has been answered.

A sale is worth $100 and a call costs $25 of agent time, so an answered call that was predicted
(true positive) is worth $75 and a call nobody answers (false positive) costs $25:
profit = TP*75 - FP*25.

The code builds a small synthetic stand-in for the file, fits two classification trees and prints the
results below. In the confusion matrix the rows are the ACTUAL class and the columns are the PREDICTED
class, both in the order 0 (not answered), 1 (answered). It is for the max_depth=4 tree on the test data.

--- OUTPUT ---
Share of calls answered (base rate): 0.528
max_depth=4   train accuracy 0.850   test accuracy 0.813
no max_depth  train accuracy 1.000   test accuracy 0.773
[[109  33]
 [ 23 135]]
Profit using the tree's call list: 9300
Profit calling everyone:           8300
""".strip()

FS1_CODE = """
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

# Synthetic stand-in for the AdviseInvest file: 1,000 scheduled sales calls
np.random.seed(42)
n = 1000
df = pd.DataFrame({'Income': np.random.normal(60, 20, n).round(1), 'Age': np.random.randint(21, 70, n),
                   'Num_accts': np.random.randint(1, 6, n), 'Mobile': np.random.randint(0, 2, n),
                   'Chk_acct': np.random.randint(0, 4, n)})
score = 0.06*(df['Income'] - 60) + 2.0*df['Mobile'] + 0.5*(df['Num_accts'] - 3) - 0.75
df['Answered'] = (score + np.random.normal(0, 1, n) > 0).astype(int)
df['Product'] = np.where(df['Answered'] == 1, np.random.randint(1, 3, n), 0)

X = df.drop(columns=['Answered', 'Product'])
y = df['Answered']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)
tree = DecisionTreeClassifier(criterion='entropy', max_depth=4, random_state=42).fit(X_train, y_train)
deep = DecisionTreeClassifier(criterion='entropy', random_state=42).fit(X_train, y_train)
y_pred = tree.predict(X_test)
print("Share of calls answered (base rate):", round(y.mean(), 3))
print(f"max_depth=4   train accuracy {accuracy_score(y_train, tree.predict(X_train)):.3f}   "
      f"test accuracy {accuracy_score(y_test, y_pred):.3f}")
print(f"no max_depth  train accuracy {accuracy_score(y_train, deep.predict(X_train)):.3f}   "
      f"test accuracy {accuracy_score(y_test, deep.predict(X_test)):.3f}")
cm = confusion_matrix(y_test, y_pred)
print(cm)
tn, fp, fn, tp = cm.ravel()
print("Profit using the tree's call list:", tp*75 - fp*25)
print("Profit calling everyone:          ", (tp + fn)*75 - (tn + fp)*25)
"""

FQ("FS1-1", FS, "W10",
   "In the confusion matrix, how many test customers did the tree put on the call list (predicted 1) who then "
   "did NOT answer? In other words, how many false positives are there?",
   ["109", "33", "23", "135"],
   "33",
   "Rows are the actual class and columns are the predicted class, in the order 0, 1. Top right is actual 0 "
   "(did not answer) but predicted 1 (will answer): 33 false positives. Each one is a wasted call that costs "
   "$25 in the profit formula.",
   context=FS1_CONTEXT, src=FS1_CODE, source="Week 10 assignment (AdviseInvest): confusion matrix",
   skills=("metrics",),
   traps={"109": "109 is the top-left cell: actual 0 and predicted 0. Those are true negatives, calls the tree "
                 "correctly said would not be answered.",
          "23": "23 is the bottom-left cell: actual 1 but predicted 0. Those are false negatives, customers who "
                "would have answered but were left off the list.",
          "135": "135 is the bottom-right cell: actual 1 and predicted 1. Those are true positives, the answered "
                 "calls the tree found."})

FQ("FS1-2", FS, "MB",
   "Look at the tree with no max_depth: training accuracy 1.000, test accuracy 0.773. What does that pattern show?",
   ["Underfitting: the tree is too simple to learn the pattern in the calls",
    "A balanced model: training and test accuracy are about the same",
    "Overfitting: the tree memorized the training calls and does worse on new ones",
    "Data leakage: the test calls must have been used to train the tree"],
   "Overfitting: the tree memorized the training calls and does worse on new ones",
   "The assignment's rule: 'Overfit: training accuracy is much higher than test accuracy.' With no depth limit "
   "the tree keeps splitting until it gets every training call right (1.000), noise included, and that does not "
   "carry over to unseen calls. The max_depth=4 tree is the balanced one: 0.850 vs 0.813, and well above the "
   "0.528 base rate.",
   context=FS1_CONTEXT, src=FS1_CODE, source="Week 10 assignment (AdviseInvest): overfit / underfit check",
   skills=("build", "trees"),
   traps={"Underfitting: the tree is too simple to learn the pattern in the calls":
              "Underfitting means BOTH training and test accuracy are low. Here training accuracy is perfect, "
              "which is the opposite problem.",
          "A balanced model: training and test accuracy are about the same":
              "1.000 vs 0.773 is a gap of almost 23 points. Balanced describes the max_depth=4 tree (0.850 vs 0.813).",
          "Data leakage: the test calls must have been used to train the tree":
              "Leakage would make the TEST score look too good. Here the test score is the one that dropped."})

FQ("FS1-3", FS, "MB",
   "Why does the code drop the Product column before training the tree?",
   ["Product is only known after a customer answers the call, so it would leak the outcome into the model",
    "Product is the target variable that the tree is trying to predict",
    "A tree with max_depth=4 can use at most four features, so one had to go",
    "Removing a column is the step that stratifies the train / test split"],
   "Product is only known after a customer answers the call, so it would leak the outcome into the model",
   "This is data leakage. A product can only be recorded once the call has been answered, so Product "
   "practically IS the answer. The model would look nearly perfect in testing and be useless in real life, "
   "where Product is still unknown at the moment you decide whom to call.",
   context=FS1_CONTEXT, src=FS1_CODE, source="Week 10 assignment (AdviseInvest): remove Product (leakage)",
   skills=("build",),
   traps={"Product is the target variable that the tree is trying to predict":
              "The target is Answered (y = df['Answered']). Product is dropped from X for a different reason: it "
              "is only known after the outcome.",
          "A tree with max_depth=4 can use at most four features, so one had to go":
              "max_depth limits how many levels of splits the tree has, not how many columns you may give it.",
          "Removing a column is the step that stratifies the train / test split":
              "Stratifying is done by stratify=y inside train_test_split. It keeps the same share of answered "
              "calls in both sets and has nothing to do with dropping columns."})

FQ("FS1-4", FS, "W10",
   "The tree is only about 81% accurate on the test customers. Based on the two profit lines at the end of "
   "the output, what should AdviseInvest do?",
   ["Call everyone, because calling everyone produces no false negatives",
    "Switch to the tree with no max_depth, because its training accuracy is 1.000",
    "Stop using a model, because anything under 100% accuracy loses money",
    "Use the tree's call list: it earns more (9300 vs 8300) because it skips most calls that would go unanswered"],
   "Use the tree's call list: it earns more (9300 vs 8300) because it skips most calls that would go unanswered",
   "Accuracy treats every mistake the same, but the business does not: an unanswered call costs $25 and an "
   "answered one earns $75. Calling everyone pays for all 142 unanswered calls. The tree's list avoids 109 of "
   "them and gives up only 23 answered calls, so profit rises from 8300 to 9300. As the assignment says, "
   "AdviseInvest 'ultimately cares about staffing and profit.'",
   context=FS1_CONTEXT, src=FS1_CODE, source="Week 10 assignment (AdviseInvest): profit vs the call-everyone baseline",
   skills=("metrics",),
   traps={"Call everyone, because calling everyone produces no false negatives":
              "True, calling everyone misses nobody, but it also pays $25 for every one of the 142 unanswered "
              "calls. The output shows that total is lower: 8300 vs 9300.",
          "Switch to the tree with no max_depth, because its training accuracy is 1.000":
              "Training accuracy is not the test. That tree is overfit: on new customers it scores 0.773, worse "
              "than the max_depth=4 tree's 0.813.",
          "Stop using a model, because anything under 100% accuracy loses money":
              "No real model is 100% accurate. The question is whether it beats the baseline, and here it does."})


# ----- FS2: SF rentals clustering (Week 9 lab) --------------------------------------------------
FS2_CONTEXT = """
SF RENTALS - SEGMENTING LISTINGS (Week 9 lab). A property manager wants to group rental listings into
market segments. There is no target variable. The code builds a small synthetic stand-in for the cleaned
rent.csv listings (price, beds, baths, sqft), standardizes the four features, and runs K-Means for
k = 2 to 6, printing three measures of fit for each k. It then keeps k = 3 and prints the average listing
in each cluster and how many listings each cluster holds.

- WCSS = within-cluster sum of squares (K-Means calls it inertia_)

--- OUTPUT ---
 k     WCSS  silhouette  Davies-Bouldin
 2    390.3       0.565           0.584
 3    156.4       0.627           0.517
 4    133.4       0.586           0.644
 5    116.4       0.533           0.721
 6    102.5       0.546           0.793
          price  beds  baths    sqft
cluster
0        3763.0   2.0    2.0  1200.0
1        1806.0   1.0    1.0   602.0
2        5890.0   3.0    3.0  1829.0
Listings per cluster: {0: 100, 1: 110, 2: 70}
""".strip()

FS2_CODE = """
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, davies_bouldin_score

# Synthetic stand-in for the cleaned SF rent listings (rent.csv)
np.random.seed(42)
small = np.random.normal(loc=[1800, 1, 1, 600], scale=[300, 0.5, 0.3, 120], size=(110, 4))
mid = np.random.normal(loc=[3800, 2, 2, 1200], scale=[300, 0.5, 0.3, 120], size=(100, 4))
large = np.random.normal(loc=[5800, 3, 3, 1800], scale=[300, 0.5, 0.3, 120], size=(70, 4))
features = ['price', 'beds', 'baths', 'sqft']
df = pd.DataFrame(np.vstack((small, mid, large)), columns=features)
df[['beds', 'baths']] = df[['beds', 'baths']].round().clip(0, 6)
df[['price', 'sqft']] = df[['price', 'sqft']].round()

X_scaled = StandardScaler().fit_transform(df[features])

print(" k     WCSS  silhouette  Davies-Bouldin")
for k in range(2, 7):
    kmeans = KMeans(n_clusters=k, random_state=1)
    labels = kmeans.fit_predict(X_scaled)
    print(f"{k:2d} {kmeans.inertia_:8.1f} {silhouette_score(X_scaled, labels):11.3f} "
          f"{davies_bouldin_score(X_scaled, labels):15.3f}")

kmeans = KMeans(n_clusters=3, random_state=1)
df['cluster'] = kmeans.fit_predict(X_scaled)
print(df.groupby('cluster')[features].mean().round(0))
print("Listings per cluster:", df['cluster'].value_counts().sort_index().to_dict())
"""

FQ("FS2-1", FS, "W9",
   "Based on the table of k values, which number of clusters is the best choice for these listings?",
   ["k = 2", "k = 3", "k = 5", "k = 6"],
   "k = 3",
   "All three measures point to 3. The silhouette score is highest at k = 3 (higher is better), the "
   "Davies-Bouldin index is lowest at k = 3 (lower is better), and WCSS has its elbow there: a big drop from "
   "k = 2 to k = 3, then only small improvements.",
   context=FS2_CONTEXT, src=FS2_CODE, source="Week 9 lab: WCSS, silhouette, Davies-Bouldin",
   skills=("cluster",),
   traps={"k = 6": "k = 6 has the lowest WCSS, but WCSS ALWAYS falls as k grows, so the lowest WCSS just means "
                   "the most clusters. Its silhouette is lower and its Davies-Bouldin is higher than at k = 3.",
          "k = 2": "Going from 2 to 3 clusters cuts WCSS by more than half, raises the silhouette and lowers "
                   "Davies-Bouldin. Two clusters lump different kinds of listings together.",
          "k = 5": "After k = 3 the WCSS only creeps down while the silhouette gets worse. The extra clusters "
                   "are splitting groups that already fit well."})

FQ("FS2-2", FS, "W9",
   "WCSS falls every single time k goes up. Why is the k with the lowest WCSS NOT automatically the best one?",
   ["Because WCSS measures the distance between cluster centers, which should be as large as possible",
    "Because a lower WCSS means the clusters are looser and more spread out",
    "Because adding clusters always puts points closer to a centroid, so WCSS keeps falling; you look for "
    "the elbow where the drop slows down",
    "Because WCSS can only be compared after the features are converted back to their original units"],
   "Because adding clusters always puts points closer to a centroid, so WCSS keeps falling; you look for "
   "the elbow where the drop slows down",
   "WCSS adds up the squared distances from each point to its own cluster's center. More centers means "
   "shorter distances, all the way down to WCSS = 0 when every listing is its own cluster, which is useless. "
   "That is the lab's reflection question about doubling the clusters, and it is why the elbow method looks "
   "for the point of diminishing returns instead of the minimum.",
   context=FS2_CONTEXT, src=FS2_CODE, source="Week 9 lab: WCSS and the elbow method",
   skills=("cluster",),
   traps={"Because WCSS measures the distance between cluster centers, which should be as large as possible":
              "WCSS is WITHIN-cluster: point to its own centroid. Separation between clusters is what the "
              "silhouette and Davies-Bouldin scores bring in.",
          "Because a lower WCSS means the clusters are looser and more spread out":
              "It is the reverse. The lab: 'Lower WCSS = tighter, better-defined clusters.' The catch is only "
              "that more clusters always lowers it."})

FQ("FS2-3", FS, "W9",
   "Why does the code run StandardScaler on the four features before K-Means?",
   ["K-Means needs a target variable, and scaling creates one from the features",
    "K-Means is based on distance, so without scaling the big-number columns (price, sqft) would drown out "
    "beds and baths",
    "Scaling removes the outliers and fills in the missing values",
    "Scaling sorts the listings so that similar ones end up next to each other"],
   "K-Means is based on distance, so without scaling the big-number columns (price, sqft) would drown out "
   "beds and baths",
   "K-Means assigns each listing to the nearest centroid. A $1,000 difference in price is a huge distance "
   "next to a 1-bedroom difference, so unscaled clusters would really be price clusters. The lab: "
   "'Standardization avoids giving larger-scale variables (like price) more influence.'",
   context=FS2_CONTEXT, src=FS2_CODE, source="Week 9 lab: standardize before clustering",
   skills=("cluster", "prep"),
   traps={"K-Means needs a target variable, and scaling creates one from the features":
              "K-Means is unsupervised: 'There is no target variable!' Scaling only puts the features on the "
              "same scale.",
          "Scaling removes the outliers and fills in the missing values":
              "StandardScaler only subtracts the mean and divides by the standard deviation. Outliers and "
              "missing values have to be handled in cleaning, before this step."})

FQ("FS2-4", FS, "W9",
   "Look at the cluster averages for k = 3. How should the analyst describe the cluster with the highest "
   "average price to the property manager?",
   ["The listings the model predicts will be rented first",
    "The listings whose correct class label in the data was 'luxury'",
    "The listings that the model got wrong",
    "A segment of large, high-priced listings; the analyst names it after reading the cluster's averages"],
   "A segment of large, high-priced listings; the analyst names it after reading the cluster's averages",
   "Clustering finds groups of similar listings, but it does not name them and it predicts nothing. The "
   "analyst reads the averages (about 3 beds, 3 baths, the largest sqft and the highest price) and gives the "
   "segment a business label, exactly like naming hotel-guest clusters 'families' or 'bargain shoppers' in "
   "the Week 9 assignment.",
   context=FS2_CONTEXT, src=FS2_CODE, source="Week 9 lab and assignment: interpreting clusters",
   skills=("cluster",),
   traps={"The listings the model predicts will be rented first":
              "Nothing is being predicted. There is no target variable in clustering, only groups of similar rows.",
          "The listings whose correct class label in the data was 'luxury'":
              "The data has no labels at all. That is what makes this unsupervised; the segment name comes from "
              "the analyst afterward.",
          "The listings that the model got wrong":
              "With no target there is no right or wrong prediction. Fit is judged with WCSS, silhouette and "
              "Davies-Bouldin instead."})


# ----- FS3: Hotel cancellations (Week 12 assignment) --------------------------------------------
FS3_CONTEXT = """
HOTEL CANCELLATIONS (Week 12 assignment). A hotel wants to predict which bookings will be canceled
(is_canceled: 1 = canceled, 0 = the guest showed up). The code builds a small synthetic stand-in for
hotels.csv in which cancellations are rare, splits it 70 / 30, standardizes the features, and compares
three models on the test bookings: Naive Bayes, a Support Vector Machine with a linear kernel, and a
small neural network with two hidden layers. Precision and recall are for class 1 (canceled).

--- OUTPUT ---
Share of bookings canceled: 0.081
Naive Bayes   accuracy 0.909   precision 0.460   recall 0.622
SVM (linear)  accuracy 0.940   precision 0.857   recall 0.324
Neural net    accuracy 0.940   precision 0.667   recall 0.541
""".strip()

FS3_CODE = """
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.naive_bayes import GaussianNB
from sklearn.svm import SVC
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score

# Synthetic stand-in for hotels.csv: 1,500 bookings, cancellations are rare
np.random.seed(42)
n = 1500
df = pd.DataFrame({'lead_time': np.random.exponential(60, n).round(),
                   'adr': np.random.normal(100, 30, n).round(2),
                   'total_of_special_requests': np.random.poisson(0.6, n),
                   'previous_cancellations': np.random.binomial(1, 0.08, n)})
risk = (0.012*df['lead_time'] - 0.8*df['total_of_special_requests'] + 2.0*df['previous_cancellations']
        + np.random.normal(0, 1, n))
df['is_canceled'] = (risk > 2.6).astype(int)
X = df.drop(columns='is_canceled')
y = df['is_canceled']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)
models = {'Naive Bayes': GaussianNB(), 'SVM (linear)': SVC(kernel='linear', C=1.0),
          'Neural net': MLPClassifier(hidden_layer_sizes=(16, 8), max_iter=500, random_state=42)}
print("Share of bookings canceled:", round(y.mean(), 3))
for name, model in models.items():
    y_pred = model.fit(X_train_s, y_train).predict(X_test_s)
    print(f"{name:13s} accuracy {accuracy_score(y_test, y_pred):.3f}   "
          f"precision {precision_score(y_test, y_pred):.3f}   recall {recall_score(y_test, y_pred):.3f}")
"""

FQ("FS3-1", FS, "W12",
   "Only about 8% of the bookings are canceled. Why is accuracy alone a misleading way to compare these models?",
   ["A model that predicts 'not canceled' for every booking would already be about 92% accurate while "
    "catching zero cancellations",
    "Accuracy cannot be calculated when the target has only two classes",
    "Accuracy only counts the canceled bookings, so it ignores the guests who showed up",
    "Accuracy is always lower than recall when the classes are unbalanced"],
   "A model that predicts 'not canceled' for every booking would already be about 92% accurate while "
   "catching zero cancellations",
   "This is accuracy's limitation on unbalanced data (it is on the final review page). With 8% cancellations, "
   "'nobody cancels' is right 92% of the time and is worthless to the hotel. That is why the output also "
   "shows precision and recall for the canceled class: the models look alike on accuracy and very different "
   "on recall.",
   context=FS3_CONTEXT, src=FS3_CODE, source="Final review page: accuracy and its limitation for unbalanced data",
   skills=("metrics",),
   traps={"Accuracy only counts the canceled bookings, so it ignores the guests who showed up":
              "Accuracy counts ALL correct predictions over ALL bookings. That is the problem: the big 'showed "
              "up' class dominates it. The metric that looks only at actual cancellations is recall.",
          "Accuracy is always lower than recall when the classes are unbalanced":
              "There is no such rule. In this very output accuracy (above 0.90) is far HIGHER than every "
              "model's recall."})

FQ("FS3-2", FS, "MB",
   "The scaler is fit on X_train only (fit_transform) and then just applied to X_test (transform). Why?",
   ["Because the test set must stay in its original units for accuracy to be calculated",
    "Because fitting the scaler on the test set would change the y_test labels",
    "So that nothing about the test bookings (their mean and spread) leaks into training; the test set stays "
    "truly unseen",
    "Because a scaler that has been fit twice makes the SVM train more slowly"],
   "So that nothing about the test bookings (their mean and spread) leaks into training; the test set stays "
   "truly unseen",
   "fit learns the mean and standard deviation. If it learned them from all the data, information about the "
   "test bookings would sneak into the training step: a quiet form of data leakage. The Week 12 lab: 'The "
   "features are scaled using a StandardScaler, which is fit only on the training data.' The assignment also "
   "says to split BEFORE any preprocessing.",
   context=FS3_CONTEXT, src=FS3_CODE, source="Week 12 lab and assignment: scaler fit on the training data only",
   skills=("build",),
   traps={"Because the test set must stay in its original units for accuracy to be calculated":
              "The test set IS scaled (X_test_s = scaler.transform(X_test)), and it has to be, with the same "
              "mean and standard deviation the model was trained on.",
          "Because fitting the scaler on the test set would change the y_test labels":
              "A scaler never touches y. The issue is the features: test-set statistics would leak into training."})

FQ("FS3-3", FS, "W12",
   "Naive Bayes is called 'naive' because of what it assumes about lead_time, adr, "
   "total_of_special_requests and previous_cancellations. What is that assumption?",
   ["That the classes are perfectly balanced, half canceled and half not",
    "That each feature has a straight-line relationship with the target",
    "That only the single most important feature matters and the rest can be ignored",
    "That, within each class, the features are independent of one another"],
   "That, within each class, the features are independent of one another",
   "Naive Bayes multiplies the probability of each feature given the class as if the features had nothing to "
   "do with each other. The Week 12 lab: 'It assumes independence between features, which isn't always true - "
   "but it works surprisingly well.' Here, for example, guests who book far ahead may also make more special "
   "requests, yet the model ignores that link.",
   context=FS3_CONTEXT, src=FS3_CODE, source="Week 12 lab: the naive (independence) assumption",
   skills=("nbsvmnn",),
   traps={"That the classes are perfectly balanced, half canceled and half not":
              "Naive Bayes uses the real class shares (the prior probabilities), about 8% and 92% here. It does "
              "not assume balance.",
          "That each feature has a straight-line relationship with the target":
              "That describes linear models. Naive Bayes is a probabilistic model built on Bayes' Theorem.",
          "That only the single most important feature matters and the rest can be ignored":
              "It uses every feature. The naive part is treating them as unrelated to each other."})

FQ("FS3-4", FS, "W12",
   "The revenue manager says: 'A cancellation we did not see coming leaves an empty room, so I want the "
   "model that catches the most cancellations, and I have to be able to explain it to my team.' Which model "
   "does the output support?",
   ["The SVM: it has the highest precision, so it catches the most cancellations",
    "Naive Bayes: it has the highest recall, and it is a simple model that is easy to explain",
    "The neural net: it ties for the highest accuracy and is the easiest one to explain",
    "Any of them: all three are above 90% accurate, so they perform the same"],
   "Naive Bayes: it has the highest recall, and it is a simple model that is easy to explain",
   "'Catches the most cancellations' is recall: of the bookings that really canceled, what share did the model "
   "flag? Naive Bayes is clearly highest on recall even though its accuracy is the lowest. It is also the "
   "'quick, baseline model' that is easy to describe, while the assignment calls neural networks 'flexible "
   "and powerful, though they are harder to explain.' The best model depends on the business goal, not on "
   "accuracy alone.",
   context=FS3_CONTEXT, src=FS3_CODE, source="Week 12 assignment: recommend a model to management",
   skills=("metrics", "nbsvmnn"),
   traps={"The SVM: it has the highest precision, so it catches the most cancellations":
              "High precision means that when the SVM does flag a booking it is usually right. But its recall "
              "is the lowest of the three: it misses most of the bookings that really cancel.",
          "The neural net: it ties for the highest accuracy and is the easiest one to explain":
              "A neural network is the 'black box' of the three, the hardest to explain. And the manager asked "
              "for the most cancellations caught (recall), not the best accuracy.",
          "Any of them: all three are above 90% accurate, so they perform the same":
              "Accuracy hides the difference because 92% of bookings are not canceled. Their recall values "
              "are far apart."})


# ----- FS4: HR regression (Week 11 lab) ---------------------------------------------------------
FS4_CONTEXT = """
HR - HOW LONG DO EMPLOYEES STAY? (Week 11 lab). HR wants to predict YearsAtCompany, a number, from
employee attributes. The code builds a small synthetic stand-in for merged_hr_data.csv (200 employees,
seven features), splits it 80 / 20, standardizes the features, and fits two models: plain
LinearRegression and LassoCV (linear regression with an L1 penalty whose strength is chosen by 5-fold
cross-validation). It prints R2 for the training and test sets, the test RMSE and MAE (both in years), and
each model's coefficients on the standardized features.

--- OUTPUT ---
Linear train R2 0.756   test R2 0.712   test RMSE 2.44   test MAE 2.00
Lasso  train R2 0.745   test R2 0.734   test RMSE 2.35   test MAE 1.96
                       Linear  Lasso
TotalWorkingYears        2.94   2.73
YearsInCurrentRole       2.59   2.35
NumCompaniesWorked      -0.89  -0.65
MonthlyIncome           -0.20   0.00
DistanceFromHome         0.10   0.00
PercentSalaryHike        0.13   0.00
TrainingTimesLastYear   -0.15   0.00
""".strip()

FS4_CODE = """
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression, LassoCV
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error
# Synthetic stand-in for merged_hr_data.csv: 200 employees
np.random.seed(226)
n = 200
df = pd.DataFrame({'TotalWorkingYears': np.random.randint(1, 30, n),
                   'YearsInCurrentRole': np.random.randint(0, 10, n),
                   'NumCompaniesWorked': np.random.randint(0, 9, n),
                   'MonthlyIncome': np.random.normal(6500, 2000, n).round(),
                   'DistanceFromHome': np.random.randint(1, 30, n),
                   'PercentSalaryHike': np.random.randint(11, 25, n),
                   'TrainingTimesLastYear': np.random.randint(0, 6, n)})
df['YearsAtCompany'] = (0.35*df['TotalWorkingYears'] + 0.8*df['YearsInCurrentRole']
                        - 0.3*df['NumCompaniesWorked'] + np.random.normal(0, 2.5, n)).clip(0).round(1)
X, y = df.drop(columns='YearsAtCompany'), df['YearsAtCompany']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)
linear = LinearRegression().fit(X_train_s, y_train)
lasso = LassoCV(cv=5, random_state=42, max_iter=20000).fit(X_train_s, y_train)
for name, model in [('Linear', linear), ('Lasso', lasso)]:
    pred = model.predict(X_test_s)
    rmse = np.sqrt(mean_squared_error(y_test, pred))
    print(f"{name:6s} train R2 {model.score(X_train_s, y_train):.3f}   test R2 {r2_score(y_test, pred):.3f}",
          f"  test RMSE {rmse:.2f}   test MAE {mean_absolute_error(y_test, pred):.2f}")
# coefficients on the standardized features (the + 0 only tidies how a negative zero prints)
print(pd.DataFrame({'Linear': linear.coef_, 'Lasso': lasso.coef_}, index=X.columns).round(2) + 0)
"""

FQ("FS4-1", FS, "W11",
   "Look at the Lasso model's test R2 in the output. What does that number tell HR?",
   ["The share of employees whose YearsAtCompany was predicted exactly right",
    "How many years the predictions are off by, on average",
    "The share of the variation in YearsAtCompany that the model explains for employees it has not seen",
    "The correlation between each individual feature and YearsAtCompany"],
   "The share of the variation in YearsAtCompany that the model explains for employees it has not seen",
   "R-squared is the proportion of the variance in the target that the model explains: 0 means no better "
   "than always predicting the average, 1 means a perfect fit. Because this one is computed on the test set, "
   "it describes employees the model was not trained on, so it is the honest number to report.",
   context=FS4_CONTEXT, src=FS4_CODE, source="Week 11: evaluating the fit of a regression (R-squared)",
   skills=("regress",),
   traps={"The share of employees whose YearsAtCompany was predicted exactly right":
              "That would be accuracy, which is a classification metric. A regression model predicts a number "
              "and is almost never 'exactly right'; it is judged with R2 and error sizes.",
          "How many years the predictions are off by, on average":
              "That is what MAE (and roughly RMSE) measures, in years. R2 has no units; it is a share between "
              "0 and 1.",
          "The correlation between each individual feature and YearsAtCompany":
              "R2 is one number for the whole model. Feature-by-feature relationships are in the coefficients."})

FQ("FS4-2", FS, "W11",
   "The output reports a test RMSE for each model. What is the right way to read an RMSE here?",
   ["The typical size of a prediction error, in years (the units of YearsAtCompany); lower is better",
    "The percentage of test employees that the model predicted incorrectly",
    "How many times better the model is than always predicting the average",
    "The largest error the model made on any single employee"],
   "The typical size of a prediction error, in years (the units of YearsAtCompany); lower is better",
   "RMSE is the square root of the average squared error, so it comes back out in the target's own units: "
   "years at the company. It is a 'typical miss' that punishes big misses more than MAE does, which is why "
   "RMSE is always at least as large as MAE. Lower RMSE = predictions closer to the actual values.",
   context=FS4_CONTEXT, src=FS4_CODE, source="Week 11: RMSE / MSE / MAE",
   skills=("regress",),
   traps={"The percentage of test employees that the model predicted incorrectly":
              "RMSE is not a percentage and regression has no 'incorrect' count. It is an error size in years.",
          "How many times better the model is than always predicting the average":
              "Comparing against 'always predict the average' is the idea behind R2, not RMSE.",
          "The largest error the model made on any single employee":
              "RMSE averages over all the test employees (after squaring). Individual errors can be larger or "
              "smaller than it."})

FQ("FS4-3", FS, "W11",
   "In the coefficient table, the Lasso column shows 0.00 for MonthlyIncome, DistanceFromHome, "
   "PercentSalaryHike and TrainingTimesLastYear, while the Linear column does not. What happened?",
   ["Those four columns had missing values, so Lasso skipped them",
    "That is the L2 (ridge) penalty at work: ridge sets weak coefficients exactly to zero",
    "Those four are the most important features, so Lasso holds them constant",
    "The L1 penalty shrank those weak coefficients all the way to zero, dropping the features from the model"],
   "The L1 penalty shrank those weak coefficients all the way to zero, dropping the features from the model",
   "Lasso = L1 regularization: it adds a penalty for the size of the coefficients, and features that barely "
   "help get pushed to exactly 0. That makes Lasso a built-in feature selector, as in the Week 11 lab's "
   "LassoCV step. Plain linear regression has no penalty, so it keeps a small coefficient for every "
   "feature, noise included.",
   context=FS4_CONTEXT, src=FS4_CODE, source="Week 11 lab: LassoCV (L1 shrinks some coefficients to exactly 0)",
   skills=("regress", "build"),
   traps={"That is the L2 (ridge) penalty at work: ridge sets weak coefficients exactly to zero":
              "Lasso is L1, not L2. Ridge (L2) shrinks coefficients TOWARD zero but does not make them exactly "
              "zero, so it never removes a feature.",
          "Those four are the most important features, so Lasso holds them constant":
              "A coefficient of 0 means the feature has NO effect on the prediction. The important features are "
              "the ones with the largest coefficients.",
          "Those four columns had missing values, so Lasso skipped them":
              "The data has no missing values, and scikit-learn would raise an error on missing values rather "
              "than skip a column."})

FQ("FS4-4", FS, "MB",
   "Compare the two rows of R2 values: plain Linear vs Lasso, training vs test. What did the Lasso penalty do?",
   ["It overfit more, because a lower training R2 always means more overfitting",
    "It gave up a little fit on the training data and did better on the test data, which is what "
    "regularization is for",
    "It made the model worse everywhere, because its training R2 went down",
    "Nothing: the two models are the same because they were given the same features"],
   "It gave up a little fit on the training data and did better on the test data, which is what "
   "regularization is for",
   "Regularization adds a penalty for complexity. The Lasso model fits the training data slightly less "
   "closely (its training R2 is a bit lower), but its test R2 is higher and its test RMSE lower, and the "
   "gap between training and test shrinks. A simpler model that generalizes better is the whole point: less "
   "overfitting.",
   context=FS4_CONTEXT, src=FS4_CODE, source="Final review page: regularization and overfitting",
   skills=("build", "regress"),
   traps={"It overfit more, because a lower training R2 always means more overfitting":
              "Overfitting shows up as a training score much HIGHER than the test score. Lasso narrowed that gap.",
          "It made the model worse everywhere, because its training R2 went down":
              "The training score is not the goal. On the test set, the data that matters, Lasso is better.",
          "Nothing: the two models are the same because they were given the same features":
              "Same inputs, different models: the coefficient table shows Lasso set four coefficients to 0."})


# ----- FS5: Rent 'affordable' classification (Week 10 lab) --------------------------------------
FS5_CONTEXT = """
SF RENTALS - IS A LISTING AFFORDABLE? (Week 10 lab). The target is affordable = 1 if the listing's price
is under $3,000, otherwise 0. The code builds a small synthetic stand-in for the cleaned rent.csv listings
and predicts affordable from beds, baths and sqft with three models: a single decision tree with no depth
limit, a random forest of 200 trees, and gradient boosting with 100 small trees. It prints each model's
training and test accuracy and the random forest's feature importances.

--- OUTPUT ---
Decision tree      train accuracy 0.998   test accuracy 0.787
Random forest      train accuracy 0.998   test accuracy 0.806
Gradient boosting  train accuracy 0.934   test accuracy 0.838
Random forest feature importances:
beds     0.294
baths    0.022
sqft     0.684
""".strip()

FS5_CODE = """
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics import accuracy_score

# Synthetic stand-in for the cleaned SF rent listings (rent.csv)
np.random.seed(42)
n = 800
df = pd.DataFrame({'beds': np.random.randint(0, 5, n), 'baths': np.random.randint(1, 4, n)})
df['sqft'] = (450 + 280*df['beds'] + 120*df['baths'] + np.random.normal(0, 150, n)).round()
df['price'] = (900 + 1.9*df['sqft'] + 150*df['beds'] + np.random.normal(0, 600, n)).round()
df['affordable'] = (df['price'] < 3000).astype(int)

X = df[['beds', 'baths', 'sqft']]
y = df['affordable']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

models = {'Decision tree': DecisionTreeClassifier(random_state=42),
          'Random forest': RandomForestClassifier(n_estimators=200, random_state=42),
          'Gradient boosting': GradientBoostingClassifier(n_estimators=100, learning_rate=0.1, max_depth=3,
                                                          random_state=42)}
for name, model in models.items():
    model.fit(X_train, y_train)
    print(f"{name:18s} train accuracy {accuracy_score(y_train, model.predict(X_train)):.3f}   "
          f"test accuracy {accuracy_score(y_test, model.predict(X_test)):.3f}")
print("Random forest feature importances:")
print(pd.Series(models['Random forest'].feature_importances_, index=X.columns).round(3).to_string())
"""

FQ("FS5-1", FS, "W10",
   "The single decision tree is almost perfect on the training data but clearly worse on the test data, and "
   "the random forest beats it on the test data. Why does a random forest usually do better than one tree?",
   ["It trains each new tree on the errors of the tree before it",
    "It uses the test data to pick the single best tree out of the 200",
    "It averages the votes of many trees, each grown on a random sample of the rows and features, which "
    "reduces overfitting",
    "It grows one very deep tree and then removes the branches it does not need"],
   "It averages the votes of many trees, each grown on a random sample of the rows and features, which "
   "reduces overfitting",
   "This is bagging. Each tree sees a different random sample, so each one overfits in a different way, and "
   "averaging their votes cancels much of that out. The Week 10 lab: 'A single decision tree can overfit the "
   "training data' and 'A random forest combines predictions from many decision trees.'",
   context=FS5_CONTEXT, src=FS5_CODE, source="Week 10 lab: random forest vs a single tree",
   skills=("trees",),
   traps={"It trains each new tree on the errors of the tree before it":
              "That is boosting (the Gradient boosting row). A random forest's trees are built independently of "
              "each other.",
          "It uses the test data to pick the single best tree out of the 200":
              "The test data is never used in training; that would be leakage. And a forest keeps ALL its trees "
              "and lets them vote.",
          "It grows one very deep tree and then removes the branches it does not need":
              "That describes pruning a single tree. A forest is an ensemble: many trees combined."})

FQ("FS5-2", FS, "W10",
   "How does gradient boosting build its 100 trees differently from the way the random forest builds its 200?",
   ["One at a time: each new small tree focuses on the errors the earlier trees still make",
    "All at once and independently of each other, then it averages their votes",
    "It builds a single tree and then copies it 100 times",
    "It keeps adding trees until the training accuracy reaches 100%, then deletes the rest"],
   "One at a time: each new small tree focuses on the errors the earlier trees still make",
   "The Week 10 lab: 'Unlike a random forest, which builds many independent trees, gradient boosting builds "
   "trees one at a time. Each new tree focuses on improving errors made by the earlier trees.' The "
   "learning_rate (0.1 here) sets how big each correction is, which is why boosting 'may require careful "
   "tuning to avoid overfitting.'",
   context=FS5_CONTEXT, src=FS5_CODE, source="Week 10 lab: gradient boosting",
   skills=("trees",),
   traps={"All at once and independently of each other, then it averages their votes":
              "That is the random forest (bagging). Boosting is sequential: tree 2 depends on what tree 1 got wrong.",
          "It keeps adding trees until the training accuracy reaches 100%, then deletes the rest":
              "It builds exactly n_estimators trees (100). In the output its training accuracy is the LOWEST "
              "of the three, and yet it does best on the test data."})

FQ("FS5-3", FS, "W10",
   "The random forest's feature importances are printed at the bottom of the output. What can a landlord "
   "correctly take from them?",
   ["Each extra square foot raises the monthly rent by the number shown next to sqft",
    "Bigger apartments are more likely to be affordable, because sqft has the largest value",
    "The value next to sqft is the share of test listings the forest classified correctly",
    "Square footage does the most to drive the model's affordable / not affordable predictions, and baths "
    "adds almost nothing"],
   "Square footage does the most to drive the model's affordable / not affordable predictions, and baths "
   "adds almost nothing",
   "Feature importance says how much each feature contributed to the trees' splits; the values add up to 1. "
   "The lab: 'Feature importance shows what drives predictions.' It does not give a direction or a dollar "
   "amount, so it cannot say whether more sqft makes a listing more or less likely to be affordable.",
   context=FS5_CONTEXT, src=FS5_CODE, source="Week 10 lab: feature importance",
   skills=("trees",),
   traps={"Each extra square foot raises the monthly rent by the number shown next to sqft":
              "That is how you would read a linear regression coefficient. An importance is a share of the "
              "model's splitting power, with no units and no direction.",
          "Bigger apartments are more likely to be affordable, because sqft has the largest value":
              "Importance has no direction. (In this data bigger places cost more, so they are LESS likely to "
              "be under $3,000.)",
          "The value next to sqft is the share of test listings the forest classified correctly":
              "That would be accuracy, which is printed in the rows above. Importances describe features, not "
              "predictions."})

FQ("FS5-4", FS, "MB",
   "A teammate adds price to the features (X) and the test accuracy jumps to nearly 100%. What is the "
   "right reaction?",
   ["Great: price is clearly the strongest feature, so keep it and deploy the model",
    "That is data leakage: affordable was created from price, so the model is just reading off the answer",
    "That is underfitting, because the model has now become too simple",
    "That is expected, since adding any feature always improves test accuracy"],
   "That is data leakage: affordable was created from price, so the model is just reading off the answer",
   "The target is defined as price < 3000, so price contains the answer. A model that needs the price to "
   "tell you whether the price is under $3,000 is useless. This is the Week 10 lab's reflection question "
   "about adding price as a feature: an accuracy that looks too good to be true is a warning sign of leakage.",
   context=FS5_CONTEXT, src=FS5_CODE, source="Week 10 lab reflection: adding price as a feature",
   skills=("build",),
   traps={"Great: price is clearly the strongest feature, so keep it and deploy the model":
              "It is the 'strongest' only because the target was built from it. Nothing has been learned about "
              "what makes a listing affordable.",
          "That is underfitting, because the model has now become too simple":
              "Underfitting means LOW accuracy on both training and test data. This is the opposite: a score "
              "that is too good, caused by leaked information.",
          "That is expected, since adding any feature always improves test accuracy":
              "Extra features can add noise and hurt test accuracy. A jump to nearly 100% has a specific "
              "cause: the feature contains the target."})


# ----- FS6: Restaurant reviews text analytics (Weeks 13-14), illustrative output, no code --------
FS6_CONTEXT = """
RESTAURANT REVIEWS - TEXT ANALYTICS (Week 13 assignment, plus the Week 14 LLM idea). A restaurant group
has 1,000 customer reviews in Restaurant_Reviews.tsv with two columns: Review (the text) and Liked
(1 = the customer liked the visit, 0 = did not). An analyst cleans the text (lowercase, remove
punctuation), tokenizes it, removes stopwords and lemmatizes the words. Then the analyst (1) scores every
review with VADER, a pre-built sentiment lexicon, and (2) builds a bag-of-words and fits an LDA topic
model with 3 topics.

The results below are ILLUSTRATIVE: they were typed for this practice case, not produced by running code,
because NLTK and gensim are not part of this trainer.

--- OUTPUT ---
VADER compound score (-1 = most negative ... +1 = most positive)
  Liked  compound  Review
    1     +0.84    "Loved the fresh pasta and our server was wonderful."
    0     -0.71    "Cold food, rude staff, never coming back."
    1     +0.62    "Great value, the tacos were amazing."
    0     +0.57    "Oh great, another 45 minute wait. Just what I wanted."
    0     -0.05    "Our table was right by the kitchen door."

LDA topics (top words in each topic)
  Topic 0:  wait, minute, table, slow, server, order
  Topic 1:  taco, pasta, fresh, flavor, delicious, sauce
  Topic 2:  price, value, portion, cheap, worth, deal
""".strip()

FQ("FS6-1", FS, "W13",
   "During preprocessing, which step turns 'waited', 'waiting' and 'waits' into the single base word 'wait'?",
   ["Tokenization", "Stopword removal", "Lemmatization", "Topic modeling"],
   "Lemmatization",
   "Lemmatization reduces each word to its base (dictionary) form: the Week 13 demo's examples are "
   "'running' -> 'run' and 'better' -> 'good'. It makes different forms of a word count as the same word in "
   "the bag-of-words.",
   context=FS6_CONTEXT, source="Week 13 demo: tokenize, remove stopwords, lemmatize",
   skills=("text",),
   traps={"Tokenization": "Tokenization only BREAKS the text into pieces (words or sentences). 'waited' and "
                          "'waiting' would still be two different tokens.",
          "Stopword removal": "Stopword removal drops very common words with little meaning ('the', 'and', "
                              "'to'). It does not change the words that stay.",
          "Topic modeling": "Topic modeling (LDA) comes AFTER preprocessing. It finds themes; it does not "
                            "clean words."})

FQ("FS6-2", FS, "W13",
   "VADER scored these reviews without ever looking at the Liked column. What kind of sentiment analysis is "
   "that, and what would the supervised alternative be?",
   ["Supervised, because VADER's word list says which words are positive; the alternative is K-Means",
    "Lexicon (rule-based) scoring that needs no training labels; the supervised alternative is training a "
    "classifier on reviews labeled with Liked",
    "Topic modeling; the supervised alternative is LDA with more topics",
    "Regression, because the compound score is a number; the alternative is clustering the reviews"],
   "Lexicon (rule-based) scoring that needs no training labels; the supervised alternative is training a "
   "classifier on reviews labeled with Liked",
   "VADER is a pre-built, rule-based tool: it looks words up in its lexicon and combines their scores, so it "
   "is used 'without training' on your own data (the unsupervised route). The supervised route uses the "
   "labels: turn the reviews into word counts and train a classifier such as Naive Bayes to predict Liked, "
   "like the Week 12 spam demo.",
   context=FS6_CONTEXT, source="Week 13 lab: rule-based sentiment tools; final review page: supervised vs unsupervised",
   skills=("text",),
   traps={"Supervised, because VADER's word list says which words are positive; the alternative is K-Means":
              "Supervised means the model LEARNS from labeled examples of your target (Liked). VADER never sees "
              "them. And K-Means is unsupervised clustering, not a supervised alternative.",
          "Topic modeling; the supervised alternative is LDA with more topics":
              "Topic modeling finds WHAT reviews are about. Sentiment is how positive or negative they are. LDA "
              "is unsupervised however many topics you ask for.",
          "Regression, because the compound score is a number; the alternative is clustering the reviews":
              "No model was trained to produce the compound score; it comes from a lookup of word scores. "
              "Clustering is not supervised either."})

FQ("FS6-3", FS, "W13",
   "The LDA output lists three topics. How is topic modeling different from clustering the reviews with K-Means?",
   ["LDA needs the Liked labels to learn its topics, while clustering does not",
    "LDA gives every review a positive or negative score, while clustering finds themes",
    "There is no difference: LDA is K-Means under a different name",
    "LDA describes each topic as a group of words and lets one review mix several topics, while clustering "
    "puts each review into exactly one group"],
   "LDA describes each topic as a group of words and lets one review mix several topics, while clustering "
   "puts each review into exactly one group",
   "Both are unsupervised. A topic model's output is topics (sets of words that tend to appear together) and "
   "each document is a blend of them: one review can be mostly Topic 0 (waiting) and partly Topic 2 (price). "
   "Clustering documents assigns every review to a single cluster. In the assignment you then name each "
   "topic in 2-3 words, such as 'Slow Service'.",
   context=FS6_CONTEXT, source="Week 13 assignment (LDA); final review page: topic modeling vs clustering documents",
   skills=("text", "cluster"),
   traps={"LDA needs the Liked labels to learn its topics, while clustering does not":
              "LDA never uses Liked. Like clustering, it is unsupervised: it works from the words alone.",
          "LDA gives every review a positive or negative score, while clustering finds themes":
              "Positive / negative scoring is sentiment analysis (VADER). Finding themes is what LDA does.",
          "There is no difference: LDA is K-Means under a different name":
              "They are different methods. K-Means gives each document one cluster by distance; LDA gives each "
              "document a mix of topics made of words."})

FQ("FS6-4", FS, "W14",
   "The fourth review is sarcastic: VADER gave it +0.57 even though the customer did not like the visit. Why "
   "would a transformer-based LLM probably get it right, and what is the trade-off?",
   ["It reads the whole sentence in context instead of adding up word scores, but it costs more (API fees, "
    "rate limits, slower) and is harder to explain",
    "It has a longer list of negative words than VADER, and it is free and instant to run",
    "It was trained on this restaurant's Liked column, so it already knows the right answers",
    "It removes stopwords more aggressively, which makes the sarcasm disappear"],
   "It reads the whole sentence in context instead of adding up word scores, but it costs more (API fees, "
   "rate limits, slower) and is harder to explain",
   "A lexicon tool sees 'great' and 'wanted' and adds up positive points. A transformer uses attention to "
   "read every word in the context of the others, so it can tell the tone is sarcastic: the Week 14 lab says "
   "LLMs 'understand language more like a human' while lexicon tools 'rely on predefined rules or "
   "dictionaries.' The price is cost and speed (the lab's rate limits and time for 1,000 requests) and a "
   "black-box model.",
   context=FS6_CONTEXT, source="Week 14 lab: LLM through an API vs lexicon tools",
   skills=("text",),
   traps={"It has a longer list of negative words than VADER, and it is free and instant to run":
              "An LLM does not work from a word list at all, and it is not free or instant: API calls cost "
              "money, are rate-limited and take time.",
          "It was trained on this restaurant's Liked column, so it already knows the right answers":
              "A general LLM is pre-trained on huge amounts of other text (self-supervised), not on this "
              "restaurant's labels.",
          "It removes stopwords more aggressively, which makes the sarcasm disappear":
              "Removing words would throw away the very context that signals sarcasm. Transformers keep the "
              "whole sentence, word order included."})


# ---------------------------------------------------------------------------
# SHORT ANSWERS (2-3 sentences each). FE1 is the professor's practice-final Q11; these are practice prompts.
# ---------------------------------------------------------------------------
FESSAYS += [
    {"id": "FE2", "source": "Building models: overfitting vs underfitting",
     "prompt": "A model scores 99% accuracy on its training data but only 71% on the test data. In 2-3 "
               "sentences, explain what is happening, how an underfit model would look different, and one "
               "thing you could do about it.",
     "points": [("names the problem: overfitting", ["overfit", "over-fit", "over fit", "memoriz"]),
                ("it does not generalize to unseen data", ["generaliz", "unseen", "new data", "test set", "test data"]),
                ("underfit = too simple, low on BOTH training and test", ["underfit", "under-fit", "too simple", "low on both", "both low"]),
                ("a fix: simpler model / regularization / more data", ["max_depth", "depth", "simpl", "regulariz", "prun", "more data", "penalt"])],
     "model": "The model is overfitting: it memorized the training data, noise included, so it does not "
              "generalize and scores much lower on unseen test data. An underfit model is too simple and "
              "scores low on both training and test data. To reduce overfitting, simplify the model (for "
              "example a smaller max_depth) or add regularization."},
    {"id": "FE3", "source": "Building models: train / test split and data leakage",
     "prompt": "In 2-3 sentences, explain why we split data into training and testing sets, and what data "
               "leakage is. Give one example of leakage from the course.",
     "points": [("the test set checks performance on unseen data", ["unseen", "new data", "generaliz", "held-out", "held out", "hold out", "never seen", "not seen"]),
                ("leakage = information the model would not have when predicting", ["would not have", "wouldn't have", "not available", "not known", "known after", "only known", "the answer", "from the target", "from the test"]),
                ("leakage makes results look too good", ["too good", "unrealistic", "inflat", "optimistic", "misleading", "useless", "perfect"]),
                ("a course example", ["product", "price", "affordable", "scaler", "adviseinvest", "after the call"])],
     "model": "We train on one part of the data and test on a held-out part to see how the model performs "
              "on unseen data. Data leakage is when the model gets information it would not have at "
              "prediction time, which makes its results look too good. Example: AdviseInvest's Product "
              "column is only known after the call, so it must be removed."},
    {"id": "FE4", "source": "Week 10: accuracy on unbalanced data",
     "prompt": "Only 3% of a bank's transactions are fraud, and a model reports 97% accuracy. In 2-3 "
               "sentences, explain why that accuracy could be misleading and what you would look at instead.",
     "points": [("the classes are unbalanced: the majority class dominates", ["unbalanced", "imbalanced", "majority", "rare", "most transactions"]),
                ("predicting 'not fraud' every time already gives 97%", ["every transaction", "everything", "always predict", "all transactions", "never predict", "every time", "all legit"]),
                ("such a model catches no fraud at all", ["misses every", "miss every", "misses all", "catches no", "catching no", "zero", "none of the fraud", "any fraud", "no fraud"]),
                ("look at recall / precision / F1 / the confusion matrix", ["recall", "precision", "f1", "f-1", "confusion matrix", "auc"])],
     "model": "The classes are unbalanced, so a model that predicts 'legitimate' for every transaction is "
              "already 97% accurate while it misses every fraud case. Accuracy hides that because the "
              "majority class dominates it. I would look at the confusion matrix and the recall, precision "
              "and F1 for the fraud class instead."},
    {"id": "FE5", "source": "Week 10: precision vs recall",
     "prompt": "In 2-3 sentences, explain the difference between precision and recall, and give a business "
               "example where recall matters more than precision.",
     "points": [("precision: of the cases the model flagged positive, how many were right", ["flagged", "predicted positive", "predicted as", "of the predictions", "it predicted", "model said"]),
                ("recall: of the actual positives, how many the model caught", ["actual positive", "actually positive", "real positive", "did the model catch", "caught", "found", "captur"]),
                ("a business example", ["fraud", "disease", "cancer", "churn", "cancel", "medical", "defect", "safety"]),
                ("why: a missed positive (false negative) costs more", ["false negative", "missed", "missing", "costs more", "costs far more", "more costly", "more expensive"])],
     "model": "Precision asks: of the cases the model flagged as positive, how many really were positive? "
              "Recall asks: of the actual positives, how many did the model catch? In fraud detection recall "
              "matters more, because a missed fraud (a false negative) costs far more than checking a "
              "legitimate transaction that was flagged by mistake."},
    {"id": "FE6", "source": "Building models: bias-variance tradeoff",
     "prompt": "In 2-3 sentences, explain the bias-variance tradeoff and what happens to bias and variance as "
               "a model becomes more complex.",
     "points": [("bias: error from a model that is too simple (underfitting)", ["too simple", "underfit", "simple model", "misses the pattern"]),
                ("variance: too sensitive to the training data (overfitting)", ["overfit", "sensitive", "noise", "memoriz"]),
                ("more complexity: bias goes down, variance goes up", ["bias goes down", "bias decreases", "bias falls", "bias drops", "lower bias", "less bias", "variance goes up", "variance increases", "variance rises", "higher variance", "more variance"]),
                ("goal: the balance that generalizes best", ["balance", "sweet spot", "generaliz", "unseen", "new data", "middle"])],
     "model": "Bias is error from a model that is too simple and underfits; variance is error from a model so "
              "flexible that it is sensitive to noise in the training data and overfits. As complexity "
              "increases, bias goes down but variance goes up. The goal is the balance point where the model "
              "generalizes best to new data."},
    {"id": "FE7", "source": "Week 9: K-Means",
     "prompt": "You are clustering rental listings on price, beds and sqft with K-Means. In 2-3 sentences, "
               "explain why you should standardize the features first and how you would choose the number "
               "of clusters k.",
     "points": [("K-Means is based on distance to a centroid", ["distance", "centroid", "nearest", "closest"]),
                ("larger-scale variables (price, sqft) would dominate", ["dominat", "larger-scale", "larger scale", "large scale", "bigger numbers", "larger numbers", "more influence", "more weight"]),
                ("choose k with the elbow method on WCSS", ["elbow", "wcss", "inertia", "within-cluster", "within cluster"]),
                ("and / or silhouette, Davies-Bouldin", ["silhouette", "davies", "bouldin"])],
     "model": "K-Means groups points by distance to a centroid, so without standardizing, the larger-scale "
              "variables such as price and sqft would dominate beds. To choose k, I would plot WCSS for "
              "several values and look for the elbow, and compare the silhouette score (higher is better) "
              "and the Davies-Bouldin index (lower is better)."},
    {"id": "FE8", "source": "Week 10: random forest vs a single tree",
     "prompt": "In 2-3 sentences, explain why a random forest usually predicts better than a single decision "
               "tree, and name one thing you give up by using it.",
     "points": [("it combines many trees (votes / averages)", ["many trees", "multiple trees", "hundreds of trees", "average", "vote", "combin", "ensemble"]),
                ("each tree uses a random sample of rows / features (bagging)", ["random sample", "random subset", "bootstrap", "bagging", "random features", "randomized", "different sample"]),
                ("that reduces overfitting / variance", ["overfit", "variance", "generaliz"]),
                ("the cost: harder to interpret or explain", ["interpret", "explain", "black box", "plot", "slower"])],
     "model": "A single deep tree can overfit the training data. A random forest builds many trees, each on "
              "a random sample of the rows and features (bagging), and averages their votes, which reduces "
              "overfitting and generalizes better. The cost is interpretability: you can plot and explain "
              "one tree, but not 200 of them."},
    {"id": "FE9", "source": "Week 12 lab: the C hyperparameter in SVM",
     "prompt": "In 2-3 sentences, explain what the C hyperparameter controls in a Support Vector Machine and "
               "what can happen if C is set very high.",
     "points": [("C trades margin width against training mistakes", ["margin", "trade-off", "tradeoff", "trade off", "misclassif"]),
                ("high C: tries to classify every training point correctly", ["every training", "all training", "all the training", "each training", "narrow", "fit the training"]),
                ("risk: overfitting, worse on unseen data", ["overfit", "generaliz", "unseen", "new data"]),
                ("low C: allows some mistakes for a wider margin", ["wider", "small c", "low c", "smaller c", "lower c", "allow", "tolerat"])],
     "model": "C controls the trade-off between a wide margin and misclassifying training points. A very "
              "high C makes the SVM try to classify every training example correctly, giving a narrow "
              "margin that can overfit and do poorly on unseen data. A small C allows some mistakes in "
              "exchange for a wider margin, which usually generalizes better."},
    {"id": "FE10", "source": "Week 11: logistic regression",
     "prompt": "In 2-3 sentences, explain why logistic regression produces an S-shaped (sigmoid) curve "
               "instead of a straight line, and how the model turns that curve into a yes / no prediction.",
     "points": [("it predicts the probability of the positive class", ["probab", "likelihood", "chance"]),
                ("a probability must stay between 0 and 1", ["between 0 and 1", "0 and 1", "0 to 1", "zero and one", "squash", "squeez", "bounded"]),
                ("a straight line would go below 0 and above 1", ["straight line", "below 0", "above 1", "less than 0", "greater than 1", "below zero", "above one", "linear"]),
                ("a threshold (usually 0.5) gives the class", ["threshold", "cutoff", "cut-off", "0.5", "50%"])],
     "model": "Logistic regression predicts the probability of the positive class, and a probability has to "
              "stay between 0 and 1. A straight line would run below 0 and above 1, so the linear score is "
              "passed through the sigmoid function, which bends it into an S shape. A threshold, usually "
              "0.5, turns the probability into yes or no."},
    {"id": "FE11", "source": "Week 12: Naive Bayes",
     "prompt": "In 2-3 sentences, explain what the 'naive' assumption in Naive Bayes is, why it is usually "
               "not literally true, and why the model is still useful.",
     "points": [("assumes the features are independent of each other", ["independen", "unrelated", "not related", "do not affect each other", "don't affect each other"]),
                ("in real data features are often related", ["correlat", "appear together", "go together", "depend on", "in reality", "rarely true", "not true", "not always true", "isn't always true"]),
                ("still useful: fast, simple, a good baseline", ["fast", "quick", "simple", "baseline", "efficient", "works well", "surprisingly well"]),
                ("works well for text such as spam filtering", ["spam", "text", "email", "word"])],
     "model": "Naive Bayes assumes every feature is independent of the others given the class. In reality "
              "features are often correlated, for example the words 'free' and 'winner' appear together in "
              "spam. It is still useful because it is fast and simple, makes a good baseline, and works "
              "surprisingly well for text problems such as spam filtering."},
    {"id": "FE12", "source": "Week 12: deep learning as a black box",
     "prompt": "In 2-3 sentences, explain why deep learning models are often called a 'black box' and how "
               "they differ from traditional machine learning models in the way features are created.",
     "points": [("it learns / generates its own features from the raw data", ["own features", "learns features", "learn the features", "features automatically", "generates its", "creates its own", "from raw", "raw data"]),
                ("many hidden layers and weights", ["layer", "weights", "neuron", "parameters"]),
                ("so it is hard to explain why it made a prediction", ["explain", "interpret", "understand why", "transparen", "trace"]),
                ("traditional ML: a person engineers the features", ["engineer", "by hand", "analyst", "human", "manually", "a person"])],
     "model": "A deep learning model passes data through many hidden layers with thousands of weights and "
              "learns its own features from the raw data. Because nobody defined those features, it is hard "
              "to explain why it made a particular prediction, so it is called a black box. In traditional "
              "machine learning an analyst engineers the features by hand, which is easier to interpret."},
    {"id": "FE13", "source": "Week 13: transformer-based models",
     "prompt": "In 2-3 sentences, explain why transformer-based models such as BERT are more powerful than "
               "traditional text techniques such as bag-of-words counts or a sentiment lexicon.",
     "points": [("traditional methods count words separately and ignore order", ["word order", "ignore", "separately", "individual words", "one word at a time", "isolat", "count"]),
                ("transformers read each word in context (attention)", ["context", "attention", "whole sentence", "surrounding words", "entire sentence"]),
                ("so they capture meaning: negation, sarcasm, tone", ["sarcas", "negation", "tone", "meaning", "ambigu", "not good"]),
                ("pre-trained on huge amounts of text (self-supervised)", ["pre-train", "pretrain", "self-supervis", "huge", "massive", "fine-tun", "masked"])],
     "model": "Bag-of-words and lexicon methods count individual words and ignore word order, so 'not good' "
              "and 'good' look alike. Transformers use attention to read each word in the context of the "
              "whole sentence, so they capture meaning, negation and sarcasm. They are also pre-trained on "
              "huge amounts of text with self-supervised learning and can then be fine-tuned for a task."},
    {"id": "FE14", "source": "Week 13: topic modeling vs sentiment analysis",
     "prompt": "A restaurant has 1,000 written reviews. In 2-3 sentences, explain the difference between "
               "running sentiment analysis and running topic modeling on them, and what each would tell "
               "the owner.",
     "points": [("sentiment: how positive or negative each review is", ["positive", "negative", "polarity", "feel", "happy", "opinion"]),
                ("topic modeling: the themes customers talk about", ["theme", "subject", "talk about", "groups of words", "appear together", "what the reviews are about"]),
                ("topic modeling (LDA) is unsupervised", ["unsupervised", "no labels", "without labels", "lda", "unlabeled"]),
                ("together: which topics customers like or dislike", ["together", "combine", "by topic", "which topics", "each theme", "per topic"])],
     "model": "Sentiment analysis scores how positive or negative each review is, so the owner sees whether "
              "customers are happy. Topic modeling, such as LDA, is unsupervised and finds the themes "
              "customers talk about, like slow service or prices, as groups of words that appear together. "
              "Used together, they show which topics customers feel good or bad about."},
    {"id": "FE15", "source": "Week 10 assignment: accuracy vs business value",
     "prompt": "In 2-3 sentences, explain why a business might choose a model with slightly lower accuracy "
               "over the most accurate one. Use an example.",
     "points": [("different mistakes have different costs; profit matters", ["cost", "profit", "expensive", "revenue", "dollar", "$"]),
                ("another metric may fit the goal better (recall / precision)", ["recall", "precision", "false negative", "false positive", "f1"]),
                ("a simpler model is easier to explain to managers", ["interpret", "explain", "understand", "black box", "transparen", "trust"]),
                ("an example", ["adviseinvest", "fraud", "churn", "hotel", "landlord", "call", "loan", "cancel"])],
     "model": "Accuracy treats every mistake the same, but in business the mistakes have different costs. "
              "AdviseInvest cares about profit: an answered call earns $75 and a wasted call costs $25, so a "
              "model with better recall or precision can earn more even with lower accuracy. A simpler "
              "model, such as a decision tree, may also be chosen because managers can understand and "
              "explain it."},
]


# ---------------------------------------------------------------------------
# FINAL: cheat sheets (F3) and Code Lab / Playground examples
# ---------------------------------------------------------------------------
FCHEAT_TABS = [
    {"key": "models", "title": "models", "blocks": [
        {"kind": "static", "heading": "Supervised vs unsupervised", "cols": ["Kind", "What it means"], "widths": [22],
         "rows": [("Supervised", "there IS a target (label) to predict. Classification = a category (leave / stay). Regression = a number (price)"),
                  ("Unsupervised", "NO target. The model finds structure by itself: clustering customers into segments, topic modeling"),
                  ("Self-supervised", "the labels come from the data itself (hide a word, predict it). How BERT and LLMs are pre-trained")]},
        {"kind": "static", "heading": "The models, one line each", "cols": ["Model", "Used for", "How it works / watch out"], "widths": [22, 26],
         "rows": [("K-Means", "clustering", "assign each point to the nearest centroid, move the centroids, repeat until stable. You choose k. Scale first"),
                  ("GMM (Gaussian mixture)", "clustering (soft)", "gives each row a PROBABILITY of belonging to each cluster; clusters can be stretched ovals of different sizes"),
                  ("Decision tree", "classification / regr.", "yes/no splits; each split is the one with the highest information gain (biggest drop in entropy). Easy to explain; a deep tree overfits"),
                  ("Random forest", "ensemble: BAGGING", "many trees, each on a random sample of rows + random features, then majority vote / average. Less overfitting than one tree"),
                  ("Gradient boosting", "ensemble: BOOSTING", "trees built ONE AT A TIME, each one fixing the errors of the trees before it. learning_rate = size of each fix"),
                  ("Linear regression", "regression (a number)", "straight line: prediction = intercept + b1*x1 + b2*x2 ... The coefficients (betas) are estimated from the data"),
                  ("Logistic regression", "classification (yes/no)", "a linear score pushed through the S-shaped sigmoid -> a probability between 0 and 1. Positive coefficient = class 1 more likely"),
                  ("K-NN", "classification / regr.", "find the K closest rows (distance), take the majority class or the average. Low K = jumpy, overfits. High K = smooth, can underfit. Scale first"),
                  ("Naive Bayes", "classification (text!)", "Bayes' theorem + the NAIVE assumption: features are independent of each other given the class. Fast baseline, spam filters"),
                  ("SVM (SVC / SVR)", "classification / regr.", "the boundary with the WIDEST margin; the closest points are the support vectors; a kernel (rbf) bends the boundary. Scale first"),
                  ("Neural network", "classification / regr.", "layers of neurons with weights. Forward pass = predict. Backpropagation = adjust the weights from the error. Powerful, but a black box")]},
        {"kind": "static", "heading": "Decision tree words", "cols": ["Word", "Meaning"], "widths": [22],
         "rows": [("Entropy", "how MIXED a group is. 0 = pure (all one class). 1 = a 50/50 mix of two classes"),
                  ("Information gain", "entropy before the split minus the (weighted) entropy after it. The tree takes the split with the HIGHEST gain"),
                  ("Root / leaf", "root = the first split (the most informative feature). Leaf = an end node that gives the prediction"),
                  ("max_depth", "how many levels of splits are allowed. Smaller = simpler tree = less overfitting"),
                  ("Feature importance", "how much each feature contributed to the splits: 'what drives the predictions'")]},
        {"kind": "static", "heading": "SVM words", "cols": ["Word", "Meaning"], "widths": [22],
         "rows": [("Hyperplane", "the decision boundary that separates the classes"),
                  ("Margin", "the gap between the boundary and the nearest points of each class. SVM makes it as WIDE as possible"),
                  ("Support vectors", "the training points closest to the boundary. They alone define where it goes"),
                  ("Kernel trick", "lets the SVM draw a NON-linear boundary (kernel='rbf' or 'poly') instead of a straight one ('linear')"),
                  ("C", "penalty for mistakes. LARGE C = classify every training point right = narrow margin = overfit risk. SMALL C = wider margin, generalizes better"),
                  ("SVC vs SVR", "SVC = classification, SVR = regression")]},
        {"kind": "static", "heading": "Neural networks and deep learning", "cols": ["Word", "Meaning"], "widths": [22],
         "rows": [("Layers", "input layer (the features) -> hidden layers -> output layer (the prediction). Each layer is made of neurons"),
                  ("Neuron / weight", "a neuron adds up its weighted inputs and applies an activation function. The weights are what the network learns"),
                  ("Forward pass", "data flows input -> output to produce a prediction"),
                  ("Backward pass", "backpropagation: the prediction error is sent backward to adjust the weights. Repeat for many epochs"),
                  ("Deep learning", "a neural network with MANY hidden layers. It builds its own features from raw input (traditional ML needs features people engineered)"),
                  ("Black box", "the 'reasoning' is millions of weights, so there is no simple rule to show a manager. Accurate but hard to explain"),
                  ("FNN", "feed-forward network: ordinary tabular data (rows and columns)"),
                  ("CNN", "convolutional network: images (and video)"),
                  ("RNN", "recurrent network: sequences, i.e. text, speech, time series")]}]},

    {"key": "build", "title": "build & tune", "blocks": [
        {"kind": "static", "heading": "Steps in supervised learning", "cols": ["Step", "What you do"], "widths": [6],
         "rows": [("1", "Pick the target and the features. Drop anything you would NOT know at prediction time (leakage)"),
                  ("2", "Clean and prepare: missing values, types, encode categories (pd.get_dummies)"),
                  ("3", "Split into training and testing sets (train_test_split; stratify=y keeps the class balance)"),
                  ("4", "Fit the scaler on the TRAINING data only, then transform both sets"),
                  ("5", "Train: model.fit(X_train, y_train)"),
                  ("6", "Predict on the test set and evaluate. Compare with the baseline (e.g. always predict the majority class)"),
                  ("7", "Tune hyperparameters (cross-validation) and compare models. Check for overfitting"),
                  ("8", "Use it on new data, with the SAME cleaning and the same dummy columns")]},
        {"kind": "static", "heading": "Data leakage  (the model sees information it would not have in real life)", "cols": ["Example from the course", "Why it is leakage"], "widths": [40],
         "rows": [("AdviseInvest 'Product' column", "only known AFTER the call is answered, so it gives away the target. Remove it"),
                  ("price as a feature for 'affordable'", "the target was built FROM price (price < 3000), so the model just reads the answer"),
                  ("scaler fit on all rows before the split", "the test rows influenced the scaling. Fit on train only"),
                  ("Sign of leakage", "accuracy that looks too good to be true")]},
        {"kind": "static", "heading": "Why split? Why cross-validate?", "cols": ["Idea", "Meaning"], "widths": [26],
         "rows": [("Train / test split", "the test set is unseen data, so it shows how the model GENERALIZES. test_size=0.3 = 30% test, 70% train"),
                  ("k-fold cross-validation", "cut the data into k folds; train on k-1, test on the one left out; rotate k times; average the scores"),
                  ("Why use CV", "a more reliable estimate than one lucky / unlucky split, and every row gets used for testing once. Used for tuning"),
                  ("Baseline", "the score of a naive rule (always the majority class). A model must beat it to be worth anything")]},
        {"kind": "static", "heading": "Underfitting vs overfitting", "cols": ["", "Training accuracy", "Test accuracy", "Cause / fix"], "widths": [14, 20, 18],
         "rows": [("Underfit", "low", "low", "model too SIMPLE (high bias). Fix: more complex model, better features"),
                  ("Balanced", "good", "close to training", "generalizes; test meaningfully better than the baseline"),
                  ("Overfit", "very high", "much lower", "model too COMPLEX, memorized noise (high variance). Fix: simplify, regularize, more data")]},
        {"kind": "static", "heading": "Bias-variance tradeoff", "cols": ["Word", "Meaning"], "widths": [22],
         "rows": [("Bias", "error from a model that is too simple and misses the pattern -> underfitting"),
                  ("Variance", "error from a model that is too sensitive to its particular training data -> overfitting"),
                  ("The tradeoff", "as complexity goes UP, bias goes DOWN but variance goes UP. You cannot minimize both; aim for the sweet spot"),
                  ("Generalization", "performing well on new, unseen data. That is the real goal, not a perfect training score"),
                  ("Regularization", "adding a PENALTY for complexity so the model cannot overfit as easily")]},
        {"kind": "static", "heading": "Hyperparameters = settings YOU choose before training  (tuning = trying values to find the best)", "cols": ["Hyperparameter", "Model", "Effect"], "widths": [22, 24],
         "rows": [("max_depth", "trees, forests, boosting", "deeper = more complex = more overfitting risk. max_depth=3 or 4 in the labs"),
                  ("n_estimators", "random forest, boosting", "number of trees (200 / 100 in Lab 10)"),
                  ("learning_rate", "gradient boosting", "size of each tree's correction. Smaller rate needs more trees"),
                  ("C", "SVM", "large = fit training points harder (overfit risk). small = wider margin"),
                  ("kernel, gamma", "SVM", "shape of the boundary: 'linear', 'rbf', 'poly'"),
                  ("K (n_neighbors)", "K-NN", "low K = overfit, high K = underfit"),
                  ("alpha", "lasso (L1), ridge (L2)", "strength of the penalty. LassoCV picks it by cross-validation"),
                  ("n_clusters", "K-Means, GMM", "the number of clusters k"),
                  ("epochs, dropout", "neural networks", "passes through the data; dropout randomly switches neurons off to reduce overfitting"),
                  ("NOT hyperparameters", "", "coefficients, weights and split rules are LEARNED from the data (parameters)")]}]},

    {"key": "metrics", "title": "metrics", "blocks": [
        {"kind": "static", "heading": "The confusion matrix  (scikit-learn: rows = actual, columns = predicted)", "cols": ["", "Predicted NO (0)", "Predicted YES (1)"], "widths": [18, 34],
         "rows": [("Actual NO (0)", "TN  true negative: correctly said no", "FP  false positive: a false alarm"),
                  ("Actual YES (1)", "FN  false negative: a miss", "TP  true positive: correctly caught")]},
        {"kind": "static", "heading": "The metrics", "cols": ["Metric", "Formula", "In words"], "widths": [12, 30],
         "rows": [("Accuracy", "(TP + TN) / all", "share of ALL predictions that were right"),
                  ("Precision", "TP / (TP + FP)", "of the ones I FLAGGED as yes, how many really were yes"),
                  ("Recall", "TP / (TP + FN)", "of the REAL yes cases, how many did I catch"),
                  ("F1", "2 x P x R / (P + R)", "one number balancing precision and recall. Good for unbalanced data"),
                  ("ROC curve", "TPR vs FPR", "the trade-off between catching positives and false alarms at every threshold"),
                  ("AUC", "area under the ROC", "0.5 = random guessing, 1.0 = perfect. How well the model RANKS positives above negatives")]},
        {"kind": "static", "heading": "Worked example: the fraud SVM on the practice final  (TN 270, FP 0, FN 10, TP 20)", "cols": ["Metric", "Calculation"], "widths": [14],
         "rows": [("Accuracy", "(20 + 270) / 300 = 96.67%"),
                  ("Baseline", "always say 'Legit' = 270 / 300 = 90% accurate and catches ZERO fraud. Accuracy flatters on unbalanced data"),
                  ("Precision", "20 / (20 + 0) = 1.00  -> every transaction it flagged really was fraud"),
                  ("Recall", "20 / (20 + 10) = 0.67  -> it MISSED a third of the fraud"),
                  ("F1", "2 x 1.00 x 0.67 / 1.67 = 0.80")]},
        {"kind": "static", "heading": "Which metric matters?", "cols": ["Situation", "Watch"], "widths": [46],
         "rows": [("A miss is costly (fraud, disease)", "RECALL: do not let positives slip through"),
                  ("A false alarm is costly (spam, wasted calls)", "PRECISION: be right when you flag"),
                  ("Unbalanced classes", "not accuracy alone: use precision, recall, F1, AUC and the baseline"),
                  ("Money is the goal (AdviseInvest)", "profit = TP x 75 - FP x 25. The best model for the business may not be the most accurate")]}]},

    {"key": "cluster", "title": "clustering", "blocks": [
        {"kind": "static", "heading": "K-Means in four steps  (unsupervised: there is no target variable)", "cols": ["Step", "What happens"], "widths": [6],
         "rows": [("1", "choose k (the number of clusters) and start with k centroids"),
                  ("2", "ASSIGN every point to its nearest centroid"),
                  ("3", "UPDATE each centroid to the average of its points"),
                  ("4", "repeat 2-3 until the assignments stop changing")]},
        {"kind": "static", "heading": "How good are the clusters? How many should there be?", "cols": ["Measure", "Better when", "Meaning"], "widths": [22, 14],
         "rows": [("WCSS (inertia_)", "LOWER", "within-cluster sum of squares: how tight the clusters are. It ALWAYS drops when you add clusters"),
                  ("Elbow method", "-", "plot WCSS against k and pick the bend, where adding clusters stops helping much"),
                  ("Silhouette score", "HIGHER", "from -1 to 1. Near 1 = tight and well separated. Near 0 = overlapping. Negative = wrong cluster"),
                  ("Davies-Bouldin index", "LOWER", "how similar each cluster is to its closest neighbor. 0 is the best possible")]},
        {"kind": "static", "heading": "Things the labs stressed", "cols": ["Point", "Why"], "widths": [30],
         "rows": [("Standardize first", "otherwise the larger-scale variable (price) dominates the distance and decides the clusters"),
                  ("Outliers / missing values", "K-Means uses averages and distances, so outliers drag centroids and missing rows must be handled first"),
                  ("More than 3 variables", "clusters get hard to visualize; describe them by their averages instead"),
                  ("Manual bins (pd.cut)", "simple, rule-based, one variable at a time. Good when business rules already exist"),
                  ("K-Means", "finds hidden patterns across SEVERAL variables at once: market segmentation, targeting"),
                  ("Clustering vs supervised", "use clustering when there is no labeled outcome and you want to discover groups")]},
        {"kind": "static", "heading": "K-Means vs Gaussian mixture (GMM)", "cols": ["", "K-Means", "GMM"], "widths": [16, 40],
         "rows": [("Assignment", "HARD: each row is in exactly one cluster", "SOFT: a probability for each cluster"),
                  ("Cluster shape", "round, similar size", "ovals of different sizes and directions"),
                  ("Pros", "simple, fast, easy to explain", "captures uncertainty and overlapping groups"),
                  ("Cons", "must pick k; sensitive to scale and outliers", "more complex, slower; still must pick the number")]}]},

    {"key": "regress", "title": "regression & K-NN", "blocks": [
        {"kind": "static", "heading": "How good is a regression?", "cols": ["Metric", "Better when", "Meaning"], "widths": [14, 14],
         "rows": [("R-squared", "closer to 1", "share of the variation in the target that the model explains. 0 = no better than predicting the mean"),
                  ("MAE", "LOWER", "mean absolute error: the average size of a miss, in the target's units"),
                  ("MSE", "LOWER", "mean squared error: squaring punishes big misses much more. Units are squared"),
                  ("RMSE", "LOWER", "square root of MSE: back in the target's units, still punishes big misses"),
                  ("Residual", "near 0", "actual minus predicted for one row. A good line has small residuals with no pattern")]},
        {"kind": "static", "heading": "Linear models", "cols": ["Idea", "Meaning"], "widths": [26],
         "rows": [("Coefficient (beta)", "how much the prediction changes when that feature goes up by 1, holding the others constant"),
                  ("Intercept", "the prediction when every feature is 0"),
                  ("Linear regression", "predicts a NUMBER with a straight line"),
                  ("Logistic regression", "predicts a PROBABILITY of class 1, so it is a classification model despite its name"),
                  ("Why the S-curve?", "the sigmoid squeezes any score into the range 0 to 1, so the output can be read as a probability"),
                  ("Threshold", "probability >= 0.5 -> predict class 1 (the cut-off can be moved)")]},
        {"kind": "static", "heading": "Regularization for linear models", "cols": ["Name", "Penalty", "Effect"], "widths": [14, 26],
         "rows": [("L1 = Lasso", "sum of |coefficients|", "can shrink coefficients to EXACTLY 0 = drops features (feature selection)"),
                  ("L2 = Ridge", "sum of coefficients squared", "shrinks coefficients toward 0 but keeps them all"),
                  ("Why", "", "a penalty on big coefficients keeps the model simpler, so it overfits less"),
                  ("LassoCV", "", "tries several penalty strengths and picks the best one by cross-validation (Lab 11)")]},
        {"kind": "static", "heading": "K-Nearest Neighbors", "cols": ["Idea", "Meaning"], "widths": [26],
         "rows": [("How it predicts", "classification = majority class of the K nearest rows. Regression = their average"),
                  ("Similarity", "measured by DISTANCE (e.g. Euclidean = straight-line distance)"),
                  ("Scale first", "distance is dominated by the feature with the biggest numbers unless you standardize"),
                  ("Low K (K = 1)", "follows single noisy points -> overfits"),
                  ("High K", "smoother, but can blur real differences -> underfits")]}]},

    {"key": "text", "title": "text & LLMs", "blocks": [
        {"kind": "static", "heading": "Steps in text analytics", "cols": ["Step", "What it does"], "widths": [24],
         "rows": [("1. Preprocessing", "clean the raw text so it can be counted"),
                  ("   lowercase / clean", "remove punctuation, URLs, numbers; make everything lower case"),
                  ("   tokenization", "break the text into smaller pieces (words or sentences)"),
                  ("   stopword removal", "drop common words with little meaning: the, and, to"),
                  ("   lemmatization", "reduce words to their dictionary form: running -> run, better -> good"),
                  ("2. Feature extraction", "turn the text into numbers: bag of words / word counts (CountVectorizer), n-grams"),
                  ("3. Analysis", "sentiment analysis, topic modeling, classification (spam), clustering documents")]},
        {"kind": "static", "heading": "Sentiment analysis, two ways", "cols": ["Approach", "How", "Notes"], "widths": [24, 44],
         "rows": [("Unsupervised (lexicon)", "a dictionary of scored words + rules: VADER, TextBlob", "no training needed; misses sarcasm and context"),
                  ("Supervised", "train a classifier on reviews already LABELED pos / neg", "needs labeled data; learns your own domain"),
                  ("VADER compound", "one score from -1 (most negative) to +1 (most positive)", "best on short, informal text: reviews, tweets")]},
        {"kind": "static", "heading": "Topic modeling vs clustering documents", "cols": ["", "What you get"], "widths": [24],
         "rows": [("Topic modeling (LDA)", "TOPICS = groups of words that occur together. One document can be a MIX of topics. A person names each topic"),
                  ("Clustering documents", "GROUPS of similar documents: each document is put in one cluster"),
                  ("Both", "are unsupervised: no labels needed"),
                  ("vs sentiment", "sentiment = how people FEEL (pos / neg); topics = WHAT they talk about")]},
        {"kind": "static", "heading": "Transformers and LLMs", "cols": ["Word", "Meaning"], "widths": [24],
         "rows": [("Transformer", "a deep learning model that uses ATTENTION to look at the whole sentence at once, so each word is read in context"),
                  ("Why more powerful", "bag-of-words ignores word order and context; transformers capture meaning, tone, negation, sarcasm"),
                  ("BERT", "a transformer pre-trained on huge amounts of text, then fine-tuned for a task such as sentiment"),
                  ("Self-supervised", "learns from unlabeled text by predicting hidden / next words: the text supplies its own labels"),
                  ("LLM", "a very large transformer (ChatGPT, Gemini) that generates and understands text from a prompt"),
                  ("API", "send a request (a prompt) to a model someone else hosts and get the answer back: no model of your own to run"),
                  ("Good prompt", "set the context, specify the output format, explain the objective"),
                  ("LLM downsides", "cost and rate limits, answers can vary or be wrong, data privacy, harder to audit")]}]},

    {"key": "code", "title": "code patterns", "blocks": [
        {"kind": "live", "dataset": "megatelco", "heading": "pandas, computed live   (df = the Megatelco sample, 40 rows)", "rows": [
            ("df['income'].mean()", "average of ONE column: pick the column, then call .mean() on it"),
            ("df.groupby('college')['income'].mean()", "group BY the category, pick the number column, then .mean()"),
            ("df['leave'].value_counts()", "how many rows in each category"),
            ("df['leave'].value_counts(normalize=True)", "the SHARE in each category. The biggest share is the baseline accuracy"),
            ("(df['leave'] == 'LEAVE').mean()", "the mean of True/False is the share that is True"),
            ("df.isnull().sum().sum()", "total number of missing values (one .sum() = per column)"),
            ("df['income'].dropna().shape", "dropna() on one column drops only that column's missing values"),
            ("df['college'].astype('category').dtype", "astype('category') converts a text column to a category"),
            ("pd.get_dummies(df['operating_system']).head(2)", "one-hot encoding: one True/False column per category"),
            ("pd.cut(df['income'], bins=3, labels=['Low', 'Mid', 'High']).value_counts()", "binning a number into ranges"),
            ("df.drop_duplicates().shape", "duplicate rows removed"),
        ]},
        {"kind": "static", "heading": "scikit-learn patterns from the labs", "cols": ["Code", "What to notice"], "widths": [62],
         "rows": [("train_test_split(X, y, test_size=0.2, random_state=42)", "returns FOUR things in this order: X_train, X_test, y_train, y_test"),
                  ("train_test_split(..., stratify=y)", "keeps the same class balance in both parts"),
                  ("scaler = StandardScaler()", "create it first ..."),
                  ("X_train = scaler.fit_transform(X_train)", "... FIT on the training data only"),
                  ("X_test = scaler.transform(X_test)", "... and only TRANSFORM the test data (no fit)"),
                  ("model = DecisionTreeClassifier(max_depth=4)", "hyperparameters go inside the parentheses"),
                  ("model.fit(X_train, y_train)", "train on the TRAINING set"),
                  ("y_pred = model.predict(X_test)", "predict on the TEST set"),
                  ("accuracy_score(y_test, y_pred)", "compare the true answers with the predictions"),
                  ("confusion_matrix(y_test, y_pred)", "rows = actual, columns = predicted"),
                  ("classification_report(y_test, y_pred)", "precision, recall, F1 for each class"),
                  ("model.feature_importances_", "which features drive a tree / forest"),
                  ("KMeans(n_clusters=3, random_state=42)", "k goes in n_clusters. No y: it is unsupervised"),
                  ("df['Cluster'] = kmeans.fit_predict(X_scaled)", "fit and get each row's cluster label in one step"),
                  ("kmeans.inertia_", "the WCSS"),
                  ("silhouette_score(X_scaled, labels)", "needs the data AND the cluster labels"),
                  ("LinearRegression().fit(X_train, y_train)", "then .coef_ and .intercept_ hold the betas"),
                  ("r2_score(y_test, y_pred)", "R-squared on the test set"),
                  ("SVC(kernel='rbf', C=1.0, gamma='scale')", "the SVM from Week 12"),
                  ("vectorizer.fit_transform(train_text)", "CountVectorizer: learn the words from the training text ..."),
                  ("vectorizer.transform(test_text)", "... then only transform the test text"),
                  ("cross_val_score(model, X, y, cv=5)", "5-fold cross-validation: five scores")]},
        {"kind": "static", "heading": "Typical WRONG options on 'which code works?' questions", "cols": ["Wrong code", "Why it fails"], "widths": [44],
         "rows": [("mean.df['leave_flag']", "a method comes AFTER its object: df['leave_flag'].mean()"),
                  ("df.mean(['leave_flag'])", "pick the column first; mean()'s argument is the axis, not column names"),
                  ("df['x'] == df['x'].astype('str')", "== only COMPARES. Use a single = to assign"),
                  ("df.groupby('Sales')['Region'].mean()", "backwards: group by the CATEGORY, average the NUMBER"),
                  ("df.groupby('Region')['Sales'].sum()", "runs, but gives totals, not the average"),
                  ("model.fit(X_test, y_test)", "never train on the test set"),
                  ("scaler.fit_transform(X_test)", "never FIT the scaler on the test set: transform only"),
                  ("accuracy_score(X_test, y_pred)", "compare y_test (true labels) with y_pred"),
                  ("X_train, y_train, X_test, y_test = train_test_split(X, y)", "wrong order: it is X_train, X_test, y_train, y_test"),
                  ("KMeans(k=3)", "the argument is n_clusters=3")]}]},

    {"key": "recap", "title": "first half", "blocks": [
        {"kind": "static", "heading": "CRISP-DM: six phases, in order  (first-half questions on the final are high level)", "cols": ["Phase", "What happens"], "widths": [26],
         "rows": [("1 Business Understanding", "define the business objective, success criteria, stakeholders, project plan"),
                  ("2 Data Understanding", "collect the data, describe it, explore it (EDA), check its quality"),
                  ("3 Data Preparation", "clean, fix types, handle missing / duplicates / outliers, transform, encode, split"),
                  ("4 Modeling", "choose and train models, tune them"),
                  ("5 Evaluation", "does the model meet the BUSINESS objective? metrics, baseline, review"),
                  ("6 Deployment", "put it to use, monitor, maintain. The cycle can loop back")]},
        {"kind": "static", "heading": "Types of models", "cols": ["Type", "Meaning"], "widths": [26],
         "rows": [("Supervised", "has a target: classification (category) or regression (number)"),
                  ("Unsupervised", "no target: clustering, topic modeling"),
                  ("Classification", "predict a category: leave / stay, fraud / legit, spam / not"),
                  ("Regression", "predict a number: price, years at company, next day's closing price")]},
        {"kind": "static", "heading": "Python and pandas data types", "cols": ["Type", "Example"], "widths": [26],
         "rows": [("int / float", "whole numbers 42 / decimals 3.14"),
                  ("str", "text in quotes: 'College'"),
                  ("bool", "True or False"),
                  ("list / dict", "[1, 2, 3] ordered values / {'Region': 'East'} key-value pairs"),
                  ("pandas: object", "text columns (the default for strings)"),
                  ("pandas: category", "text with a fixed set of labels: astype('category')"),
                  ("pandas: datetime", "dates: pd.to_datetime()")]},
        {"kind": "static", "heading": "Exploratory data analysis", "cols": ["Idea", "Meaning"], "widths": [26],
         "rows": [("Univariate", "ONE variable at a time: histogram, boxplot, bar chart of counts, describe()"),
                  ("Multivariate / bivariate", "relationships BETWEEN variables: scatter plot, grouped boxplot, correlation heatmap"),
                  ("Histogram", "the distribution (shape) of one numeric variable"),
                  ("Boxplot", "median, spread and outliers; good for comparing groups"),
                  ("Scatter plot", "relationship between two numeric variables"),
                  ("Bar chart", "compare categories"),
                  ("Line chart", "a trend over time")]},
        {"kind": "static", "heading": "Data preparation and transformation", "cols": ["Task", "How"], "widths": [26],
         "rows": [("Missing data", "find with isnull().sum(); drop (dropna) or fill (fillna with the median / mode)"),
                  ("Duplicates", "duplicated().sum(), drop_duplicates()"),
                  ("Outliers", "IQR rule or business rules; errors are removed / fixed, real extremes may be kept or capped"),
                  ("Data types", "astype('category'), astype(float), pd.to_datetime"),
                  ("Train / test split", "hold back part of the data to test the model on unseen rows"),
                  ("Standardization", "rescale to mean 0 and std 1 (z-scores, StandardScaler) so no variable dominates"),
                  ("Merging", "combine two tables on a shared key: pd.merge(a, b, on='id')"),
                  ("Binning", "turn a number into ranges: pd.cut (fixed edges), pd.qcut (equal-sized groups)"),
                  ("Encoding / one-hot", "turn categories into 0/1 columns: pd.get_dummies")]}]},
]

FLAB_EXAMPLES = [
    ("Split, train a tree, confusion matrix (Week 10)", "megatelco",
     "from sklearn.model_selection import train_test_split\nfrom sklearn.tree import DecisionTreeClassifier\n"
     "from sklearn.metrics import accuracy_score, confusion_matrix\n"
     "cols = ['income', 'house', 'handset_price', 'over_15mins_calls_per_month']\n"
     "df = df.dropna(subset=cols + ['leave'])\nX = df[cols]\ny = (df['leave'] == 'LEAVE').astype(int)\n"
     "print(y.value_counts(normalize=True))\n"
     "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)\n"
     "clf = DecisionTreeClassifier(max_depth=3, random_state=42)\nclf.fit(X_train, y_train)\n"
     "y_pred = clf.predict(X_test)\nprint(accuracy_score(y_test, y_pred))\nprint(confusion_matrix(y_test, y_pred))\n"
     "pd.Series(clf.feature_importances_, index=X.columns)"),
    ("K-Means: scale, cluster, WCSS and silhouette (Week 9)", "megatelco",
     "from sklearn.preprocessing import StandardScaler\nfrom sklearn.cluster import KMeans\n"
     "from sklearn.metrics import silhouette_score, davies_bouldin_score\n"
     "X = df[['income', 'house', 'handset_price']].dropna()\nX = X[X['handset_price'] > 0]\n"
     "X_scaled = StandardScaler().fit_transform(X)\n"
     "for k in range(2, 6):\n"
     "    km = KMeans(n_clusters=k, random_state=42)\n"
     "    labels = km.fit_predict(X_scaled)\n"
     "    print(k, round(km.inertia_, 1), round(silhouette_score(X_scaled, labels), 3), round(davies_bouldin_score(X_scaled, labels), 3))\n"
     "kmeans = KMeans(n_clusters=3, random_state=42)\nX['Cluster'] = kmeans.fit_predict(X_scaled)\n"
     "X.groupby('Cluster').mean().round(0)"),
    ("The fraud SVM from the practice final (Week 12)", "megatelco",
     "from sklearn.svm import SVC\nfrom sklearn.model_selection import train_test_split\n"
     "from sklearn.preprocessing import StandardScaler\n"
     "from sklearn.metrics import accuracy_score, confusion_matrix, classification_report\n"
     "np.random.seed(42)\n"
     "legit_transactions = np.random.normal(loc=[525, 25, 2], scale=[115, 2, 2], size=(900, 3))\n"
     "fraud_transactions = np.random.normal(loc=[500, 20, 3], scale=[109, 3, 1], size=(100, 3))\n"
     "X = np.vstack((legit_transactions, fraud_transactions))\ny = np.array([0]*900 + [1]*100)\n"
     "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)\n"
     "scaler = StandardScaler()\nX_train = scaler.fit_transform(X_train)\nX_test = scaler.transform(X_test)\n"
     "svm = SVC(kernel='rbf', gamma='scale', C=1.0, random_state=42)\nsvm.fit(X_train, y_train)\n"
     "y_pred = svm.predict(X_test)\nprint(confusion_matrix(y_test, y_pred))\n"
     "print(classification_report(y_test, y_pred, target_names=['Legit', 'Fraud']))\n"
     "print(round(accuracy_score(y_test, y_pred) * 100, 2))"),
    ("Overfitting: tree depth vs train / test accuracy", "megatelco",
     "from sklearn.model_selection import train_test_split\nfrom sklearn.tree import DecisionTreeClassifier\n"
     "np.random.seed(1)\nX = np.random.normal(size=(400, 5))\n"
     "y = ((X[:, 0] + X[:, 1] + np.random.normal(scale=1.5, size=400)) > 0).astype(int)\n"
     "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)\n"
     "for depth in [1, 2, 3, 5, 8, None]:\n"
     "    clf = DecisionTreeClassifier(max_depth=depth, random_state=42).fit(X_train, y_train)\n"
     "    print(depth, round(clf.score(X_train, y_train), 2), round(clf.score(X_test, y_test), 2))"),
    ("Linear regression: coefficients, R2, RMSE (Week 11)", "megatelco",
     "from sklearn.model_selection import train_test_split\nfrom sklearn.linear_model import LinearRegression\n"
     "from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error\n"
     "np.random.seed(7)\nsqft = np.random.uniform(400, 2000, 200)\nbeds = np.random.randint(0, 4, 200)\n"
     "price = 800 + 1.5 * sqft + 250 * beds + np.random.normal(scale=300, size=200)\n"
     "X = pd.DataFrame({'sqft': sqft, 'beds': beds})\ny = price\n"
     "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n"
     "model = LinearRegression()\nmodel.fit(X_train, y_train)\ny_pred = model.predict(X_test)\n"
     "print(dict(zip(X.columns, model.coef_.round(2))), round(model.intercept_, 1))\n"
     "print(round(r2_score(y_test, y_pred), 3))\n"
     "print(round(mean_squared_error(y_test, y_pred) ** 0.5, 1), round(mean_absolute_error(y_test, y_pred), 1))"),
    ("Naive Bayes spam filter (Week 12)", "megatelco",
     "from sklearn.feature_extraction.text import CountVectorizer\nfrom sklearn.naive_bayes import MultinomialNB\n"
     "emails = ['win money now', 'claim your free prize now', 'free money waiting', 'cheap loans win big',\n"
     "          'meeting at noon tomorrow', 'lunch with the team', 'project report attached', 'see you at the meeting']\n"
     "labels = [1, 1, 1, 1, 0, 0, 0, 0]\n"
     "vectorizer = CountVectorizer()\nX_vec = vectorizer.fit_transform(emails)\n"
     "print(X_vec.shape)\nmodel = MultinomialNB()\nmodel.fit(X_vec, labels)\n"
     "new = ['free prize money', 'team meeting tomorrow']\n"
     "print(model.predict(vectorizer.transform(new)))\n"
     "print(model.predict_proba(vectorizer.transform(new)).round(2))"),
    ("K-NN: scale first, low K vs high K (Week 11)", "megatelco",
     "from sklearn.model_selection import train_test_split\nfrom sklearn.preprocessing import StandardScaler\n"
     "from sklearn.neighbors import KNeighborsClassifier\n"
     "np.random.seed(3)\nX = np.random.normal(size=(300, 2)) * [1, 1000]\n"
     "y = ((X[:, 0] + X[:, 1] / 1000 + np.random.normal(scale=0.8, size=300)) > 0).astype(int)\n"
     "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)\n"
     "scaler = StandardScaler()\nX_train_s = scaler.fit_transform(X_train)\nX_test_s = scaler.transform(X_test)\n"
     "for k in [1, 5, 25, 101]:\n"
     "    knn = KNeighborsClassifier(n_neighbors=k).fit(X_train_s, y_train)\n"
     "    print(k, round(knn.score(X_train_s, y_train), 2), round(knn.score(X_test_s, y_test), 2))"),
    ("First-half recap: encode, bin, group (Labs 4-7)", "megatelco",
     "df['college'] = df['college'].astype('category')\n"
     "df['income_group'] = pd.cut(df['income'], bins=3, labels=['Low', 'Mid', 'High'])\n"
     "print(df['income_group'].value_counts())\n"
     "encoded = pd.get_dummies(df, columns=['operating_system'])\nprint(encoded.shape)\n"
     "df.groupby('college')['income'].mean()"),
]


# ---------------------------------------------------------------------------
# MIDTERM: topic names, cheat-sheet tab per skill, Code Lab / Playground examples
# ---------------------------------------------------------------------------
SHORT_TOPIC = {"W1": "Week 1", "W2": "Week 2", "W3": "Week 3", "W4": "Week 4", "W5": "Week 5", "W6": "Week 6",
               "W7": "Week 7", "PY": "pandas code"}
SKILL_TAB = {"pandas": "pandas", "missing": "pandas", "eda": "stats", "outliers": "stats", "models": "crisp",
             "business": "biz", "types": "data", "transform": "data", "ethics": "crisp"}
LAB_EXAMPLES = [
    ("Look at the data (Lab 2)", "megatelco", "df.head()\ndf.info()\ndf.describe()\ndf.isnull().sum()"),
    ("Find & fix missing values (Lab 6)", "megatelco",
     "print(df.isnull().sum().sum())\ndf['handset_price'] = df['handset_price'].fillna(df['handset_price'].median())\n"
     "df = df.dropna(subset=['income']).copy()\nprint(df.isnull().sum().sum())"),
    ("Outliers with the IQR (Lab 6)", "megatelco",
     "q1 = df['income'].quantile(0.25)\nq3 = df['income'].quantile(0.75)\niqr = q3 - q1\nlower = q1 - 1.5 * iqr\n"
     "upper = q3 + 1.5 * iqr\nprint(lower, upper)\ndf = df[(df['income'] >= lower) & (df['income'] <= upper)]\nprint(len(df))"),
    ("Group & compare (Lab 4)", "rent", "df.groupby('nhood')['price'].mean().sort_values(ascending=False).head(5)"),
    ("Types & categories (Labs 6/7)", "megatelco",
     "df['operating_system'] = df['operating_system'].astype('category')\n"
     "df['leave'] = df['leave'].map({'LEAVE': 1, 'STAY': 0})\ndf.dtypes"),
    ("Encode & bin (Lab 7)", "megatelco",
     "df['income_group'] = pd.qcut(df['income'], q=3, labels=['Low', 'Medium', 'High'])\n"
     "df_encoded = pd.get_dummies(df, columns=['operating_system'], prefix='os')\nprint(df_encoded.shape)\n"
     "df['income_group'].value_counts()"),
    ("A chart (Lab 5)", "spotifool", "plt.hist(df['downloads'], bins=10)\nplt.title('Downloads')\nplt.show()"),
    ("Validation checks (Week 6)", "fintrust",
     "print(df['Loan_ID'].duplicated().sum())\nprint((df['LoanAmount'] < 0).sum())\ndf[df['LoanAmount'] < 0]"),
]


TRAPS.update(FTRAPS)
FFLASH_KEYS = {_t: (_flash_keys(_t)[0], FFLASH_EXTRA.get(_t, [])) for _t, _ in FFLASH}

# ===========================================================================
# THE TWO EXAMS
# use_exam() points the whole app at ONE of them. Nothing is shared between the Midterm and the Final except the
# engine (Code Lab, sandbox, window code) and the embedded datasets: questions, short answers, flashcards, skills,
# cheat sheets, examples and saved flashcard progress are all separate.
# ===========================================================================
_EXAM_GLOBALS = ("BANK", "TOPICS", "SHORT_TOPIC", "ESSAYS", "FLASHCARDS", "FLASH_KEYS", "SKILLS", "SKILL_SHORT",
                 "SKILL_TAB", "CHEAT_TABS", "PROF_QUESTIONS", "LAB_EXAMPLES")
EXAMS = {
    "midterm": dict(
        key="midterm", name="Midterm", tile="B1",
        title="IS 4487  -  Business Analytics Midterm Trainer",
        window="IS 4487 - Business Analytics Midterm Trainer",
        covers="Weeks 1-7: CRISP-DM, business understanding, data types, EDA, data preparation, pandas",
        intro="Practice the midterm, drill any week, and step through pandas code in the Code Lab (F2). "
              "Cheat sheets with live results and calculators are on F3.",
        rule=None,
        opt_review="Practice Midterm: add the 5 review-page samples",
        opt_order="Practice Midterm: keep the Canvas order",
        opt_n="Exam simulation questions:",
        practice_group="Practice Midterm", review_group="Review Page", case_group="Business Cases",
        practice_essay=("E1", "PM22"), extra_case_sets=(),
        tile_practice="Practice Midterm\n{a} Canvas questions + {b} samples",
        tile_prof="Professor's Questions Only\n{a} + 1 essay: Canvas exam and review page, shuffled",
        tile_concepts="Concept Drills\n{a} questions, pick Weeks 1-7",
        tile_code="Code Reading\n{a} pandas questions",
        tile_cases="Business Cases\n{a} case questions",
        tile_exam="EXAM SIMULATION\n40 questions + 2 essays, 60-minute clock",
        tile_play="Playground\nyour own pandas code, step by step",
        tile_essays="Short Essays\n{a} prompts with model answers",
        tile_cheat="Cheat Sheets\npandas, formulas, calculators",
        concepts_hint="Tick the weeks you want to drill.",
        exam_n=40, minutes=60,
        essay_word="Short essay", essay_plural="Short Essays", essay_limit=100,
        essay_hint="Write 100 words or less. The checker looks for key points (by keyword), so use the course vocabulary.",
        essay_over="   (over the 100-word limit!)", essay_another="Another essay",
        essay_menu_hint="Double-click an essay prompt to practice it (100 words or less).",
        essay_button="Practice the selected essay",
        cards_key="_known_cards",
        who="Who wrote what: only {n} questions plus the Q21 essay are your professor's (the Canvas practice "
            "exam PM1-PM22 and the review-page samples RP1-RP5). They carry a purple PROFESSOR'S QUESTION tag. Everything "
            "else carries a grey PRACTICE QUESTION tag: it was written to match his style, but it is not an "
            "actual exam question. Canvas never showed the answer key, so the keys for the professor's questions were "
            "worked out from the readings and labs (the notes say so).",
        lab_hint="Double-click a question to run its code one line at a time on the real lab data. "
                 "Each step shows exactly which rows, columns, types and missing values changed.",
        play_hint="Type or paste pandas code, choose which dataset is loaded as df, then step through it. "
                  "pd, np, plt and sns are already imported.",
        cheat_title="Cheat sheets  -  pandas, stats formulas, CRISP-DM, data prep, business understanding",
        cheat_intro="Every result under the pandas toolkit was computed by pandas just now on the Megatelco sample, "
                    "so it can't be wrong. Use the Try-it box at the bottom to test your own expression.",
        cheat_try="df['income'].median()",
        BANK=BANK, TOPICS=TOPICS, SHORT_TOPIC=SHORT_TOPIC, ESSAYS=ESSAYS, FLASHCARDS=FLASHCARDS,
        FLASH_KEYS=FLASH_KEYS, SKILLS=SKILLS, SKILL_SHORT=SKILL_SHORT, SKILL_TAB=SKILL_TAB, CHEAT_TABS=CHEAT_TABS,
        PROF_QUESTIONS=PROF_QUESTIONS, LAB_EXAMPLES=LAB_EXAMPLES),
    "final": dict(
        key="final", name="Final", tile="B4",
        title="IS 4487  -  Business Analytics Final Exam Trainer",
        window="IS 4487 - Business Analytics Final Exam Trainer",
        covers="Weeks 9-14: clustering, classification, regression, Naive Bayes / SVM / neural networks, text analytics "
               "and LLMs, plus a high-level review of the first half",
        intro="Practice for the final: your professor's practice final, drills on every topic from the Week 15 review "
              "page, case-study sets, 'which code works?' questions and 2-3 sentence short answers. The Code Lab (F2) "
              "steps through real scikit-learn code; cheat sheets and calculators are on F3.",
        rule="Exam rule: the real final allows ONE sheet of HANDWRITTEN notes (no printed sheets, no screens). Use the "
             "cheat sheets here to study and to decide what to write on your own sheet.",
        opt_review="Practice Final: add the review-page sample question",
        opt_order="Practice Final: keep the Canvas order",
        opt_n="Exam simulation size (incl. 4 short answers):",
        practice_group="Practice Final", review_group="Final Review Page", case_group="Case Studies",
        practice_essay=("FE1", "FP12"), extra_case_sets=(("FP12", "FP13", "FP14", "FP15"),),
        tile_practice="Practice Final\n{a} Canvas questions + {b} review-page sample",
        tile_prof="Professor's Questions Only\n{a} + 1 short answer: practice final and review page, shuffled",
        tile_concepts="Concept Drills\n{a} questions, pick the topics",
        tile_code="Code Questions\n{a} 'which code works?' and code-reading questions",
        tile_cases="Case Studies\n{a} questions in sets of 4, like the exam's case questions",
        tile_exam="EXAM SIMULATION\n35 items shaped like the final: 8 case-study questions, 4 short answers, 70-minute clock",
        tile_play="Playground\nyour own pandas / scikit-learn code, step by step",
        tile_essays="Short Answers\n{a} prompts (2-3 sentences) with model answers",
        tile_cheat="Cheat Sheets\nmodels, metrics, formulas, calculators",
        concepts_hint="Tick the topics you want to drill.",
        exam_n=35, minutes=70,
        essay_word="Short answer", essay_plural="Short Answers", essay_limit=80,
        essay_hint="Answer in 2-3 sentences, like the 4 open-ended questions on the final. The checker looks for key "
                   "points (by keyword), so use the course vocabulary.",
        essay_over="   (long for a 2-3 sentence answer)", essay_another="Another short answer",
        essay_menu_hint="Double-click a prompt to practice it (2-3 sentences each).",
        essay_button="Practice the selected question",
        cards_key="_known_cards_final",
        who="Who wrote what: only {n} questions plus one short answer are your professor's (the Canvas practice final "
            "FP1-FP15, where Q11 is the short answer FE1, and the sample question on the Week 15 review page, FR1). They "
            "carry a purple PROFESSOR'S QUESTION tag. Everything else carries a grey PRACTICE QUESTION tag: it was written "
            "from the review page's topic list and the Week 9-14 demos, labs and assignments, trying to match his "
            "style, but it is not an actual exam question. Canvas never showed an answer key, so the keys for the "
            "professor's questions were worked out from the course material (the notes say so).",
        lab_hint="Double-click a question to run its code one line at a time. Each step shows exactly what changed: "
                 "new variables, rows, columns, printed output and charts.",
        play_hint="Type or paste pandas / scikit-learn code, then step through it. pd, np, plt and sns are already "
                  "imported; df is the dataset chosen on the left.",
        cheat_title="Cheat sheets  -  models, building & tuning, metrics, clustering, regression, text analytics, code",
        cheat_intro="Study sheets for the final. The results on the 'code patterns' tab were computed by pandas "
                    "just now on the Megatelco sample. Reminder: the real exam allows one sheet of HANDWRITTEN notes, "
                    "so use these to decide what goes on yours.",
        cheat_try="df.groupby('college')['income'].mean()",
        BANK=FBANK, TOPICS=FTOPICS, SHORT_TOPIC=FSHORT_TOPIC, ESSAYS=FESSAYS, FLASHCARDS=FFLASH,
        FLASH_KEYS=FFLASH_KEYS, SKILLS=FSKILLS, SKILL_SHORT=FSKILL_SHORT, SKILL_TAB=FSKILL_TAB, CHEAT_TABS=FCHEAT_TABS,
        PROF_QUESTIONS=[_q for _q in FBANK if origin_of(_q) == "prof"], LAB_EXAMPLES=FLAB_EXAMPLES),
}
EXAM = EXAMS["midterm"]


def use_exam(key):
    """Point the whole app at one exam's material (see EXAMS). The Midterm and the Final never mix."""
    cfg = EXAMS[key]
    g = globals()
    for name in _EXAM_GLOBALS:
        g[name] = cfg[name]
    g["EXAM"] = cfg
    return cfg



# ===========================================================================
# GUI (tkinter ships with Python)
# ===========================================================================
try:
    import tkinter as tk
    from tkinter import font as tkfont
    from tkinter import messagebox, ttk
    HAVE_TK = True
except Exception:  # ImportError, or a broken Tcl install
    HAVE_TK = False

if HAVE_TK:
    # palette
    # Every value inside one palette must be unique: switching themes remaps old colors to new ones.
    LIGHT = dict(
        BG="#f4f5f7", CARD="#ffffff", LINE="#d0d5dd", TEXT="#101828", MUTED="#667085", HEAD="#1e3a8a",
        ACCENT="#2563eb", ACCENT_DK="#1d4ed8", GOOD="#15803d", GOOD_BG="#dcfce7", BAD="#b91c1c",
        BAD_BG="#fee2e2", SEL_BG="#dbeafe", CUR_BG="#fff3b0", CHG_BG="#e6f4ea",
        SYN_KW="#008000", SYN_KWOP="#aa22ff", SYN_BUILTIN="#2e8b2e", SYN_STR="#ba2121",
        SYN_NUM="#2255dd", SYN_COMMENT="#408080", SYN_DEF="#0000ff",
        B1="#2f6fed", B2="#0d9488", B3="#ea7a12", B4="#7c3aed", B5="#16a34a", B6="#db2777",
    )
    DARK = dict(
        BG="#0d1117", CARD="#161b22", LINE="#30363d", TEXT="#e6edf3", MUTED="#8b949e", HEAD="#79b8ff",
        ACCENT="#388bfd", ACCENT_DK="#1f6feb", GOOD="#3fb950", GOOD_BG="#14301f", BAD="#f85149",
        BAD_BG="#3d1418", SEL_BG="#1c3358", CUR_BG="#4a4210", CHG_BG="#173824",
        SYN_KW="#7ee787", SYN_KWOP="#d2a8ff", SYN_BUILTIN="#56d364", SYN_STR="#ffa198",
        SYN_NUM="#79c0ff", SYN_COMMENT="#7d8590", SYN_DEF="#a5d6ff",
        B1="#2d6cdf", B2="#14a39a", B3="#d9730d", B4="#8957e5", B5="#2ea043", B6="#d12f7d",
    )
    PALETTES = {"light": LIGHT, "dark": DARK}
    CURRENT = {"name": "light"}


    def apply_palette(name):
        CURRENT["name"] = name
        globals().update(PALETTES[name])  # BG, CARD, TEXT, ... become module-level names


    def system_theme():
        """'dark' if Windows is set to dark app mode, else 'light'."""
        try:
            import winreg
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER,
                                r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize") as k:
                return "light" if winreg.QueryValueEx(k, "AppsUseLightTheme")[0] else "dark"
        except Exception:
            return "light"


    apply_palette("light")
    F = {}  # shared fonts (resizing them resizes the whole app)
    APP = {"root": None, "listeners": []}


    def make_fonts(root):
        fam, mono = "Segoe UI", "Consolas"
        F["ui"] = tkfont.Font(root=root, family=fam, size=11)
        F["bold"] = tkfont.Font(root=root, family=fam, size=11, weight="bold")
        F["h1"] = tkfont.Font(root=root, family=fam, size=20, weight="bold")
        F["h2"] = tkfont.Font(root=root, family=fam, size=13, weight="bold")
        F["code"] = tkfont.Font(root=root, family=mono, size=12)
        F["codeb"] = tkfont.Font(root=root, family=mono, size=12, weight="bold")
        F["codei"] = tkfont.Font(root=root, family=mono, size=12, slant="italic")


    def shade(color, factor):
        h = color.lstrip("#")
        rgb = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
        return "#%02x%02x%02x" % tuple(max(0, min(255, int(c * factor))) for c in rgb)


    def row_height():
        return F["ui"].metrics("linespace") + 10


    def scale_trees(widget, ratio):
        """Keep table columns proportional when the text size changes."""
        if isinstance(widget, ttk.Treeview):
            for col in widget["columns"]:
                c = widget.column(col)
                widget.column(col, width=int(c["width"] * ratio), minwidth=int(c["minwidth"] * ratio))
        for child in widget.winfo_children():
            scale_trees(child, ratio)


    def resize_fonts(delta):
        old = abs(F["ui"].cget("size"))
        for f in F.values():
            f.configure(size=max(8, min(26, abs(f.cget("size")) + delta)))
        new = abs(F["ui"].cget("size"))
        root = APP["root"]
        if root is not None and new != old:
            ttk.Style(root).configure("Treeview", rowheight=row_height())  # taller rows for bigger text
            scale_trees(root, new / old)
        for fn in list(APP["listeners"]):
            fn()


    def make_tile(parent, title, subtitle, color_key, command):
        """A big colored button whose text WRAPS instead of being cut off at large text sizes."""
        col = globals()[color_key]
        tile = tk.Frame(parent, bg=col, cursor="hand2", padx=16, pady=12)
        top = tk.Label(tile, text=title, font=F["h2"], bg=col, fg="#fefefe", anchor="w", justify="left")
        sub = tk.Label(tile, text=subtitle, font=F["bold"], bg=col, fg="#fefefe", anchor="w", justify="left")
        top.pack(fill="x")
        sub.pack(fill="x")
        parts = (tile, top, sub)

        def paint(factor):
            c = globals()[color_key]
            c = c if factor == 1 else shade(c, factor)
            for w in parts:
                w.configure(bg=c)
        hover = lambda: 0.88 if CURRENT["name"] == "light" else 1.2  # noqa: E731
        for w in parts:
            w.bind("<Button-1>", lambda e: command())
            w.bind("<Enter>", lambda e: paint(hover()))
            w.bind("<Leave>", lambda e: paint(1))
        tile.bind("<Configure>", lambda e: (top.configure(wraplength=max(120, e.width - 40)),
                                            sub.configure(wraplength=max(120, e.width - 40))))
        return tile


    def make_chip(parent, item):
        """Small colored tag: purple = your professor's question, grey = practice question."""
        prof = origin_of(item) == "prof"
        return tk.Label(parent, text=origin_chip(item), font=F["bold"], bg=B4 if prof else LINE,
                        fg="#fefefe" if prof else TEXT, padx=8, pady=2)


    def style_app(root):
        st = ttk.Style(root)
        st.theme_use("clam")
        root.configure(bg=BG)
        root.option_add("*TCombobox*Listbox.background", CARD)
        root.option_add("*TCombobox*Listbox.foreground", TEXT)
        st.configure(".", background=BG, foreground=TEXT, font=F["ui"], bordercolor=LINE,
                     lightcolor=BG, darkcolor=BG, troughcolor=LINE, focuscolor=BG)
        st.configure("TFrame", background=BG)
        st.configure("Card.TFrame", background=CARD)
        st.configure("TLabel", background=BG, foreground=TEXT, font=F["ui"])
        st.configure("TButton", background=CARD, foreground=TEXT, font=F["ui"], padding=(12, 6),
                     bordercolor=LINE, lightcolor=CARD, darkcolor=CARD)
        st.map("TButton", background=[("active", SEL_BG), ("disabled", BG)], foreground=[("disabled", MUTED)])
        st.configure("Accent.TButton", background=ACCENT, foreground="#ffffff", font=F["bold"],
                     padding=(14, 8), bordercolor=ACCENT_DK, lightcolor=ACCENT, darkcolor=ACCENT)
        st.map("Accent.TButton", background=[("active", ACCENT_DK), ("disabled", MUTED)],
               foreground=[("disabled", "#ffffff")])
        st.configure("Treeview", font=F["ui"], rowheight=row_height(), background=CARD, fieldbackground=CARD,
                     foreground=TEXT, bordercolor=LINE)
        st.map("Treeview", background=[("selected", ACCENT)], foreground=[("selected", "#ffffff")])
        st.configure("Treeview.Heading", font=F["bold"], background=LINE, foreground=TEXT, relief="flat")
        st.map("Treeview.Heading", background=[("active", SEL_BG)])
        st.configure("TLabelframe", background=BG, bordercolor=LINE)
        st.configure("TLabelframe.Label", background=BG, font=F["bold"], foreground=MUTED)
        for name in ("TEntry", "TSpinbox", "TCombobox"):
            st.configure(name, fieldbackground=CARD, foreground=TEXT, insertcolor=TEXT, bordercolor=LINE,
                         arrowcolor=TEXT, background=CARD)
        st.map("TCombobox", fieldbackground=[("readonly", CARD)], foreground=[("readonly", TEXT)])
        st.configure("TCheckbutton", background=BG, foreground=TEXT, indicatorbackground=CARD, indicatorforeground=TEXT,
                     bordercolor=MUTED, indicatormargin=(0, 0, 8, 0), indicatorsize=18)
        st.map("TCheckbutton", background=[("active", BG)],
               indicatorbackground=[("selected", ACCENT), ("!selected", CARD)])
        st.configure("TScrollbar", background=LINE, troughcolor=BG, bordercolor=BG, arrowcolor=TEXT)
        st.map("TScrollbar", background=[("active", MUTED)])
        st.configure("TScale", background=ACCENT, troughcolor=LINE)
        st.configure("TSeparator", background=LINE)
        st.configure("TPanedwindow", background=BG)
        st.configure("Sash", background=LINE)
        st.configure("TNotebook", background=BG, bordercolor=LINE)
        st.configure("TNotebook.Tab", background=BG, foreground=MUTED, padding=(14, 6), font=F["bold"])
        st.map("TNotebook.Tab", background=[("selected", CARD)], foreground=[("selected", TEXT)])


    # --- coloring code (tokenize-based) -------------------------------------------------------------
    BUILTIN_NAMES = {n for n in dir(builtins) if n[0].islower() and not keyword.iskeyword(n)}
    WORD_OPS = {"and", "or", "not", "in", "is"}
    STRING_TOKENS = {"STRING", "FSTRING_START", "FSTRING_MIDDLE", "FSTRING_END"}
    SYNTAX_TAGS = ("kw", "kwop", "builtin", "string", "number", "comment", "defname", "gutter")
    PANDAS_NAMES = {"pd", "np", "plt", "sns", "df"}


    def code_tags(txt):
        txt.tag_configure("kw", foreground=SYN_KW, font=F["codeb"])
        txt.tag_configure("kwop", foreground=SYN_KWOP, font=F["codeb"])
        txt.tag_configure("builtin", foreground=SYN_BUILTIN)
        txt.tag_configure("string", foreground=SYN_STR)
        txt.tag_configure("number", foreground=SYN_NUM)
        txt.tag_configure("comment", foreground=SYN_COMMENT, font=F["codei"])
        txt.tag_configure("defname", foreground=SYN_DEF, font=F["codeb"])
        txt.tag_configure("gutter", foreground=MUTED)
        txt.tag_configure("cur", background=CUR_BG)


    def highlight(txt, src, offset=0):
        """Color the code in `txt`. Line n of src is row n; `offset` = characters before the code on each row."""
        for tag in SYNTAX_TAGS:
            txt.tag_remove(tag, "1.0", "end")
        if offset:
            for row in range(1, src.count("\n") + 2):
                txt.tag_add("gutter", f"{row}.0", f"{row}.{offset}")
        tokens = []
        try:
            for tok in tokenize.generate_tokens(io.StringIO(src).readline):
                tokens.append(tok)
        except (tokenize.TokenError, SyntaxError):
            pass
        prev = ""
        for tok in tokens:
            text, (srow, scol), (erow, ecol) = tok.string, tok.start, tok.end
            kind = tokenize.tok_name.get(tok.type, "")
            tag = None
            if kind == "NAME":
                if prev in ("def", "class"):
                    tag = "defname"
                elif text in WORD_OPS:
                    tag = "kwop"
                elif keyword.iskeyword(text):
                    tag = "kw"
                elif text in BUILTIN_NAMES:
                    tag = "builtin"
                elif text in PANDAS_NAMES:
                    tag = "defname"
                prev = text
            else:
                if kind not in ("NL", "NEWLINE", "INDENT", "DEDENT", "COMMENT"):
                    prev = ""
                if kind == "NUMBER":
                    tag = "number"
                elif kind in STRING_TOKENS:
                    tag = "string"
                elif kind == "COMMENT":
                    tag = "comment"
            if not tag:
                continue
            for row in range(srow, erow + 1):
                a = (scol if row == srow else 0) + offset
                if row == erow:
                    txt.tag_add(tag, f"{row}.{a}", f"{row}.{ecol + offset}")
                else:
                    txt.tag_add(tag, f"{row}.{a}", f"{row}.end")


    # --- switching theme ---------------------------------------------------------------------------
    COLOR_OPTIONS = ("bg", "fg", "background", "foreground", "highlightbackground", "highlightcolor",
                     "insertbackground", "selectbackground", "selectforeground", "activebackground",
                     "activeforeground", "troughcolor", "disabledforeground")


    def recolor(widget, mapping):
        try:
            keys = widget.keys()
        except Exception:
            keys = []
        for opt in COLOR_OPTIONS:
            if opt in keys:
                try:
                    cur = str(widget.cget(opt)).lower()
                    if cur in mapping:
                        widget.configure(**{opt: mapping[cur]})
                except tk.TclError:
                    pass
        if isinstance(widget, tk.Text):
            for tag in widget.tag_names():
                for opt in ("background", "foreground"):
                    try:
                        cur = str(widget.tag_cget(tag, opt)).lower()
                        if cur in mapping:
                            widget.tag_configure(tag, **{opt: mapping[cur]})
                    except tk.TclError:
                        pass
        if isinstance(widget, ttk.Treeview):
            for tag in ("chg", "bar"):
                try:
                    cur = str(widget.tag_configure(tag, "background")).lower()
                    if cur in mapping:
                        widget.tag_configure(tag, background=mapping[cur])
                except tk.TclError:
                    pass
        if getattr(widget, "_theme_btn", False):
            widget.configure(text=theme_button_text())
        for child in widget.winfo_children():
            recolor(child, mapping)


    def open_size(win, w, h, min_w, min_h):
        """Open a window at a size that fits its text. The design sizes are for a 96-dpi screen; on a high-resolution
        display the fonts are bigger, so the window is scaled up to match, never larger than the screen."""
        try:
            scale = max(1.0, win.winfo_fpixels("1i") / 96.0)
            sw, sh = win.winfo_screenwidth(), win.winfo_screenheight()
            w, h = min(int(w * scale), sw - 80), min(int(h * scale), sh - int(120 * scale))
            x, y = max(0, (sw - w) // 2), max(0, (sh - h) // 2 - int(20 * scale))
            win.geometry(f"{w}x{h}+{x}+{y}")
            win.minsize(min(int(min_w * scale), w), min(int(min_h * scale), h))
        except Exception:
            win.geometry(f"{w}x{h}")
            win.minsize(min_w, min_h)


    def dpi(n):
        """A pixel length from the 96-dpi design, scaled for this screen (fonts grow with the screen, pixels do not)."""
        try:
            return int(n * max(1.0, APP["root"].winfo_fpixels("1i") / 96.0))
        except Exception:
            return n


    def theme_button_text():
        return "Light mode" if CURRENT["name"] == "dark" else "Dark mode"


    def set_theme(root, name):
        old, new = PALETTES[CURRENT["name"]], PALETTES[name]
        mapping = {old[k].lower(): new[k] for k in old}
        apply_palette(name)
        style_app(root)
        recolor(root, mapping)


    # --- small widget helpers ----------------------------------------------------------------------
    def ro_text(parent, height, font=None, bg=None, **kw):
        """Read-only Text widget with a scrollbar."""
        box = ttk.Frame(parent)
        kw.setdefault("wrap", "word")
        txt = tk.Text(box, height=height, font=font or F["ui"], bg=bg or CARD, fg=TEXT, insertbackground=TEXT,
                      relief="solid", bd=1, highlightthickness=0, padx=8, pady=6, **kw)
        sb = ttk.Scrollbar(box, command=txt.yview)
        txt.configure(yscrollcommand=sb.set, state="disabled")
        sb.pack(side="right", fill="y")
        txt.pack(side="left", fill="both", expand=True)
        return box, txt


    def set_text(txt, content, tag=None):
        txt.configure(state="normal")
        txt.delete("1.0", "end")
        txt.insert("end", content, tag or ())
        txt.configure(state="disabled")


    def make_grid(parent, height=8, hscroll=True):
        """A table: Treeview with scrollbars. -> (frame, tree)."""
        box = ttk.Frame(parent)
        tree = ttk.Treeview(box, show="headings", height=height)
        vs = ttk.Scrollbar(box, command=tree.yview)
        tree.configure(yscrollcommand=vs.set)
        if hscroll:
            hs = ttk.Scrollbar(box, orient="horizontal", command=tree.xview)
            tree.configure(xscrollcommand=hs.set)
            hs.pack(side="bottom", fill="x")
        vs.pack(side="right", fill="y")
        tree.pack(side="left", fill="both", expand=True)
        tree.tag_configure("chg", background=CHG_BG)
        return box, tree


    def fill_plain_grid(tree, cols, rows):
        tree.delete(*tree.get_children())
        ids = [f"c{i}" for i in range(len(cols))]
        tree.configure(columns=ids)
        cw = F["bold"].measure("0")
        for i, name in enumerate(cols):
            width = max([len(str(name)) + 2] + [len(str(r[i])) for r in rows[:40]])
            tree.heading(ids[i], text=name, anchor="w")
            tree.column(ids[i], width=max(cw * 7, min(cw * 26, cw * width + 16)), minwidth=cw * 4, anchor="w", stretch=False)
        for r in rows:
            tree.insert("", "end", values=list(r))


    def dataset_table(name):
        rows = list(csv.reader(io.StringIO(DATA[name])))
        return rows[0], rows[1:]


    def fill_df_grid(tree, df, before=None, max_rows=25):
        """Show a DataFrame. Rows with changed cells are tinted; new columns get a star."""
        tree.delete(*tree.get_children())
        cols = list(df.columns)
        ids = ["idx"] + [f"c{i}" for i in range(len(cols))]
        tree.configure(columns=ids)
        new_cols = set(cols) - set(before.columns) if before is not None else set()
        cw = F["bold"].measure("0")
        tree.heading("idx", text="", anchor="w")
        tree.column("idx", width=cw * 5, minwidth=cw * 3, anchor="w", stretch=False)
        head = df.head(max_rows)
        for i, name in enumerate(cols):
            label = ("* " if name in new_cols else "") + str(name)
            width = max([len(label) + 2] + [len(_v(x)) for x in head[name].tolist()])
            tree.heading(ids[i + 1], text=label, anchor="w")
            tree.column(ids[i + 1], width=max(cw * 7, min(cw * 24, cw * width + 14)), minwidth=cw * 4, anchor="w", stretch=False)
        changed = set()
        if before is not None:
            try:
                shared = [c for c in cols if c in before.columns]
                common = [i for i in head.index if i in before.index]
                for c in shared:
                    ch = _changed_cells(before.loc[common, c], head.loc[common, c])
                    changed |= set(ch[ch].index)
                changed |= {i for i in head.index if i not in before.index}
            except Exception:
                changed = set()
        for idx, row in head.iterrows():
            tree.insert("", "end", values=[idx] + [_v(x) for x in row.tolist()],
                        tags=("chg",) if idx in changed else ())
        return len(df), len(cols)


    def fill_info_grid(tree, df, before=None):
        tree.delete(*tree.get_children())
        cols = ("name", "dtype", "nonnull", "missing", "unique")
        tree.configure(columns=cols)
        cw = F["bold"].measure("0")
        for c, txt, w in (("name", "Column", 22), ("dtype", "Type", 12), ("nonnull", "Non-null", 10),
                          ("missing", "Missing", 9), ("unique", "Unique", 9)):
            tree.heading(c, text=txt, anchor="w")
            tree.column(c, width=cw * w, minwidth=cw * 5, anchor="w", stretch=(c == "name"))
        prev = {r[0]: r for r in frame_info(before)} if before is not None else {}
        for row in frame_info(df):
            changed = before is not None and prev.get(row[0], None) != row
            tree.insert("", "end", values=row, tags=("chg",) if changed else ())


    class ScrollFrame(ttk.Frame):
        """A vertically scrollable area. Put content in .body"""

        def __init__(self, parent):
            super().__init__(parent)
            self.canvas = tk.Canvas(self, bg=BG, highlightthickness=0)
            self.sb = ttk.Scrollbar(self, command=self.canvas.yview)
            self.canvas.configure(yscrollcommand=self.sb.set)
            self.sb.pack(side="right", fill="y")
            self.canvas.pack(side="left", fill="both", expand=True)
            self.body = ttk.Frame(self.canvas, padding=(24, 12))
            self.win = self.canvas.create_window((0, 0), window=self.body, anchor="nw")
            self.body.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
            self.canvas.bind("<Configure>", lambda e: self.canvas.itemconfigure(self.win, width=e.width))

        def scroll(self, units):
            if self.body.winfo_reqheight() > self.canvas.winfo_height():
                self.canvas.yview_scroll(units, "units")


    def parse_floats(raw):
        out = []
        for piece in re.split(r"[,\s;]+", raw.strip()):
            if piece:
                out.append(float(piece))
        return out


    def fmt_num(x):
        if isinstance(x, float):
            return f"{x:,.4f}".rstrip("0").rstrip(".")
        return str(x)


    def png_to_photo(png, max_w=640):
        img = tk.PhotoImage(data=base64.b64encode(png).decode("ascii"))
        if img.width() > max_w:
            img = img.subsample(-(-img.width() // max_w))
        return img



    # ===========================================================================
    # CODE LAB (the dev mode of this tool)
    # ===========================================================================
    class CodeLab(tk.Toplevel):
        def __init__(self, app, code_text, data=None, setup=None, heading="Code Lab", q=None, tag="lab"):
            super().__init__(app.root)
            self.app, self.code_text, self.data, self.setup, self.q, self.tag = app, code_text, data, setup, q, tag
            self.k = 0
            self.steps, self.error = [], None
            self.cum = []
            self.revealed = set()
            self._scale_lock = False
            self.playing = False
            self._photo = None
            self.predict = tk.BooleanVar(value=False)
            self.title("Code Lab  -  " + heading)
            open_size(self, 1400, 900, 1040, 700)
            self.configure(bg=BG)
            self._build(heading)
            for key, fn in (("<Right>", self.next), ("<space>", self.next), ("<Return>", self.next),
                            ("<Left>", self.prev), ("<BackSpace>", self.prev)):
                self.bind(key, lambda e, fn=fn: self._key(fn))
            self.bind("<Home>", lambda e: self._key(lambda: self.go(0)))
            self.bind("<End>", lambda e: self._key(lambda: self.go(len(self.steps) - 1)))
            self.bind("<Escape>", lambda e: self.destroy())
            self.bind("<F3>", lambda e: self.app.open_cheat(self.app.cheat_tab_for(self.q)))
            self.bind("<Control-equal>", lambda e: resize_fonts(1))
            self.bind("<Control-minus>", lambda e: resize_fonts(-1))
            self.predict.trace_add("write", self._on_predict)
            self.update_idletasks()
            self.rerun()
            self.lift()
            self.focus_force()

        # --- layout ------------------------------------------------------------
        def _build(self, heading):
            top = ttk.Frame(self, padding=(14, 10, 14, 4))
            top.pack(fill="x")
            ttk.Label(top, text=heading, font=F["h2"], foreground=HEAD, wraplength=dpi(720), justify="left").pack(side="left")
            self.app.theme_button(top).pack(side="right", padx=8)
            ttk.Button(top, text="A+", width=3, command=lambda: resize_fonts(1)).pack(side="right", padx=2)
            ttk.Button(top, text="A-", width=3, command=lambda: resize_fonts(-1)).pack(side="right", padx=2)
            ttk.Button(top, text="Cheat sheets  (F3)", style="Accent.TButton",
                       command=lambda: self.app.open_cheat(self.app.cheat_tab_for(self.q))).pack(side="right", padx=8)
            if self.q:
                ttk.Button(top, text="Show answer", command=self.show_answer).pack(side="right", padx=2)
            if self.data:
                tk.Label(self, text=f"df = {DATASET_INFO.get(self.data, self.data)}", bg=BG, fg=MUTED, font=F["ui"],
                         anchor="w", justify="left", wraplength=dpi(1200)).pack(fill="x", padx=14)
            hint = ttk.Frame(self, padding=(14, 0, 14, 2))
            hint.pack(fill="x")
            ttk.Label(hint, text="Keys:  Right / Space = next    Left = back    F3 = cheat sheets    Esc = close",
                      foreground=MUTED).pack(side="left")
            ttk.Checkbutton(hint, text="Predict first  (hide what each line does until I click Reveal)",
                            variable=self.predict, takefocus=False).pack(side="right")

            bar = ttk.Frame(self, padding=(14, 8))
            bar.pack(side="bottom", fill="x")
            self.btn_first = ttk.Button(bar, text="|<", width=4, command=lambda: self.go(0))
            self.btn_prev = ttk.Button(bar, text="<  Back", command=self.prev)
            self.btn_next = ttk.Button(bar, text="Next step  >", style="Accent.TButton", command=self.next)
            self.btn_last = ttk.Button(bar, text=">|", width=4, command=lambda: self.go(len(self.steps) - 1))
            self.btn_play = ttk.Button(bar, text="Auto-play", command=self.toggle_play)
            for b in (self.btn_first, self.btn_prev, self.btn_next, self.btn_last, self.btn_play):
                b.pack(side="left", padx=3)
            self.scale = ttk.Scale(bar, from_=0, to=1, orient="horizontal", command=self._on_scale)
            self.scale.pack(side="left", fill="x", expand=True, padx=14)
            self.counter = ttk.Label(bar, text="", font=F["bold"])
            self.counter.pack(side="left")

            main = ttk.PanedWindow(self, orient="horizontal")
            main.pack(fill="both", expand=True, padx=14, pady=4)
            left = ttk.Frame(main)
            main.add(left, weight=2)
            ttk.Label(left, text="CODE", foreground=MUTED, font=F["bold"]).pack(anchor="w")
            box, self.code = ro_text(left, 8, font=F["code"], wrap="none")
            code_tags(self.code)
            box.pack(fill="both", expand=True)
            if self.setup:
                ttk.Label(left, text="ALREADY RAN BEFORE THIS CODE (setup)", foreground=MUTED, font=F["bold"]).pack(anchor="w", pady=(8, 0))
                sbox, self.setup_txt = ro_text(left, min(5, self.setup.count("\n") + 2), font=F["code"], wrap="none")
                code_tags(self.setup_txt)
                self.setup_txt.configure(state="normal")
                self.setup_txt.insert("1.0", self.setup)
                highlight(self.setup_txt, self.setup)
                self.setup_txt.configure(state="disabled")
                sbox.pack(fill="x")
            ttk.Label(left, text="OUTPUT SO FAR", foreground=MUTED, font=F["bold"]).pack(anchor="w", pady=(8, 0))
            obox, self.out = ro_text(left, 6, font=F["code"])
            self.out.tag_configure("err", foreground=BAD)
            obox.pack(fill="x")

            right = ttk.Frame(main)
            main.add(right, weight=3)
            self.title_lbl = tk.Label(right, text="", font=F["h2"], bg=BG, fg=TEXT, anchor="w", justify="left", wraplength=dpi(640))
            self.title_lbl.pack(fill="x", pady=(0, 4))
            right.bind("<Configure>", lambda e: self.title_lbl.configure(wraplength=max(300, e.width - 20)))
            ebox, self.explain = ro_text(right, 9)
            for name, kw in (("h", dict(font=F["bold"], spacing1=6)), ("code", dict(font=F["code"])),
                             ("ok", dict(foreground=GOOD, font=F["bold"])), ("bad", dict(foreground=BAD, font=F["bold"])),
                             ("dim", dict(foreground=MUTED))):
                self.explain.tag_configure(name, **kw)
            ebox.pack(fill="both", expand=True)

            self.nb = ttk.Notebook(right)
            self.nb.pack(fill="both", expand=True, pady=(8, 0))
            dpage = ttk.Frame(self.nb, padding=4)
            self.nb.add(dpage, text="Data")
            row = ttk.Frame(dpage)
            row.pack(fill="x", pady=(0, 4))
            ttk.Label(row, text="Showing:").pack(side="left")
            self.frame_pick = ttk.Combobox(row, state="readonly", width=18, values=[])
            self.frame_pick.pack(side="left", padx=6)
            self.frame_pick.bind("<<ComboboxSelected>>", lambda e: self.render())
            self.data_note = ttk.Label(row, text="", foreground=MUTED)
            self.data_note.pack(side="left", padx=8)
            gbox, self.data_grid = make_grid(dpage, height=7)
            gbox.pack(fill="both", expand=True)
            ipage = ttk.Frame(self.nb, padding=4)
            self.nb.add(ipage, text="Columns (types & missing)")
            ibox, self.info_grid = make_grid(ipage, height=7)
            ibox.pack(fill="both", expand=True)
            vpage = ttk.Frame(self.nb, padding=4)
            self.nb.add(vpage, text="Variables")
            vbox, self.var_grid = make_grid(vpage, height=7)
            vbox.pack(fill="both", expand=True)
            cpage = ttk.Frame(self.nb, padding=4)
            self.nb.add(cpage, text="Chart")
            self.chart_cap = ttk.Label(cpage, text="", foreground=MUTED, wraplength=dpi(640))
            self.chart_cap.pack(anchor="w")
            self.chart_lbl = tk.Label(cpage, bg=BG, text="(no chart on this step)", fg=MUTED, font=F["ui"])
            self.chart_lbl.pack(fill="both", expand=True)

        # --- running -----------------------------------------------------------
        def rerun(self):
            self.playing = False
            self.revealed = set()
            self.btn_play.configure(text="Auto-play")
            self.steps, _, err = run_steps(self.code_text, self.data, self.setup, self.tag)
            self.error = err
            self.cum, acc = [], ""
            for s in self.steps:
                if s["printed"].strip():
                    acc += s["printed"]
                if s["result"] is not None:
                    acc += s["result"] + "\n"
                self.cum.append(acc)
            self.code.configure(state="normal")
            self.code.delete("1.0", "end")
            for n, line in enumerate(self.code_text.split("\n"), 1):
                self.code.insert("end", f"{n:>3} | {line}\n")
            highlight(self.code, self.code_text, 6)
            self.code.configure(state="disabled")
            n = len(self.steps)
            self.scale.configure(to=max(1, n - 1))
            self.k = 0
            if n == 0:
                self.title_lbl.configure(text="Nothing to run", fg=BAD if err else MUTED)
                set_text(self.explain, err or "There is no code to run.", "bad" if err else "dim")
                self.counter.configure(text="0 / 0")
            else:
                self.render()

        # --- navigation --------------------------------------------------------
        def _key(self, fn):
            if isinstance(self.focus_get(), (tk.Entry, ttk.Entry, ttk.Combobox)):
                return
            fn()

        def _on_predict(self, *_):
            self.focus_set()
            if self.steps:
                self.render()

        def go(self, k):
            if not self.steps:
                return
            self.k = max(0, min(len(self.steps) - 1, k))
            self.render()

        def next(self):
            if not self.steps:
                return
            if self.predict.get() and self.k not in self.revealed:
                self.revealed.add(self.k)
                self.render()
            elif self.k < len(self.steps) - 1:
                self.go(self.k + 1)
            else:
                self.playing = False
                self.btn_play.configure(text="Auto-play")

        def prev(self):
            self.go(self.k - 1)

        def _on_scale(self, v):
            if not self._scale_lock and self.steps:
                self.go(int(round(float(v))))

        def toggle_play(self):
            self.playing = not self.playing
            self.btn_play.configure(text="Pause" if self.playing else "Auto-play")
            if self.playing:
                if self.k >= len(self.steps) - 1:
                    self.go(0)
                self._tick()

        def _tick(self):
            if self.playing and self.winfo_exists():
                self.next()
                if self.playing:
                    self.after(1600 if self.predict.get() else 1100, self._tick)

        # --- drawing -----------------------------------------------------------
        def render(self):
            s, k, n = self.steps[self.k], self.k, len(self.steps)
            predicting = self.predict.get() and k not in self.revealed
            self._scale_lock = True
            self.scale.set(k)
            self._scale_lock = False
            self.counter.configure(text=f"Step {k + 1} / {n}")
            self.btn_next.configure(text="Reveal  >" if predicting else "Next step  >")
            self.btn_prev.state(["!disabled"] if k > 0 else ["disabled"])
            self.btn_first.state(["!disabled"] if k > 0 else ["disabled"])
            self.btn_next.state(["!disabled"] if (k < n - 1 or predicting) else ["disabled"])
            self.btn_last.state(["!disabled"] if k < n - 1 else ["disabled"])

            a, b = s["lines"]
            self.code.configure(state="normal")
            self.code.tag_remove("cur", "1.0", "end")
            self.code.tag_add("cur", f"{a}.0", f"{b}.0 lineend+1c")
            self.code.configure(state="disabled")
            self.code.see(f"{a}.0")

            where = f"line {a}" if a == b else f"lines {a}-{b}"
            if predicting:
                self.title_lbl.configure(text=f"Step {k + 1}:  PREDICT - what will {where} do?", fg=ACCENT)
            elif s["error"]:
                self.title_lbl.configure(text=f"Step {k + 1} ({where}) hit an error", fg=BAD)
            else:
                self.title_lbl.configure(text=f"Step {k + 1} of {n}  -  ran {where}", fg=TEXT)

            ex = self.explain
            ex.configure(state="normal")
            ex.delete("1.0", "end")
            if predicting:
                ex.insert("end", "Your turn! Before you click Reveal, think:\n", "h")
                ex.insert("end", "  1. Which columns or rows does this line touch?\n"
                                 "  2. After it runs, how many rows and columns will the data have?\n"
                                 "  3. Does any column change type, or gain / lose missing values?\n"
                                 "  4. Does it print something, or does it only LOOK at the data?\n\n")
                ex.insert("end", "The tables below show the data from BEFORE this line runs.", "dim")
            else:
                self._explain_step(ex, s)
            ex.configure(state="disabled")

            # data tabs: BEFORE this step while predicting, AFTER otherwise
            snap = s["before"] if predicting else s["snap"]
            prev_snap = (self.steps[k - 1]["snap"] if k > 0 else {}) if predicting else s["before"]
            frames = [name for name, (kind, _) in snap.items() if kind == "df"]
            self.frame_pick.configure(values=frames)
            want = self.frame_pick.get()
            if want not in frames:
                want = focus_frame(s) if not predicting else ("df" if "df" in frames else (frames[0] if frames else None))
                if want not in frames and frames:
                    want = frames[0]
            if want:
                self.frame_pick.set(want)
                df = snap[want][1]
                before = prev_snap.get(want, (None, None))[1] if prev_snap.get(want, (None, None))[0] == "df" else None
                nrows, ncols = fill_df_grid(self.data_grid, df, None if predicting else before)
                note = f"{nrows} rows x {ncols} columns"
                if nrows > 25:
                    note += "  (first 25 shown)"
                if not predicting and before is not None:
                    note += "   | tinted rows changed, * = new column"
                self.data_note.configure(text=note)
                fill_info_grid(self.info_grid, df, None if predicting else before)
            else:
                self.frame_pick.set("")
                for g in (self.data_grid, self.info_grid):
                    g.delete(*g.get_children())
                self.data_note.configure(text="(no DataFrame yet)")
            self._fill_vars(snap)

            if s["charts"] and not predicting:
                ch = s["charts"][0]
                self.chart_cap.configure(text=ch["caption"] + ("" if len(s["charts"]) == 1 else f"   (+{len(s['charts']) - 1} more)"))
                if ch["png"]:
                    try:
                        self._photo = png_to_photo(ch["png"], max(300, self.nb.winfo_width() - 40))
                        self.chart_lbl.configure(image=self._photo, text="")
                    except Exception:
                        self.chart_lbl.configure(image="", text=ch["caption"])
                else:
                    self.chart_lbl.configure(image="", text=ch["caption"])
                self.nb.select(3)
            else:
                self.chart_cap.configure(text="")
                self._photo = None
                self.chart_lbl.configure(image="", text="(no chart on this step)" if plt is not None
                                         else "Charts need matplotlib:  pip install matplotlib seaborn")
                if self.nb.index(self.nb.select()) == 3:
                    self.nb.select(0)

            out = (self.cum[k - 1] if k > 0 else "") if predicting else self.cum[k]
            self.out.configure(state="normal")
            self.out.delete("1.0", "end")
            self.out.insert("end", out if out.strip() else "(nothing printed yet)")
            if k == n - 1 and s["error"] and not predicting:
                self.out.insert("end", f"\n[stopped: {s['error']}]", "err")
            self.out.configure(state="disabled")
            self.out.see("end")

        def _explain_step(self, ex, s):
            if s["notes"]:
                ex.insert("end", "What this line uses\n", "h")
                for n in s["notes"]:
                    ex.insert("end", f"  - {n}\n")
            if s["error"]:
                ex.insert("end", "ERROR\n", "h")
                ex.insert("end", f"  {s['error']}\n", "bad")
            ex.insert("end", "What changed\n", "h")
            if s["changes"]:
                for ch in s["changes"]:
                    ex.insert("end", f"  {ch.strip()}\n" if not ch.startswith("   ") else f"      {ch.strip()}\n", "code")
            else:
                ex.insert("end", "  nothing: this line only LOOKS at the data\n", "dim")
            if s["printed"].strip():
                ex.insert("end", "Printed\n", "h")
                for ln in s["printed"].rstrip("\n").split("\n")[:12]:
                    ex.insert("end", f"  | {ln}\n", "code")
            if s["result_df"] is not None:
                ex.insert("end", "Result\n", "h")
                ex.insert("end", "  a table or Series: it is printed in the output box on the left\n", "dim")
            elif s["result"] is not None:
                ex.insert("end", "Result (what a notebook would display)\n", "h")
                for ln in s["result"].split("\n")[:14]:
                    ex.insert("end", f"  | {ln}\n", "code")
            for ch in s["charts"]:
                ex.insert("end", f"{ch['caption']}\n", "ok")
            if s["drawing"]:
                ex.insert("end", "(drawing on the chart... it appears when plt.show() runs)\n", "dim")

        def _fill_vars(self, snap):
            tree = self.var_grid
            tree.delete(*tree.get_children())
            cols = ("name", "kind", "summary")
            tree.configure(columns=cols)
            cw = F["bold"].measure("0")
            for c, txt, w in (("name", "Variable", 18), ("kind", "Kind", 12), ("summary", "Value / size", 50)):
                tree.heading(c, text=txt, anchor="w")
                tree.column(c, width=cw * w, minwidth=cw * 6, anchor="w", stretch=(c == "summary"))
            for name, (kind, v) in snap.items():
                if kind == "df":
                    tree.insert("", "end", values=(name, "DataFrame", f"{v.shape[0]} rows x {v.shape[1]} columns"))
                elif kind == "series":
                    tree.insert("", "end", values=(name, "Series", f"{len(v)} values, dtype {v.dtype}"))
                else:
                    tree.insert("", "end", values=(name, "value", v))

        def show_answer(self):
            q = self.q
            ans = "  /  ".join(q["answer"])
            messagebox.showinfo("Answer", f"Correct answer:\n{ans}\n\nWhy:\n{q['why']}", parent=self)


    # ===========================================================================
    # CHEAT SHEETS (live results computed by pandas) + calculators
    # ===========================================================================
    class CheatSheet(tk.Toplevel):
        def __init__(self, app, tab=None):
            super().__init__(app.root)
            self.app = app
            self.cache = {}
            self.title(EXAM["cheat_title"])
            open_size(self, 1180, 860, 880, 580)
            self.configure(bg=BG)
            top = ttk.Frame(self, padding=(14, 10, 14, 4))
            top.pack(fill="x")
            ttk.Label(top, text="Cheat sheets", font=F["h2"], foreground=HEAD).pack(side="left")
            app.theme_button(top).pack(side="right", padx=8)
            ttk.Button(top, text="A+", width=3, command=lambda: resize_fonts(1)).pack(side="right", padx=2)
            ttk.Button(top, text="A-", width=3, command=lambda: resize_fonts(-1)).pack(side="right", padx=2)
            tk.Label(self, bg=BG, fg=MUTED, font=F["ui"], anchor="w", justify="left", wraplength=dpi(1050),
                     text=EXAM["cheat_intro"]).pack(fill="x", padx=14)
            bar = ttk.Frame(self, padding=(14, 6))
            bar.pack(side="bottom", fill="x")
            row = ttk.Frame(bar)
            row.pack(fill="x")
            ttk.Label(row, text="Try it on", font=F["bold"]).pack(side="left")
            self.ds = ttk.Combobox(row, state="readonly", width=11, values=list(DATA))
            self.ds.set("megatelco")
            self.ds.pack(side="left", padx=6)
            self.entry = ttk.Entry(row, font=F["code"], width=44)
            self.entry.insert(0, EXAM["cheat_try"])
            self.entry.pack(side="left", padx=6, fill="x", expand=True)
            self.entry.bind("<Return>", lambda e: self.run_try())
            ttk.Button(row, text="Evaluate", style="Accent.TButton", command=self.run_try).pack(side="left")
            rbox, self.result = ro_text(bar, 5, font=F["code"])
            self.result.tag_configure("bad", foreground=BAD)
            rbox.pack(fill="x", pady=(6, 0))
            self.nb = ttk.Notebook(self)
            self.nb.pack(fill="both", expand=True, padx=14, pady=8)
            self.pages, self.order = {}, []
            for tab_def in CHEAT_TABS:
                box, txt = ro_text(self.nb, 20, font=F["ui"], wrap="word")
                self.nb.add(box, text=tab_def["title"])
                self.pages[tab_def["key"]] = txt
                self.order.append(tab_def["key"])
                txt.tag_configure("h", font=F["h2"], foreground=HEAD, spacing1=16, spacing3=4)
                txt.tag_configure("colhead", font=F["bold"], foreground=MUTED, underline=True)
                txt.tag_configure("code", font=F["codeb"], foreground=SYN_DEF, spacing1=4)
                txt.tag_configure("res", font=F["code"], foreground=SYN_NUM)
                txt.tag_configure("err", font=F["code"], foreground=BAD)
                txt.tag_configure("note", font=F["ui"])
            (self._build_calculators_final if EXAM["key"] == "final" else self._build_calculators)()
            self.render_all()
            self.run_try()
            if tab:
                self.select_tab(tab)
            APP["listeners"].append(self.render_all)
            self.bind("<Destroy>", self._on_destroy)
            self.bind("<Escape>", lambda e: self.destroy())
            self.bind("<Control-equal>", lambda e: resize_fonts(1))
            self.bind("<Control-minus>", lambda e: resize_fonts(-1))
            self.lift()

        def _on_destroy(self, e):
            if e.widget is self and self.render_all in APP["listeners"]:
                APP["listeners"].remove(self.render_all)

        def select_tab(self, key):
            if key in self.order:
                self.nb.select(self.order.index(key))
            elif key == "calc":
                self.nb.select(len(self.order))

        def render_all(self):
            for tab_def in CHEAT_TABS:
                self._fill(self.pages[tab_def["key"]], tab_def)

        def _eval(self, expr, dataset):
            key = (expr, dataset)
            if key not in self.cache:
                _, text, err = eval_expr_on(expr, dataset)
                self.cache[key] = (text.replace("\n", " | ")[:90], err)
            return self.cache[key]

        def _fill(self, txt, tab_def):
            cw = F["code"].measure("0")
            txt.configure(state="normal")
            txt.delete("1.0", "end")
            for bi, block in enumerate(tab_def["blocks"]):
                txt.insert("end", block["heading"] + "\n", "h")
                tabtag = f"tabs{bi}"
                if block["kind"] == "live":
                    txt.tag_configure(tabtag, lmargin1=8, lmargin2=40)
                    for expr, note in block["rows"]:
                        res, err = self._eval(expr, block["dataset"])
                        txt.insert("end", expr + "\n", ("code", tabtag))
                        if HAVE_PANDAS:
                            txt.insert("end", "    = ", ("note", tabtag))
                            txt.insert("end", (err.split(":")[0] if err else res) + "     ", ("err" if err else "res", tabtag))
                        else:
                            txt.insert("end", "    (install pandas to see the live result)     ", ("note", tabtag))
                        txt.insert("end", note + "\n", ("note", tabtag))
                else:
                    widths = block["widths"]
                    stops, acc = [], 0
                    for w in widths:
                        acc += w
                        stops.append(cw * acc)
                    txt.tag_configure(tabtag, tabs=tuple(stops), lmargin1=8, lmargin2=(stops[-1] if stops else 0) + 8)
                    txt.insert("end", "\t".join(block["cols"]) + "\n", ("colhead", tabtag))
                    for row in block["rows"]:
                        txt.insert("end", row[0], ("code", tabtag))
                        for cell in row[1:]:
                            txt.insert("end", "\t", tabtag)
                            txt.insert("end", cell, ("note", tabtag))
                        txt.insert("end", "\n", tabtag)
            txt.configure(state="disabled")

        # --- the Try-it box ------------------------------------------------------
        def run_try(self):
            _, text, err = eval_expr_on(self.entry.get(), self.ds.get())
            self.result.configure(state="normal")
            self.result.delete("1.0", "end")
            if err:
                self.result.insert("end", err, "bad")
            elif not text:
                self.result.insert("end", "type a pandas expression using df, e.g.  df['leave'].value_counts()   or   df.isnull().sum()")
            else:
                self.result.insert("end", text)
            self.result.configure(state="disabled")

        # --- calculators ---------------------------------------------------------
        def _build_calculators(self):
            page = ScrollFrame(self.nb)
            self.nb.add(page, text="calculators")
            f = page.body
            tk.Label(f, bg=BG, fg=MUTED, font=F["ui"], anchor="w", justify="left", wraplength=dpi(900),
                     text="Type numbers, press Enter. These use the same formulas as the course (pandas-style quartiles).").pack(fill="x")

            def box(title):
                lf = ttk.LabelFrame(f, text=title, padding=10)
                lf.pack(fill="x", pady=8)
                return lf

            # 1. describe my numbers
            lf = box("Describe my numbers  (mean, median, quartiles, IQR, outlier fences)")
            row = ttk.Frame(lf)
            row.pack(fill="x")
            self.nums = ttk.Entry(row, font=F["code"], width=50)
            self.nums.insert(0, "3, 7, 8, 9, 10, 10, 11, 12, 40")
            self.nums.pack(side="left", fill="x", expand=True)
            self.nums.bind("<Return>", lambda e: self.calc_describe())
            ttk.Button(row, text="Describe", style="Accent.TButton", command=self.calc_describe).pack(side="left", padx=8)
            self.desc_out = tk.Label(lf, text="", bg=BG, fg=TEXT, font=F["code"], anchor="w", justify="left", wraplength=dpi(1000))
            self.desc_out.pack(fill="x", pady=(6, 0))

            def three(title, labels, func, defaults):
                lf2 = box(title)
                row2 = ttk.Frame(lf2)
                row2.pack(fill="x")
                entries = []
                for lab, dv in zip(labels, defaults):
                    ttk.Label(row2, text=lab).pack(side="left", padx=(0, 4))
                    e = ttk.Entry(row2, width=10, font=F["code"])
                    e.insert(0, dv)
                    e.pack(side="left", padx=(0, 12))
                    entries.append(e)
                out = tk.Label(lf2, text="", bg=BG, fg=TEXT, font=F["code"], anchor="w", justify="left", wraplength=dpi(1000))

                def go(_=None):
                    try:
                        out.configure(text=func(*[float(e.get()) for e in entries]), fg=TEXT)
                    except ValueError:
                        out.configure(text="Enter plain numbers in every box.", fg=BAD)
                    except ZeroDivisionError:
                        out.configure(text="Can't divide by zero (check the std / range).", fg=BAD)
                for e in entries:
                    e.bind("<Return>", go)
                ttk.Button(row2, text="Calculate", style="Accent.TButton", command=go).pack(side="left")
                out.pack(fill="x", pady=(6, 0))
                go()

            three("IQR outlier fences", ["Q1", "Q3"],
                  lambda q1, q3: (f"IQR = Q3 - Q1 = {fmt_num(q3 - q1)}\n"
                                  f"lower fence = Q1 - 1.5 x IQR = {fmt_num(q1 - 1.5 * (q3 - q1))}\n"
                                  f"upper fence = Q3 + 1.5 x IQR = {fmt_num(q3 + 1.5 * (q3 - q1))}\n"
                                  f"anything below the lower or above the upper fence is an outlier"),
                  ["20", "40"])
            three("Z-score", ["value x", "mean", "std"],
                  lambda x, m, s: (f"z = (x - mean) / std = ({fmt_num(x)} - {fmt_num(m)}) / {fmt_num(s)} = {fmt_num((x - m) / s)}\n"
                                   f"so x is {fmt_num(abs((x - m) / s))} standard deviation(s) "
                                   f"{'above' if x >= m else 'below'} the mean"),
                  ["130", "100", "20"])
            three("Min-Max scaling", ["value x", "min", "max"],
                  lambda x, lo, hi: (f"scaled = (x - min) / (max - min) = ({fmt_num(x)} - {fmt_num(lo)}) / "
                                     f"({fmt_num(hi)} - {fmt_num(lo)}) = {fmt_num((x - lo) / (hi - lo))}"),
                  ["50", "0", "200"])
            self.calc_describe()

        def _build_calculators_final(self):
            """Calculators for the Final: confusion-matrix metrics, profit, information gain, regression errors, sigmoid."""
            page = ScrollFrame(self.nb)
            self.nb.add(page, text="calculators")
            f = page.body
            tk.Label(f, bg=BG, fg=MUTED, font=F["ui"], anchor="w", justify="left", wraplength=dpi(900),
                     text="Type numbers, press Enter. Work the answer out by hand first, then check it here.").pack(fill="x")

            def calc(title, labels, func, defaults, width=8):
                lf = ttk.LabelFrame(f, text=title, padding=10)
                lf.pack(fill="x", pady=8)
                row = ttk.Frame(lf)
                row.pack(fill="x")
                entries = []
                for lab, dv in zip(labels, defaults):
                    ttk.Label(row, text=lab).pack(side="left", padx=(0, 4))
                    e = ttk.Entry(row, width=width, font=F["code"])
                    e.insert(0, dv)
                    e.pack(side="left", padx=(0, 12))
                    entries.append(e)
                out = tk.Label(lf, text="", bg=BG, fg=TEXT, font=F["code"], anchor="w", justify="left", wraplength=dpi(1000))

                def go(_=None):
                    try:
                        out.configure(text=func(*[e.get() for e in entries]), fg=TEXT)
                    except ValueError as err:
                        out.configure(text=str(err) if str(err).startswith("!") else "Enter plain numbers in every box.", fg=BAD)
                    except ZeroDivisionError:
                        out.configure(text="Can't divide by zero with those numbers.", fg=BAD)
                for e in entries:
                    e.bind("<Return>", go)
                ttk.Button(row, text="Calculate", style="Accent.TButton", command=go).pack(side="left")
                out.pack(fill="x", pady=(6, 0))
                go()

            def confusion(tp, fp, fn, tn):
                tp, fp, fn, tn = float(tp), float(fp), float(fn), float(tn)
                if min(tp, fp, fn, tn) < 0:
                    raise ValueError("! Counts can't be negative.")
                s = confusion_summary(tp, fp, fn, tn)
                n = fmt_num
                lines = [f"accuracy  = (TP + TN) / all   = ({n(tp)} + {n(tn)}) / {n(s['total'])} = {n(s['accuracy'])}",
                         (f"precision = TP / (TP + FP)    = {n(tp)} / {n(tp + fp)} = {n(s['precision'])}   (of the ones flagged, how many were right)"
                          if s["precision"] is not None else "precision = undefined: the model never predicted positive"),
                         (f"recall    = TP / (TP + FN)    = {n(tp)} / {n(tp + fn)} = {n(s['recall'])}   (of the real positives, how many were caught)"
                          if s["recall"] is not None else "recall    = undefined: there are no real positives"),
                         (f"F1        = 2 x P x R / (P + R) = {n(s['f1'])}" if s["f1"] is not None else "F1        = undefined"),
                         f"baseline  = always predict the bigger class = {n(max(tp + fn, fp + tn))} / {n(s['total'])} = {n(s['baseline'])}"]
                if s["accuracy"] <= s["baseline"]:
                    lines.append("accuracy is no better than the baseline, so look at precision / recall, not accuracy")
                return "\n".join(lines)

            def profit(tp, fp, gain, cost):
                tp, fp, gain, cost = float(tp), float(fp), float(gain), float(cost)
                return (f"profit = TP x gain - FP x cost = {fmt_num(tp)} x {fmt_num(gain)} - {fmt_num(fp)} x {fmt_num(cost)} "
                        f"= {fmt_num(tp * gain - fp * cost)}\n"
                        "AdviseInvest: an answered call (TP) is worth 100 - 25 = 75; a call nobody answers (FP) costs the 25 of agent time")

            def gain(py, pn, ly, ln):
                py, pn, ly, ln = float(py), float(pn), float(ly), float(ln)
                if min(py, pn, ly, ln) < 0 or ly > py or ln > pn or py + pn == 0 or ly + ln == 0 or ly + ln == py + pn:
                    raise ValueError("! The left branch must hold some, but not all, of the parent's rows.")
                g = info_gain(py, pn, ly, ln)
                n = fmt_num
                return (f"right branch gets the rest: {n(g['right'][0])} yes, {n(g['right'][1])} no\n"
                        f"entropy(parent) = {n(g['parent'])}     entropy(left) = {n(g['left'])}     entropy(right) = {n(g['right_e'])}\n"
                        f"weighted entropy after the split = {n(g['after'])}\n"
                        f"information gain = {n(g['parent'])} - {n(g['after'])} = {n(g['gain'])}     (the tree picks the split with the HIGHEST gain)\n"
                        "entropy: 0 = pure group, 1 = a 50/50 mix")

            def errors(actual, predicted):
                a, p = parse_floats(actual), parse_floats(predicted)
                if not a or len(a) != len(p):
                    raise ValueError("! Enter the same number of actual and predicted values, separated by commas.")
                r = regression_errors(a, p)
                n = fmt_num
                return (f"errors (actual - predicted): {', '.join(n(x - y) for x, y in zip(a, p))}\n"
                        f"MAE  = average |error|        = {n(r['mae'])}\n"
                        f"MSE  = average error squared  = {n(r['mse'])}\n"
                        f"RMSE = square root of the MSE = {n(r['rmse'])}     (same units as the target; big misses count more)\n"
                        + (f"R2   = 1 - SSE / SST          = {n(r['r2'])}     (share of the variation explained; 1 = perfect)"
                           if r["r2"] is not None else "R2 is undefined: every actual value is the same"))

            def sigmoid(z):
                z = float(z)
                p = 1 / (1 + math.exp(-z))
                return (f"probability = 1 / (1 + e^-z) = {fmt_num(round(p, 4))}   ->   predict class {1 if p >= 0.5 else 0} at the 0.5 cut-off\n"
                        "the S-curve squeezes any score into 0-1; a positive coefficient pushes z, and so the probability, up")

            calc("Confusion matrix  ->  accuracy, precision, recall, F1, baseline", ["TP", "FP", "FN", "TN"], confusion,
                 ["20", "0", "10", "270"])
            calc("Profit from a confusion matrix  (AdviseInvest style)", ["TP", "FP", "gain per TP", "cost per FP"], profit,
                 ["300", "120", "75", "25"])
            calc("Entropy and information gain of a split", ["parent yes", "parent no", "left yes", "left no"], gain,
                 ["50", "50", "40", "10"])
            calc("Regression errors  (MAE, MSE, RMSE, R-squared)", ["actual", "predicted"], errors,
                 ["10, 12, 15, 20", "11, 12, 13, 22"], width=26)
            calc("Sigmoid  (logistic regression: score -> probability)", ["score z"], sigmoid, ["0.8"])

        def calc_describe(self):
            try:
                s = summarize_numbers(parse_floats(self.nums.get()))
            except (ValueError, ZeroDivisionError):
                self.desc_out.configure(text="Enter numbers separated by commas.", fg=BAD)
                return
            lines = [f"count {s['n']}    mean {fmt_num(s['mean'])}    median {fmt_num(s['median'])}    std {fmt_num(s['std'])}",
                     f"min {fmt_num(s['min'])}    Q1 {fmt_num(s['q1'])}    Q3 {fmt_num(s['q3'])}    max {fmt_num(s['max'])}    IQR {fmt_num(s['iqr'])}",
                     f"outlier fences: lower {fmt_num(s['lower'])}   upper {fmt_num(s['upper'])}",
                     "outliers: " + (", ".join(fmt_num(v) for v in s["outliers"]) if s["outliers"] else "none")]
            if s["mean"] > s["median"] * 1.15 and s["n"] > 2:
                lines.append("mean is well above the median -> right-skewed (a few big values pull the mean up)")
            self.desc_out.configure(text="\n".join(lines), fg=TEXT)



    # ===========================================================================
    # MAIN APP
    # ===========================================================================
    LETTER_KEYS = LETTERS


    def as_frame(obj):
        if isinstance(obj, pd.Series):
            name = obj.name if obj.name is not None else "value"
            return obj.to_frame(name=str(name))
        return obj


    class App:
        def __init__(self):
            try:
                import ctypes
                ctypes.windll.shcore.SetProcessDpiAwareness(1)
            except Exception:
                pass
            self.root = tk.Tk()
            self.root.title("IS 4487 - Business Analytics Exam Trainer")
            open_size(self.root, 1160, 880, 880, 680)
            self.root.report_callback_exception = self._report
            APP["root"] = self.root
            apply_palette(system_theme())
            make_fonts(self.root)
            style_app(self.root)
            self.mode, self.frame, self.scroller = "home", None, None
            self.wrap_labels, self.card_labels = [], []
            self.cheat = None
            self.shuffle_q = tk.BooleanVar(value=True)
            self.shuffle_c = tk.BooleanVar(value=True)
            self.pm_review = tk.BooleanVar(value=True)
            self.pm_ordered = tk.BooleanVar(value=True)
            self.exam_n = tk.IntVar(value=40)
            self.exam_end, self.clock_lbl, self._clock_job, self._time_up_shown = None, None, None, False
            self.items, self.i, self.answered = [], 0, False
            self.cur_choices, self.match_rows, self.match_rights = [], [], []
            self.root.bind("<Key>", self._on_key)
            self.root.bind("<F2>", lambda e: self.open_lab())
            self.root.bind("<F3>", lambda e: self.open_cheat(self.cheat_tab_for(self.current_q())
                                                             if self.mode == "quiz" else None))
            self.root.bind("<Control-equal>", lambda e: resize_fonts(1))
            self.root.bind("<Control-minus>", lambda e: resize_fonts(-1))
            self.root.bind("<Configure>", self._on_resize)
            self.root.bind_all("<MouseWheel>", self._wheel)
            self.root.bind_all("<Button-4>", lambda e: self._wheel(e, 1))
            self.root.bind_all("<Button-5>", lambda e: self._wheel(e, -1))
            self.show_chooser()

        # --- helpers -----------------------------------------------------------
        def _report(self, exc, val, tb):
            """Show an unexpected error in a dialog instead of dying silently."""
            import traceback
            detail = "".join(traceback.format_exception(exc, val, tb))
            try:
                messagebox.showerror("Something went wrong", "The app hit an unexpected error but is still running.\n\n"
                                     + detail[-1500:])
            except Exception:
                pass

        def _wheel(self, e, direction=None):
            sc = self.scroller
            if sc is None or not sc.winfo_exists():
                return
            w = self.root.winfo_containing(e.x_root, e.y_root)
            if w is None or isinstance(w, (ttk.Treeview, tk.Listbox, ttk.Combobox)) or not str(w).startswith(str(sc)):
                return
            if isinstance(w, tk.Text) and w.yview() != (0.0, 1.0):
                return  # a text box with more lines than it shows scrolls itself; a fully visible one scrolls the page
            sc.scroll(direction * -1 if direction else int(-e.delta / 120))

        def theme_button(self, parent):
            btn = ttk.Button(parent, text=theme_button_text(), command=self.toggle_theme)
            btn._theme_btn = True
            return btn

        def toggle_theme(self):
            set_theme(self.root, "light" if CURRENT["name"] == "dark" else "dark")

        def clear(self, scroll=False):
            if self.frame is not None:
                self.frame.destroy()
            self.frame = ttk.Frame(self.root, padding=(24, 16))
            self.frame.pack(fill="both", expand=True)
            self.wrap_labels, self.card_labels, self.scroller = [], [], None
            self.clock_lbl = None
            if scroll:
                self.frame.configure(padding=0)
                sf = ScrollFrame(self.frame)
                sf.pack(fill="both", expand=True)
                self.scroller = sf
                return sf.body
            return self.frame

        def wlabel(self, parent, text, font=None, fg=None, bg=None, **kw):
            lbl = tk.Label(parent, text=text, font=font or F["ui"], fg=fg or TEXT, bg=bg or BG, justify="left",
                           anchor="w", **kw)
            self.wrap_labels.append(lbl)
            lbl.configure(wraplength=max(300, self.root.winfo_width() - 110))
            return lbl

        def _on_resize(self, e):
            if e.widget is self.root:
                for lbl in self.wrap_labels:
                    try:
                        lbl.configure(wraplength=max(300, e.width - 110))
                    except tk.TclError:
                        pass
                for lbl in self.card_labels:
                    try:
                        lbl.configure(wraplength=max(300, e.width - 190))
                    except tk.TclError:
                        pass

        def _typing(self):
            return isinstance(self.root.focus_get(), (tk.Text, tk.Entry, ttk.Entry, tk.Spinbox, ttk.Spinbox, ttk.Combobox))

        def _on_key(self, e):
            if self.mode == "flash" and not self._typing():
                if e.keysym == "space":
                    self.fc_flip()
                elif e.char.lower() == "y":
                    self.fc_grade(True)
                elif e.char.lower() == "n":
                    self.fc_grade(False)
                return
            if self.mode != "quiz" or self._typing():
                return
            ch = e.char.upper()
            if not self.answered and ch and ch in LETTERS[:len(self.cur_choices)]:
                self.select(LETTERS.index(ch))
            elif e.keysym in ("Return", "KP_Enter"):
                (self.next_q if self.answered else self.submit)()

        def current_q(self):
            if self.items and 0 <= self.i < len(self.items):
                it = self.items[self.i]
                return it if it.get("kind") != "essay" else None
            return None

        def cheat_tab_for(self, q):
            for sk in (q or {}).get("skills", []):
                if sk in SKILL_TAB:
                    return SKILL_TAB[sk]
            return None

        def open_cheat(self, tab=None):
            if self.cheat is not None and self.cheat.winfo_exists():
                self.cheat.lift()
                self.cheat.focus_force()
                if tab:
                    self.cheat.select_tab(tab)
                return
            self.cheat = CheatSheet(self, tab)

        def open_lab(self, code_text=None, data=None, setup=None, heading="free practice", q=None, tag="lab"):
            if not HAVE_PANDAS:
                messagebox.showinfo("The Code Lab needs pandas",
                                    "The Code Lab runs real pandas code, and pandas isn't installed.\n\nOpen a terminal and run:\n\n"
                                    f"    {INSTALL_HINT}\n\nThen start this trainer again. Everything else works without it.")
                return
            if code_text is None:
                cq = self.current_q() if self.mode == "quiz" else None
                if cq and cq["code"] and cq.get("hide_src") and not self.answered:
                    messagebox.showinfo("Answer first", "This is a 'which code works?' question, and the Code Lab would show "
                                                        "the code that works.\n\nAnswer it first, then step through it.")
                    return
                if cq and cq["code"]:
                    code_text, data, setup, q, tag = cq["code"], cq["data"], cq["setup"], cq, cq["id"]
                    heading = f"{cq['id']}: {cq['prompt'].splitlines()[0]}"
                else:
                    name, data, code_text = LAB_EXAMPLES[0]
                    heading = "free practice - " + name
            CodeLab(self, code_text, data, setup, heading, q, tag)

        # --- choose the exam ---------------------------------------------------
        def show_chooser(self):
            """First screen: Midterm or Final. The two are kept completely separate."""
            self.mode = "chooser"
            self._stop_clock()
            self.root.title("IS 4487 - Business Analytics Exam Trainer")
            f = self.clear(scroll=True)
            head = ttk.Frame(f)
            head.pack(fill="x")
            ttk.Label(head, text="IS 4487  -  Business Analytics Exam Trainer", font=F["h1"], foreground=HEAD).pack(side="left")
            self.theme_button(head).pack(side="right")
            self.wlabel(f, "Which exam are you studying for?", font=F["h2"]).pack(fill="x", pady=(10, 2))
            self.wlabel(f, "The Midterm and the Final are kept completely separate. Each has its own questions, short "
                           "answers, flashcards, cheat sheets, exam simulation and saved progress, and nothing from one "
                           "shows up in the other.", fg=MUTED).pack(fill="x", pady=(0, 12))
            grid = ttk.Frame(f)
            grid.pack(fill="x")
            for c, key in enumerate(EXAMS):
                grid.columnconfigure(c, weight=1, uniform="x")
                cfg = EXAMS[key]
                tried = sum(1 for q in cfg["BANK"] if isinstance(PROGRESS.get(q["id"]), dict) and PROGRESS[q["id"]].get("tries"))
                sub = (f"{cfg['covers']}\n\n{len(cfg['BANK'])} questions   |   {len(cfg['ESSAYS'])} {cfg['essay_plural'].lower()}"
                       f"   |   {len(cfg['FLASHCARDS'])} flashcards\nYou have tried {tried} of the {len(cfg['BANK'])} questions so far")
                make_tile(grid, cfg["name"].upper(), sub, cfg["tile"],
                          lambda k=key: self.set_exam(k)).grid(row=0, column=c, sticky="nsew", padx=6, pady=6)
            self.wlabel(f, "You can come back here at any time with the 'Switch exam' button on the home screen.",
                        fg=MUTED).pack(fill="x", pady=(12, 0))
            self.wlabel(f, "Tips:  F2 = Code Lab   |   F3 = cheat sheets   |   Ctrl +/- = text size", fg=MUTED).pack(fill="x", pady=(4, 0))

        def set_exam(self, key):
            """Switch every screen to the Midterm or the Final material."""
            if self.cheat is not None and self.cheat.winfo_exists():
                self.cheat.destroy()  # the cheat sheets belong to the exam that was open
            self.cheat = None
            use_exam(key)
            self.exam_n.set(EXAM["exam_n"])
            self.root.title(EXAM["window"])
            self.items, self.i = [], 0
            self.show_home()

        # --- home --------------------------------------------------------------
        def show_home(self):
            self.mode = "home"
            self._stop_clock()
            f = self.clear(scroll=True)
            head = ttk.Frame(f)
            head.pack(fill="x")
            ttk.Label(head, text=EXAM["title"], font=F["h1"], foreground=HEAD).pack(side="left")
            self.theme_button(head).pack(side="right")
            ttk.Button(head, text="Switch exam  (Midterm / Final)", command=self.show_chooser).pack(side="right", padx=8)
            self.wlabel(f, EXAM["intro"], fg=MUTED).pack(fill="x", pady=(2, 8))
            if EXAM["rule"]:
                self.wlabel(f, EXAM["rule"], fg=HEAD, font=F["bold"]).pack(fill="x", pady=(0, 8))
            libs = library_status()
            if not HAVE_PANDAS:
                self.wlabel(f, "pandas isn't installed, so the quizzes work but the Code Lab is off. To turn it on, run:  "
                               + INSTALL_HINT, fg=BAD).pack(fill="x", pady=(0, 6))
            else:
                missing = [n for n, ok in libs if not ok]
                if missing:
                    needs = ("The Final's code questions run on scikit-learn" if EXAM["key"] == "final"
                             else "Charts / MinMaxScaler demos need them")
                    self.wlabel(f, "Optional libraries not installed: " + ", ".join(missing) +
                                f".  {needs}:  " + INSTALL_HINT, fg=MUTED).pack(fill="x", pady=(0, 6))

            opts = ttk.LabelFrame(f, text="Options", padding=10)
            opts.pack(fill="x")
            ttk.Checkbutton(opts, text="Shuffle question order", variable=self.shuffle_q).grid(row=0, column=0, sticky="w", padx=6)
            ttk.Checkbutton(opts, text="Shuffle answer letters", variable=self.shuffle_c).grid(row=0, column=1, sticky="w", padx=6)
            ttk.Label(opts, text=EXAM["opt_n"]).grid(row=0, column=2, padx=(24, 4))
            ttk.Spinbox(opts, from_=10, to=len(BANK), width=5, textvariable=self.exam_n).grid(row=0, column=3)
            ttk.Checkbutton(opts, text=EXAM["opt_review"], variable=self.pm_review).grid(
                row=1, column=0, columnspan=2, sticky="w", padx=6, pady=(6, 0))
            ttk.Checkbutton(opts, text=EXAM["opt_order"], variable=self.pm_ordered).grid(
                row=1, column=2, columnspan=2, sticky="w", padx=(24, 0), pady=(6, 0))

            n = lambda g: sum(1 for q in BANK if q["group"] == g)  # noqa: E731
            grid = ttk.Frame(f)
            grid.pack(fill="x", pady=(14, 4))
            for c in range(3):
                grid.columnconfigure(c, weight=1, uniform="a")
            items = [
                (EXAM["tile_practice"].format(a=n(EXAM["practice_group"]) + 1, b=n(EXAM["review_group"])), self.start_practice_exam),
                (EXAM["tile_prof"].format(a=len(PROF_QUESTIONS)), self.start_professor_only),
                (EXAM["tile_concepts"].format(a=n("Concepts")), self.show_concepts),
                (EXAM["tile_code"].format(a=n("Code Reading")), lambda: self.start_pool(self.group("Code Reading"), "Code Reading")),
                (EXAM["tile_cases"].format(a=n(EXAM["case_group"])), self.start_cases),
                (EXAM["tile_exam"], self.start_exam),
                ("Code Lab\nstep through any code question", self.show_lab_browser),
                (EXAM["tile_play"], self.show_playground),
                (EXAM["tile_essays"].format(a=len(ESSAYS)), self.show_essay_menu),
                (f"Flashcards\n{len(FLASHCARDS)} key terms", self.show_flashcards),
                ("Weak Spots\nyour saved accuracy by topic", self.show_weak_spots),
                (EXAM["tile_cheat"], self.open_cheat),
            ]
            for i, (txt, cmd) in enumerate(items):
                title, _, sub = txt.partition("\n")
                make_tile(grid, title, sub, f"B{i % 6 + 1}", cmd).grid(row=i // 3, column=i % 3, sticky="nsew", padx=6, pady=6)

            ttk.Label(f, text="PRACTICE BY SKILL  (drill what you mix up)", foreground=MUTED, font=F["bold"]).pack(anchor="w", pady=(10, 0))
            sgrid = ttk.Frame(f)
            sgrid.pack(fill="x", pady=(2, 8))
            for c in range(3):
                sgrid.columnconfigure(c, weight=1, uniform="s")
            for i, key in enumerate(SKILLS):
                cnt = sum(1 for q in BANK if key in q["skills"])
                make_tile(sgrid, SKILL_SHORT[key], f"{cnt} questions", f"B{(i + 3) % 6 + 1}",
                          lambda k=key: self.start_skill(k)).grid(row=i // 3, column=i % 3, sticky="nsew", padx=6, pady=6)
            ttk.Label(f, text="Tips:  F2 = Code Lab   |   F3 = cheat sheets   |   A-F = pick an answer   |   Enter = submit / next   |   Ctrl +/- = text size",
                      foreground=MUTED).pack(anchor="w")
            self.wlabel(f, EXAM["who"].format(n=len(PROF_QUESTIONS)), fg=MUTED).pack(fill="x", pady=(6, 0))
            self.wlabel(f, "Code questions are checked by actually running them. Your accuracy is saved in one small file in your "
                           "home folder so Weak Spots can track it.", fg=MUTED).pack(fill="x", pady=(4, 0))

        # --- building quizzes ----------------------------------------------------------------
        @staticmethod
        def group(name):
            return [q for q in BANK if q["group"] == name]

        def maybe_shuffle(self, pool):
            return random.sample(pool, len(pool)) if self.shuffle_q.get() else list(pool)

        def start_pool(self, pool, title):
            self.start_quiz(self.maybe_shuffle(pool), title)

        def start_skill(self, key):
            self.start_pool([q for q in BANK if key in q["skills"]], SKILLS[key])

        def _practice_essay(self):
            """The essay / short answer that is part of the professor's Canvas practice exam."""
            eid = EXAM["practice_essay"][0]
            return {"kind": "essay", "essay": next(e for e in ESSAYS if e["id"] == eid), "id": eid}

        def start_practice_exam(self):
            pm = self.group(EXAM["practice_group"])
            review = self.group(EXAM["review_group"]) if self.pm_review.get() else []
            essay = self._practice_essay()
            if self.pm_ordered.get():
                items = []
                for q in pm:
                    if q["id"] == EXAM["practice_essay"][1]:
                        items.append(essay)  # on Canvas the essay / short answer sits just before this question
                    items.append(q)
                items += review
            else:
                items = self.maybe_shuffle(pm + review) + [essay]
            self.start_quiz(items, EXAM["practice_group"])

        def start_professor_only(self):
            """Only the questions your professor wrote (Canvas practice exam + review page + its essay / short answer)."""
            self.start_quiz(self.maybe_shuffle(PROF_QUESTIONS) + [self._practice_essay()], "Professor's Questions")

        def case_sets(self):
            """Final: the case-study questions as sets (FS1-1 .. FS1-4 is one set), each set in its own order."""
            sets = {}
            for q in self.group(EXAM["case_group"]):
                sets.setdefault(q["id"].split("-")[0], []).append(q)
            return list(sets.values())

        def start_cases(self):
            if EXAM["key"] != "final":
                self.start_pool(self.group(EXAM["case_group"]), EXAM["case_group"])
                return
            sets = self.case_sets()  # keep the 4 questions of a case together, as on the exam
            if self.shuffle_q.get():
                random.shuffle(sets)
            self.start_quiz([q for s in sets for q in s], "Case Studies")

        def show_concepts(self):
            self.mode = "concepts"
            f = self.clear()
            top = ttk.Frame(f)
            top.pack(fill="x")
            ttk.Label(top, text="Concept Drills", font=F["h1"], foreground=HEAD).pack(side="left")
            ttk.Button(top, text="Home", command=self.show_home).pack(side="right")
            self.wlabel(f, EXAM["concepts_hint"], fg=MUTED).pack(fill="x", pady=(2, 8))
            self.week_vars = {}
            for k in TOPICS:
                if k == "PY":
                    continue
                cnt = sum(1 for q in BANK if q["topic"] == k and q["group"] != "Code Reading")
                v = tk.BooleanVar(value=True)
                self.week_vars[k] = v
                ttk.Checkbutton(f, text=f"{TOPICS[k]}   ({cnt} questions)", variable=v).pack(anchor="w", pady=3)
            ttk.Button(f, text="Start the drill", style="Accent.TButton", command=self.start_concepts).pack(anchor="w", pady=14)

        def start_concepts(self):
            chosen = [k for k, v in self.week_vars.items() if v.get()] or list(self.week_vars)
            self.start_pool([q for q in BANK if q["topic"] in chosen and q["group"] != "Code Reading"], "Concept Drill")

        def start_exam(self):
            try:
                n = max(10, min(len(BANK), int(self.exam_n.get())))
            except (tk.TclError, ValueError):
                n = EXAM["exam_n"]
            if EXAM["key"] == "final":
                self._start_final_exam(n)
                return
            cases = [q for q in BANK if q["group"] in ("Business Cases", "Practice Midterm", "Review Page")]
            rest = [q for q in BANK if q not in cases]
            k = min(len(cases), n // 2)
            pick = random.sample(cases, k) + random.sample(rest, min(len(rest), n - k))
            random.shuffle(pick)
            essays = [{"kind": "essay", "essay": e, "id": e["id"]} for e in random.sample(ESSAYS, 2)]
            self.start_quiz(pick + essays, "EXAM SIMULATION", exam=True)

        def _start_final_exam(self, n):
            """Shaped like the real final (Week 15 review page): about 35 items = 8 case-study questions (2 sets of 4),
            2 'which code works?' questions, 2-3 multiple-answer / matching questions, other multiple choice spread
            over every topic, and 4 short answers, on a 70-minute clock."""
            n_essay = 4 if n >= 20 else 2
            n_q = n - n_essay
            extra = [[q for q in BANK if q["id"] in ids] for ids in EXAM["extra_case_sets"]]
            sets = [s for s in self.case_sets() + extra if s]
            case_units = random.sample(sets, min(len(sets), 2 if n_q >= 16 else 1))
            used = {q["id"] for s in case_units for q in s}
            in_a_case = {q["id"] for s in sets for q in s}
            pool = [q for q in BANK if q["id"] not in in_a_case]
            which_code = [q for q in pool if q.get("hide_src")]
            picks = random.sample(which_code, min(2, len(which_code)))
            chosen = {q["id"] for q in picks}
            multi = [q for q in pool if q["kind"] in ("multi", "match") and q["id"] not in chosen]
            picks += random.sample(multi, min(3, len(multi)))
            picks = picks[:max(0, n_q - len(used))]
            chosen = {q["id"] for q in picks}
            left = n_q - len(used) - len(picks)
            by_topic = {}  # the rest: one-answer questions, taken topic by topic so every area shows up
            for q in pool:
                if q["id"] not in chosen and q["kind"] in ("mc", "tf") and q["topic"] != "PY":
                    by_topic.setdefault(q["topic"], []).append(q)
            for qs in by_topic.values():
                random.shuffle(qs)
            topics = list(by_topic)
            while left > 0 and any(by_topic.values()):
                random.shuffle(topics)
                for key in topics:
                    if left > 0 and by_topic[key]:
                        picks.append(by_topic[key].pop())
                        left -= 1
            essays = [{"kind": "essay", "essay": e, "id": e["id"]} for e in random.sample(ESSAYS, min(n_essay, len(ESSAYS)))]
            units = [[q] for q in picks] + [[e] for e in essays] + case_units
            random.shuffle(units)  # a case's 4 questions stay together and in order
            self.start_quiz([item for unit in units for item in unit], "EXAM SIMULATION", exam=True)

        # --- exam clock ------------------------------------------------------------------------
        def _stop_clock(self):
            if self._clock_job is not None:
                try:
                    self.root.after_cancel(self._clock_job)
                except Exception:
                    pass
            self._clock_job = None

        def _tick_clock(self):
            self._clock_job = None
            if self.exam_end is None or self.mode not in ("quiz", "essay"):
                return
            left = self.exam_end - time.time()
            if self.clock_lbl is not None and self.clock_lbl.winfo_exists():
                if left > 0:
                    m, s = divmod(int(left), 60)
                    self.clock_lbl.configure(text=f"Time left {m:02d}:{s:02d}", fg=BAD if left < 600 else TEXT)
                else:
                    self.clock_lbl.configure(text="TIME'S UP", fg=BAD)
            if left <= 0 and not self._time_up_shown:
                self._time_up_shown = True
                messagebox.showinfo("Time's up", f"The {EXAM['minutes']} minutes are over. On the real exam you would stop "
                                                 "here; you can keep going to finish the practice.")
            self._clock_job = self.root.after(1000, self._tick_clock)

        def _add_clock(self, parent):
            if self.exam_end is not None:
                self.clock_lbl = tk.Label(parent, text="", font=F["h2"], bg=BG, fg=TEXT)
                self.clock_lbl.pack(side="right", padx=14)
                self._stop_clock()
                self._tick_clock()

        # --- quiz ------------------------------------------------------------------------------
        def start_quiz(self, items, title, exam=False):
            if not items:
                messagebox.showinfo("Nothing to practice", "There are no questions for that selection.")
                return
            self.title_text = title
            self.items = list(items)
            self.i, self.score, self.answered_count = 0, 0, 0
            self.missed = []
            self.topic_stats, self.skill_stats, self.essay_log = {}, {}, []
            self.source_stats = {}
            self.started = time.time()
            self.exam_end = time.time() + EXAM["minutes"] * 60 if exam else None
            self._time_up_shown = False
            self.show_item()

        def show_item(self):
            it = self.items[self.i]
            if it.get("kind") == "essay":
                self.show_essay(it["essay"], in_quiz=True)
            else:
                self.show_question()

        def show_question(self):
            self.mode = "quiz"
            q = self.current_q()
            f = self.clear(scroll=True)
            self.answered, self.picks = False, set()
            self.match_rows, self.match_rights = [], []
            choices = q["choices"][:] if q["kind"] != "match" else []  # matching is answered with drop-downs
            if self.shuffle_c.get() and q["kind"] != "tf":
                random.shuffle(choices)
            self.cur_choices = choices
            self.correct_idx = {i for i, c in enumerate(choices) if c in q["answer"]}

            info = ttk.Frame(f)
            info.pack(fill="x")
            ttk.Label(info, text=f"Question {self.i + 1} of {len(self.items)}   |   {q['id']}   |   {SHORT_TOPIC.get(q['topic'], q['topic'])}",
                      font=F["bold"], foreground=HEAD).pack(side="left")
            self.score_lbl = ttk.Label(info, text=self._score_text(), foreground=MUTED, font=F["bold"])
            self.score_lbl.pack(side="right")
            self._add_clock(info)
            bar = ttk.Frame(f)
            bar.pack(fill="x", pady=(6, 0))
            ttk.Button(bar, text="Code Lab  (F2)", style="Accent.TButton", command=self.open_lab).pack(side="right")
            ttk.Button(bar, text="Cheat sheets  (F3)",
                       command=lambda: self.open_cheat(self.cheat_tab_for(self.current_q()))).pack(side="right", padx=8)
            ttk.Button(bar, text="Home", command=self.confirm_home).pack(side="right")
            self.theme_button(bar).pack(side="right", padx=8)
            make_chip(bar, q).pack(side="left")
            self.wlabel(f, origin_note(q), fg=MUTED).pack(fill="x", pady=(6, 0))
            if q.get("skills"):
                self.wlabel(f, "Skills practiced:  " + "   |   ".join(SKILL_SHORT[x] for x in q["skills"]),
                            fg=MUTED).pack(fill="x", pady=(2, 0))
            ttk.Separator(f).pack(fill="x", pady=8)

            if q.get("context"):
                self._show_context(f, q["context"])
            if q["data"]:
                self._data_toggle(f, q["data"])
            self.wlabel(f, q["prompt"], font=F["h2"]).pack(fill="x", pady=(0, 8))
            self.code_holder = ttk.Frame(f)
            self.code_holder.pack(fill="x")
            if q["code"] and not q.get("hide_src"):
                self._show_code(self.code_holder, q["code"], "Code")
            elif q.get("hide_src") and q["setup"]:  # 'which code works?': show how the data was built, not the answer
                self._show_code(self.code_holder, q["setup"], "This code already ran")
            if q["kind"] == "multi":
                self.wlabel(f, "Select ALL that apply, then press Submit.", fg=ACCENT, font=F["bold"]).pack(fill="x", pady=(6, 0))
            elif q["kind"] == "match":
                self.wlabel(f, "Pick the letter of the matching description for each item, then press Submit.",
                            fg=ACCENT, font=F["bold"]).pack(fill="x", pady=(6, 0))

            self.cards = []
            cf = ttk.Frame(f)
            cf.pack(fill="x", pady=10)
            for i, ch in enumerate(choices):
                card = tk.Frame(cf, bg=CARD, bd=1, relief="solid", cursor="hand2")
                card.pack(fill="x", pady=3)
                letter = tk.Label(card, text=LETTERS[i], font=F["h2"], bg=CARD, width=3, fg=ACCENT)
                letter.pack(side="left")
                body = tk.Label(card, text=ch, font=F["ui"], bg=CARD, fg=TEXT, justify="left", anchor="w",
                                wraplength=max(300, self.root.winfo_width() - 190))
                body.pack(side="left", fill="x", expand=True, pady=6)
                self.card_labels.append(body)
                for w in (card, letter, body):
                    w.bind("<Button-1>", lambda e, i=i: self.select(i))
                self.cards.append((card, letter, body))
            if q["kind"] == "match":
                self._build_match(cf, q)
            self.btn_row = ttk.Frame(f)
            self.btn_row.pack(fill="x", pady=4)
            self.submit_btn = ttk.Button(self.btn_row, text="Submit answer", style="Accent.TButton",
                                         command=self.submit, state="disabled")
            self.submit_btn.pack(side="left")
            ttk.Button(self.btn_row, text="Skip", command=self.skip).pack(side="left", padx=8)
            self.result_holder = ttk.Frame(f)
            self.result_holder.pack(fill="both", expand=True)

        def _show_context(self, parent, ctx):
            """A scenario above the question. Text after a line '--- OUTPUT ---' is program output: it keeps its
            fixed-width layout in a box; the prose before it is re-flowed to the window width."""
            prose, marker, out = ctx.partition("\n--- OUTPUT ---\n")
            if not marker:
                self.wlabel(parent, ctx, font=F["code"], fg=MUTED).pack(fill="x", pady=(0, 6))
                return
            for para in reflow(prose):
                self.wlabel(parent, para).pack(fill="x", pady=(0, 3))
            ttk.Label(parent, text="OUTPUT", foreground=MUTED, font=F["bold"]).pack(anchor="w", pady=(4, 0))
            lines = out.strip("\n").split("\n")
            box, txt = ro_text(parent, min(len(lines), 24), font=F["code"], wrap="none")
            txt.configure(state="normal")
            txt.insert("end", "\n".join(lines))
            txt.configure(state="disabled")
            box.pack(fill="x", pady=(0, 8))

        def _build_match(self, parent, q):
            """A matching question: the descriptions get letters, each item gets a drop-down of those letters."""
            rights = [right for _, right in q["pairs"]]
            random.shuffle(rights)
            self.match_rights = rights
            for i, right in enumerate(rights):
                lbl = tk.Label(parent, text=f"{LETTERS[i]})   {right}", font=F["ui"], bg=BG, fg=TEXT, justify="left",
                               anchor="w", wraplength=max(300, self.root.winfo_width() - 190))
                lbl.pack(fill="x", pady=2)
                self.card_labels.append(lbl)
            ttk.Separator(parent).pack(fill="x", pady=8)
            for left, right in q["pairs"]:
                row = tk.Frame(parent, bg=CARD, bd=1, relief="solid")
                row.pack(fill="x", pady=3)
                var = tk.StringVar(value="")
                box = ttk.Combobox(row, textvariable=var, values=list(LETTERS[:len(rights)]), state="readonly", width=4,
                                   font=F["bold"])
                box.pack(side="left", padx=10, pady=8)
                box.bind("<<ComboboxSelected>>", lambda e: self._match_changed())
                name = tk.Label(row, text=left, font=F["bold"], bg=CARD, fg=TEXT, anchor="w", justify="left")
                name.pack(side="left", padx=(0, 12))
                verdict = tk.Label(row, text="", font=F["ui"], bg=CARD, fg=MUTED, anchor="w", justify="left",
                                   wraplength=max(260, self.root.winfo_width() - 460))
                verdict.pack(side="left", fill="x", expand=True, padx=(0, 8))
                self.match_rows.append({"left": left, "right": right, "var": var, "box": box, "widgets": (row, name, verdict),
                                        "verdict": verdict, "got": None})

        def _match_changed(self):
            if not self.answered:
                ready = all(r["var"].get() for r in self.match_rows)
                self.submit_btn.configure(state="normal" if ready else "disabled")

        def _grade_match(self, skipped):
            """Color the rows and show the right letter. -> how many pairs were matched correctly."""
            good = 0
            for r in self.match_rows:
                r["box"].configure(state="disabled")
                pick = r["var"].get()
                r["got"] = self.match_rights[LETTERS.index(pick)] if (pick and not skipped) else None
                ok = r["got"] == r["right"]
                good += ok
                for w in r["widgets"]:
                    w.configure(bg=GOOD_BG if ok else BAD_BG)
                letter = LETTERS[self.match_rights.index(r["right"])]
                r["verdict"].configure(text="correct" if ok else f"correct answer:  {letter})  {r['right']}",
                                       fg=GOOD if ok else BAD)
            return good

        def _data_toggle(self, parent, name):
            box = ttk.Frame(parent)
            box.pack(fill="x", pady=(0, 6))
            holder = ttk.Frame(box)
            state = {"open": False}
            btn = ttk.Button(box, text=f"Show the {name} data table")

            def toggle():
                if state["open"]:
                    holder.pack_forget()
                    btn.configure(text=f"Show the {name} data table")
                else:
                    if not holder.winfo_children():
                        g, tree = make_grid(holder, height=8)
                        g.pack(fill="x")
                        cols, rows = dataset_table(name)
                        fill_plain_grid(tree, cols, rows)
                    holder.pack(fill="x", pady=4)
                    btn.configure(text="Hide the data table")
                state["open"] = not state["open"]
            btn.configure(command=toggle)
            btn.pack(anchor="w")

        def _show_code(self, parent, text, heading):
            ttk.Label(parent, text=heading.upper(), foreground=MUTED, font=F["bold"]).pack(anchor="w")
            lines = text.split("\n")
            cap = 26  # long case-study code: show this many lines, the rest scrolls inside the box
            if len(lines) > cap:
                ttk.Label(parent, text=f"({len(lines)} lines: scroll inside the box to see them all)", foreground=MUTED).pack(anchor="w")
            txt = tk.Text(parent, height=min(len(lines), cap), font=F["code"], bg=CARD, fg=TEXT, insertbackground=TEXT,
                          relief="solid", bd=1, highlightthickness=0, padx=8, pady=6, wrap="none")
            code_tags(txt)
            for n, line in enumerate(lines, 1):
                txt.insert("end", f"{n:>3} | {line}\n")
            highlight(txt, text, 6)
            txt.configure(state="disabled")
            txt.pack(fill="x", pady=(0, 6))

        def _score_text(self):
            return f"Score {self.score} / {self.answered_count}"

        def select(self, i):
            if self.answered:
                return
            q = self.current_q()
            if q["kind"] == "multi":
                self.picks ^= {i}
            else:
                self.picks = {i}
            for j, (card, letter, body) in enumerate(self.cards):
                col = SEL_BG if j in self.picks else CARD
                for w in (card, letter, body):
                    w.configure(bg=col)
            self.submit_btn.configure(state="normal" if self.picks else "disabled")

        def _color_cards(self):
            for j, (card, letter, body) in enumerate(self.cards):
                if j in self.correct_idx:
                    col = GOOD_BG
                elif j in self.picks:
                    col = BAD_BG
                else:
                    col = CARD
                for w in (card, letter, body):
                    w.configure(bg=col, cursor="arrow")

        def submit(self):
            if self.answered:
                return
            if self.match_rows:
                if all(r["var"].get() for r in self.match_rows):
                    self._finish_question(skipped=False)
            elif self.picks:
                self._finish_question(skipped=False)

        def skip(self):
            if not self.answered:
                self.picks = set()
                self._finish_question(skipped=True)

        def _section(self, parent, title):
            ttk.Label(parent, text=title, foreground=MUTED, font=F["bold"]).pack(anchor="w", pady=(12, 0))

        def _finish_question(self, skipped):
            q = self.current_q()
            self.answered = True
            for w in self.btn_row.winfo_children():
                w.destroy()
            correct = (not skipped) and self.picks == self.correct_idx
            letters = ", ".join(LETTERS[i] for i in sorted(self.correct_idx))
            matched = self._grade_match(skipped) if self.match_rows else None
            if matched is not None:
                correct = (not skipped) and matched == len(self.match_rows)
            if skipped:
                self.missed.append(q)
                msg, col = (f"Skipped. The answer is {letters}." if matched is None
                            else "Skipped. The correct matches are marked above."), MUTED
            else:
                self.answered_count += 1
                if correct:
                    self.score += 1
                    msg, col = "Correct!", GOOD
                else:
                    self.missed.append(q)
                    right_picked = len(self.picks & self.correct_idx)
                    msg = (f"Not quite. The answer is {letters}." if q["kind"] != "multi" else
                           f"Not quite: you found {right_picked} of {len(self.correct_idx)}. The answers are {letters}.")
                    if matched is not None:
                        msg = (f"Not quite: you matched {matched} of {len(self.match_rows)}. "
                               "The correct matches are marked above.")
                    col = BAD
                record(q["id"], correct)
            for key, table in (((q["topic"], self.topic_stats), (origin_of(q), self.source_stats))
                               + tuple((s, self.skill_stats) for s in q["skills"])):
                st = table.setdefault(key, [0, 0])
                st[1] += 1
                st[0] += 1 if correct else 0
            self.score_lbl.configure(text=self._score_text())
            self._color_cards()
            last = self.i == len(self.items) - 1
            tk.Label(self.btn_row, text=msg, font=F["h2"], fg=col, bg=BG, wraplength=dpi(700), justify="left").pack(side="left", padx=(0, 16))
            ttk.Button(self.btn_row, text="See results" if last else "Next  >", style="Accent.TButton",
                       command=self.next_q).pack(side="left")
            if q["code"]:
                ttk.Button(self.btn_row, text="Step through it in the Code Lab", command=self.open_lab).pack(side="left", padx=8)
            tab = self.cheat_tab_for(q)
            if tab:
                ttk.Button(self.btn_row, text="Open the cheat sheet", command=lambda: self.open_cheat(tab)).pack(side="left")
            self._learning_panel(q, skipped, correct)

        def _learning_panel(self, q, skipped, correct):
            rf = self.result_holder
            self._section(rf, "WHY THE RIGHT ANSWER IS RIGHT")
            self.wlabel(rf, q["why"]).pack(fill="x")
            if q["source"]:
                self.wlabel(rf, "Source: " + q["source"], fg=MUTED).pack(fill="x")

            if not correct:
                picked = [self.cur_choices[i] for i in sorted(self.picks)]
                if q["kind"] == "multi" and not skipped:
                    missed, extra = multi_feedback(q, picked)
                    self._section(rf, "WHAT YOU GOT WRONG")
                    if missed:
                        self.wlabel(rf, "You missed:  " + "  |  ".join(missed), fg=BAD).pack(fill="x")
                    for ch, why in diagnose(q, picked):
                        self.wlabel(rf, "You also chose:  " + ch, fg=BAD, font=F["bold"]).pack(fill="x", pady=(4, 0))
                        self.wlabel(rf, why or "That option isn't one of the correct answers (see the explanation above).", fg=MUTED).pack(fill="x")
                elif picked:
                    self._section(rf, f"WHY YOUR ANSWER ({LETTERS[min(self.picks)]}) ISN'T RIGHT")
                    self.wlabel(rf, "You picked:  " + picked[0], font=F["bold"]).pack(fill="x")
                    note = diagnose(q, picked)[0][1] if diagnose(q, picked) else ""
                    self.wlabel(rf, note or "Compare it with the explanation above" +
                                (", then step through the code in the Code Lab to see exactly what happens." if q["code"] else "."),
                                ).pack(fill="x", pady=(2, 0))

            if q["code"] and q.get("hide_src"):
                self._show_code(rf, q["code"], "The code that works")
            if q["code"]:
                self._code_results(rf, q)

            others = [(i, ch) for i, ch in enumerate(self.cur_choices) if i not in self.correct_idx and i not in self.picks]
            notes = TRAPS.get(q["id"], {})
            reasons = [(i, ch, notes[ch]) for i, ch in others if ch in notes]
            if reasons:
                holder = ttk.Frame(rf)
                state = {"open": False}
                btn = ttk.Button(rf, text="Show why the other wrong options are wrong")

                def toggle():
                    if state["open"]:
                        holder.pack_forget()
                        btn.configure(text="Show why the other wrong options are wrong")
                    else:
                        if not holder.winfo_children():
                            for i, ch, why in reasons:
                                self.wlabel(holder, f"{LETTERS[i]})  " + ch.replace("\n", "  |  "), font=F["bold"]).pack(fill="x", pady=(6, 0))
                                self.wlabel(holder, why, fg=MUTED).pack(fill="x")
                        holder.pack(fill="x", pady=4)
                        btn.configure(text="Hide the other options")
                    state["open"] = not state["open"]
                btn.configure(command=toggle)
                btn.pack(anchor="w", pady=(12, 0))

            cards = related_flashcards(q)
            if cards:
                self._section(rf, "KEY TERMS TO REVIEW")
                for term, defn in cards:
                    self.wlabel(rf, term, font=F["bold"], fg=HEAD).pack(fill="x", pady=(4, 0))
                    self.wlabel(rf, defn, fg=MUTED).pack(fill="x")

        def _code_results(self, rf, q):
            if not HAVE_PANDAS:
                self._section(rf, "RUNNING THAT CODE")
                self.wlabel(rf, "Install pandas to see this code run on the real lab data:  " + INSTALL_HINT, fg=MUTED).pack(fill="x")
                return
            wait = tk.Label(rf, text="Running that code on the lab data..." if q["data"] else "Running that code...",
                            bg=BG, fg=MUTED, font=F["ui"])
            wait.pack(anchor="w", pady=(10, 0))
            self.root.update_idletasks()
            res = quick_run(q)
            wait.destroy()
            self._section(rf, "RUNNING THAT CODE ON THE REAL LAB DATA GIVES" if q["data"] else "RUNNING THAT CODE GIVES")
            if res["text"].strip():
                lines = res["text"].split("\n")
                box, txt = ro_text(rf, min(10, len(lines) + 1), font=F["code"], wrap="none")
                txt.tag_configure("bad", foreground=BAD)
                txt.configure(state="normal")
                txt.insert("end", "\n".join(lines[:40]), "bad" if "ERROR" in res["text"] else ())
                txt.configure(state="disabled")
                box.pack(fill="x")
            for obj in res["frames"]:
                try:
                    g, tree = make_grid(rf, height=min(8, len(obj) + 1))
                    g.pack(fill="x", pady=(6, 0))
                    fill_df_grid(tree, as_frame(obj))
                except Exception:
                    pass
            self._imgs = []
            for ch in res["charts"][:2]:
                if ch["png"]:
                    try:
                        img = png_to_photo(ch["png"], max(300, self.root.winfo_width() - 160))
                        lbl = tk.Label(rf, image=img, bg=BG)
                        lbl.image = img
                        lbl.pack(anchor="w", pady=6)
                        self._imgs.append(img)
                    except Exception:
                        pass
                self.wlabel(rf, ch["caption"], fg=MUTED).pack(fill="x")
            lines = narrate_steps(res["steps"])
            if lines:
                self._section(rf, "WHAT THE CODE DOES, STEP BY STEP (IN WORDS)")
                box, txt = ro_text(rf, min(len(lines) + 1, 12), font=F["ui"])
                txt.configure(state="normal")
                txt.insert("end", "\n".join(lines))
                txt.configure(state="disabled")
                box.pack(fill="x")

        def next_q(self):
            if not self.answered:
                return
            if self.i >= len(self.items) - 1:
                self.show_results()
            else:
                self.i += 1
                self.show_item()

        def confirm_home(self):
            if messagebox.askyesno("Leave?", "Go back to the home screen? Your progress in this session will be lost."):
                self.show_home()


        # --- essays ------------------------------------------------------------------------------
        def show_essay(self, e, in_quiz=False):
            self.mode = "essay"
            f = self.clear(scroll=True)
            info = ttk.Frame(f)
            info.pack(fill="x")
            label = f"Item {self.i + 1} of {len(self.items)}   |   " if in_quiz else ""
            ttk.Label(info, text=f"{label}{EXAM['essay_word']} {e['id']}   ({e['source']})", font=F["bold"], foreground=HEAD).pack(side="left")
            if in_quiz:
                self._add_clock(info)
            bar = ttk.Frame(f)
            bar.pack(fill="x", pady=(6, 0))
            ttk.Button(bar, text="Home", command=self.confirm_home if in_quiz else self.show_home).pack(side="right")
            ttk.Button(bar, text="Cheat sheets  (F3)", command=lambda: self.open_cheat()).pack(side="right", padx=8)
            self.theme_button(bar).pack(side="right")
            item = {"kind": "essay", "id": e["id"]}
            make_chip(bar, item).pack(side="left")
            self.wlabel(f, origin_note(item), fg=MUTED).pack(fill="x", pady=(6, 0))
            ttk.Separator(f).pack(fill="x", pady=8)
            self.wlabel(f, e["prompt"], font=F["h2"]).pack(fill="x", pady=(0, 8))
            self.wlabel(f, EXAM["essay_hint"], fg=MUTED).pack(fill="x")
            limit = EXAM["essay_limit"]
            ebox = ttk.Frame(f)
            ebox.pack(fill="x", pady=8)
            ed = tk.Text(ebox, height=9, font=F["ui"], bg=CARD, fg=TEXT, insertbackground=TEXT, relief="solid", bd=1,
                         highlightthickness=0, padx=8, pady=6, wrap="word", undo=True)
            ed.pack(fill="x")
            counter = tk.Label(f, text="0 words", bg=BG, fg=MUTED, font=F["bold"], anchor="w")
            counter.pack(fill="x")

            def update(_=None):
                words = len(re.findall(r"\b\w+\b", ed.get("1.0", "end-1c")))
                counter.configure(text=f"{words} words" + (EXAM["essay_over"] if words > limit else ""),
                                  fg=BAD if words > limit else (GOOD if words else MUTED))
            ed.bind("<KeyRelease>", update)
            result = ttk.Frame(f)
            row = ttk.Frame(f)
            row.pack(fill="x", pady=8)
            state = {"checked": False}

            def check():
                for w in result.winfo_children():
                    w.destroy()
                ans = ed.get("1.0", "end-1c").strip()
                low = " " + ans.lower()
                self._section(result, "KEY POINTS THE GRADER WILL LOOK FOR")
                hit = 0
                for lab, keys in e["points"]:
                    ok = bool(ans) and any(k in low for k in keys)
                    hit += ok
                    tk.Label(result, text=("[x]  " if ok else "[  ]  ") + lab, bg=BG, fg=GOOD if ok else BAD,
                             font=F["ui"], anchor="w", justify="left").pack(fill="x")
                self.wlabel(result, f"You covered {hit} of {len(e['points'])} (a keyword check only, so judge for yourself too).",
                            fg=MUTED).pack(fill="x", pady=(4, 0))
                self._section(result, "MODEL ANSWER")
                self.wlabel(result, e["model"]).pack(fill="x")
                self.wlabel(result, f"({len(e['model'].split())} words)", fg=MUTED).pack(fill="x")
                result.pack(fill="x")
                if ans and not state["checked"]:
                    record(e["id"], hit >= len(e["points"]) - 1)
                    self.essay_log.append((e["id"], hit, len(e["points"]))) if in_quiz else None
                state["checked"] = True
            ttk.Button(row, text="Check my answer", style="Accent.TButton", command=check).pack(side="left")
            ttk.Button(row, text="Show the model answer", command=check).pack(side="left", padx=8)
            if in_quiz:
                last = self.i == len(self.items) - 1
                ttk.Button(row, text="See results" if last else "Continue  >", command=self._essay_next).pack(side="left")
            else:
                ttk.Button(row, text=EXAM["essay_another"], command=self.show_essay_menu).pack(side="left")

        def _essay_next(self):
            if self.i >= len(self.items) - 1:
                self.show_results()
            else:
                self.i += 1
                self.show_item()

        def show_essay_menu(self):
            self.mode = "essaymenu"
            f = self.clear()
            top = ttk.Frame(f)
            top.pack(fill="x")
            ttk.Label(top, text=EXAM["essay_plural"], font=F["h1"], foreground=HEAD).pack(side="left")
            ttk.Button(top, text="Home", command=self.show_home).pack(side="right")
            self.wlabel(f, EXAM["essay_menu_hint"], fg=MUTED).pack(fill="x", pady=(2, 8))
            tree = ttk.Treeview(f, columns=("id", "prompt"), show="headings", height=10)
            tree.heading("id", text="Essay" if EXAM["key"] == "midterm" else "Question")
            tree.heading("prompt", text="Prompt")
            tree.column("id", width=70, stretch=False)
            tree.column("prompt", width=860)
            for i, e in enumerate(ESSAYS):
                tree.insert("", "end", iid=str(i), values=(e["id"], e["prompt"][:110] + ("..." if len(e["prompt"]) > 110 else "")))
            tree.pack(fill="both", expand=True)

            def go(_=None):
                sel = tree.selection()
                if sel:
                    self.items, self.i = [], 0
                    self.essay_log = []
                    self.show_essay(ESSAYS[int(sel[0])])
            tree.bind("<Double-1>", go)
            ttk.Button(f, text=EXAM["essay_button"], style="Accent.TButton", command=go).pack(anchor="w", pady=10)

        # --- results ---------------------------------------------------------------------------
        def show_results(self):
            self._stop_clock()
            self.mode = "results"
            f = self.clear(scroll=True)
            top = ttk.Frame(f)
            top.pack(fill="x")
            ttk.Label(top, text="Results", font=F["h1"], foreground=HEAD).pack(side="left")
            self.theme_button(top).pack(side="right")
            if self.answered_count:
                pct = round(100 * self.score / self.answered_count)
                ttk.Label(f, text=f"{self.score} / {self.answered_count} answered correctly  ({pct}%)", font=F["h2"]).pack(anchor="w", pady=6)
            mins = (time.time() - self.started) / 60
            ttk.Label(f, text=f"Time: {mins:.1f} minutes" + (f"   (the real exam is {EXAM['minutes']})" if self.exam_end else ""), foreground=MUTED).pack(anchor="w")
            if self.essay_log:
                ttk.Label(f, text=EXAM["essay_plural"] + ": " + ",  ".join(f"{i}: {h}/{t} key points" for i, h, t in self.essay_log),
                          foreground=MUTED).pack(anchor="w")
            weak = []
            sources = {"prof": "Professor's questions", "extra": "Practice questions"}
            for title, stats, names, bad_keys in (("BY SOURCE", getattr(self, "source_stats", {}), sources, None),
                                                  ("BY TOPIC", self.topic_stats, TOPICS, None),
                                                  ("BY SKILL  (red = your weak spots)", self.skill_stats, SKILLS, weak)):
                if not stats:
                    continue
                ttk.Label(f, text=title, foreground=MUTED, font=F["bold"]).pack(anchor="w", pady=(10, 2))
                for key in names:
                    if key not in stats:
                        continue
                    good, total = stats[key]
                    low = good / total < 0.75
                    if low and bad_keys is not None:
                        bad_keys.append(key)
                    tk.Label(f, text=f"{good}/{total}   {names[key][:70]}", font=F["ui"], bg=BG, anchor="w",
                             fg=GOOD if good == total else (BAD if low else TEXT)).pack(fill="x")
            ttk.Label(f, text="MISSED OR SKIPPED  (double-click to open the code in the Code Lab)", foreground=MUTED,
                      font=F["bold"]).pack(anchor="w", pady=(12, 2))
            tree = ttk.Treeview(f, columns=("t", "p"), show="headings", height=8)
            tree.heading("t", text="Question")
            tree.heading("p", text="Prompt")
            tree.column("t", width=110, stretch=False)
            tree.column("p", width=700)
            for idx, q in enumerate(self.missed):
                tree.insert("", "end", iid=str(idx), values=(q["id"], q["prompt"].split("\n")[0][:120]))
            tree.pack(fill="x")

            def open_sel(_=None):
                sel = tree.selection()
                if sel:
                    q = self.missed[int(sel[0])]
                    if q["code"]:
                        self.open_lab(q["code"], q["data"], q["setup"], f"{q['id']}: {q['prompt'].splitlines()[0]}", q, q["id"])
            tree.bind("<Double-1>", open_sel)
            row = ttk.Frame(f)
            row.pack(fill="x", pady=12)
            ttk.Button(row, text="Code Lab on selected", style="Accent.TButton", command=open_sel).pack(side="left")
            if self.missed:
                ttk.Button(row, text="Retry missed questions",
                           command=lambda: self.start_quiz(self.maybe_shuffle(self.missed[:]), "Retry")).pack(side="left", padx=8)
            if weak:
                ttk.Button(row, text="Practice my weak skills",
                           command=lambda: self.start_pool([q for q in BANK if any(k in q["skills"] for k in weak)], "Weak skills")
                           ).pack(side="left")
            ttk.Button(row, text="Home", command=self.show_home).pack(side="right")

        # --- weak spots (saved progress) -------------------------------------------------------
        def show_weak_spots(self):
            self.mode = "weak"
            f = self.clear(scroll=True)
            top = ttk.Frame(f)
            top.pack(fill="x")
            ttk.Label(top, text="Weak Spots", font=F["h1"], foreground=HEAD).pack(side="left")
            ttk.Button(top, text="Home", command=self.show_home).pack(side="right")
            self.theme_button(top).pack(side="right", padx=8)
            tried = {q["id"]: PROGRESS[q["id"]] for q in BANK if isinstance(PROGRESS.get(q["id"]), dict) and PROGRESS[q["id"]].get("tries")}
            if not tried:
                self.wlabel(f, "No history yet. Take a quiz first, then come back here to see your accuracy by topic.", fg=MUTED).pack(fill="x", pady=10)
                return
            self.wlabel(f, f"Your {EXAM['name']} accuracy across all sessions ({sum(r['tries'] for r in tried.values())} answers saved in {PROGRESS_FILE}).",
                        fg=MUTED).pack(fill="x", pady=(2, 6))
            for title, key_of, names in (("BY TOPIC", lambda q: [q["topic"]], TOPICS), ("BY SKILL", lambda q: q["skills"], SKILLS)):
                stats = {}
                for q in BANK:
                    r = tried.get(q["id"])
                    if r:
                        for k in key_of(q):
                            s = stats.setdefault(k, [0, 0])
                            s[0] += r["right"]
                            s[1] += r["tries"]
                ttk.Label(f, text=title + "   (lowest first)", foreground=MUTED, font=F["bold"]).pack(anchor="w", pady=(10, 2))
                for k, (right, n) in sorted(stats.items(), key=lambda kv: kv[1][0] / kv[1][1]):
                    pct = 100 * right / n
                    bar = "#" * int(pct / 5) + "." * (20 - int(pct / 5))
                    tk.Label(f, text=f"{pct:5.1f}%   {bar}   {names[k].split(':')[0][:38]}   ({n} tries)", font=F["code"], bg=BG, anchor="w",
                             fg=GOOD if pct >= 80 else (TEXT if pct >= 60 else BAD)).pack(fill="x")
            wrong = [q for q in BANK if q["id"] in tried and tried[q["id"]].get("last") is False]
            row = ttk.Frame(f)
            row.pack(fill="x", pady=14)
            self.wlabel(f, f"{len(wrong)} question(s) you got wrong the last time you saw them.", fg=MUTED).pack(fill="x")
            if wrong:
                ttk.Button(row, text="Drill those now", style="Accent.TButton",
                           command=lambda: self.start_pool(wrong, "Weak Spots")).pack(side="left")
            ttk.Button(row, text="Reset my saved progress", command=self.reset_progress).pack(side="left", padx=8)

        def reset_progress(self):
            if messagebox.askyesno("Reset progress", f"Erase the saved accuracy and flashcard progress for the {EXAM['name']}?"
                                                     "\n\n(The other exam's progress is kept.)"):
                for item in list(BANK) + list(ESSAYS):
                    PROGRESS.pop(item["id"], None)
                PROGRESS.pop(EXAM["cards_key"], None)
                save_progress(PROGRESS)
                self.show_weak_spots()

        # --- flashcards ------------------------------------------------------------------------
        def show_flashcards(self, only_new=None):
            self.mode = "flash"
            known = known_cards()
            if only_new is None:
                only_new = getattr(self, "fc_only_new", tk.BooleanVar(value=False)).get() if hasattr(self, "fc_only_new") else False
            deck = [(t, d) for t, d in FLASHCARDS if not (only_new and t in known)]
            random.shuffle(deck)
            self.fc_deck, self.fc_i, self.fc_shown, self.fc_missed = deck, 0, False, []
            self.fc_only_new_flag = only_new
            self._draw_flash()

        def _draw_flash(self):
            f = self.clear()
            top = ttk.Frame(f)
            top.pack(fill="x")
            ttk.Label(top, text="Flashcards", font=F["h1"], foreground=HEAD).pack(side="left")
            ttk.Button(top, text="Home", command=self.show_home).pack(side="right")
            self.theme_button(top).pack(side="right", padx=8)
            known = known_cards()
            ttk.Label(f, text=f"{len(known)} of {len(FLASHCARDS)} cards marked as known (saved).   Keys: Space = reveal,  Y = I knew it,  N = not yet",
                      foreground=MUTED).pack(anchor="w", pady=(2, 8))
            var = tk.BooleanVar(value=self.fc_only_new_flag)
            self.fc_only_new = var
            ttk.Checkbutton(f, text="Only cards I haven't mastered", variable=var,
                            command=lambda: self.show_flashcards(only_new=var.get())).pack(anchor="w")
            if self.fc_i >= len(self.fc_deck):
                self.wlabel(f, f"Deck finished!  {len(self.fc_deck) - len(self.fc_missed)} known, {len(self.fc_missed)} to review.",
                            font=F["h2"]).pack(fill="x", pady=20)
                if self.fc_missed:
                    ttk.Button(f, text="Go through the ones I missed", style="Accent.TButton",
                               command=self._flash_retry).pack(anchor="w")
                ttk.Button(f, text="Shuffle and start again", command=lambda: self.show_flashcards(only_new=var.get())).pack(anchor="w", pady=8)
                return
            term, defn = self.fc_deck[self.fc_i]
            self.wlabel(f, f"Card {self.fc_i + 1} of {len(self.fc_deck)}", fg=MUTED).pack(fill="x", pady=(14, 0))
            card = tk.Frame(f, bg=CARD, bd=1, relief="solid", padx=24, pady=26)
            card.pack(fill="x", pady=10)
            self.wrap_labels.append(tk.Label(card, text=term, font=F["h1"], bg=CARD, fg=HEAD, justify="left", anchor="w",
                                             wraplength=dpi(900)))
            self.wrap_labels[-1].pack(fill="x")
            self.fc_def = tk.Label(card, text="(try to say the definition out loud first)", font=F["ui"], bg=CARD, fg=MUTED,
                                   justify="left", anchor="w", wraplength=dpi(900))
            self.fc_def.pack(fill="x", pady=(14, 0))
            self.fc_card_defn = defn
            row = ttk.Frame(f)
            row.pack(fill="x", pady=8)
            self.fc_flip_btn = ttk.Button(row, text="Show the definition  (Space)", style="Accent.TButton", command=self.fc_flip)
            self.fc_flip_btn.pack(side="left")
            self.fc_yes = ttk.Button(row, text="I knew it  (Y)", command=lambda: self.fc_grade(True), state="disabled")
            self.fc_no = ttk.Button(row, text="Not yet  (N)", command=lambda: self.fc_grade(False), state="disabled")
            self.fc_yes.pack(side="left", padx=8)
            self.fc_no.pack(side="left")
            self.fc_shown = False

        def fc_flip(self):
            if self.mode != "flash" or self.fc_i >= len(self.fc_deck) or self.fc_shown:
                return
            self.fc_shown = True
            self.fc_def.configure(text=self.fc_card_defn, fg=TEXT)
            self.fc_yes.configure(state="normal")
            self.fc_no.configure(state="normal")
            self.fc_flip_btn.configure(state="disabled")

        def fc_grade(self, knew):
            if self.mode != "flash" or self.fc_i >= len(self.fc_deck) or not self.fc_shown:
                return
            term = self.fc_deck[self.fc_i][0]
            set_card_known(term, knew)
            if not knew:
                self.fc_missed.append(self.fc_deck[self.fc_i])
            self.fc_i += 1
            self._draw_flash()

        def _flash_retry(self):
            self.fc_deck, self.fc_i, self.fc_missed = self.fc_missed[:], 0, []
            self._draw_flash()

        # --- code lab browser ------------------------------------------------------------------
        def show_lab_browser(self):
            self.mode = "labs"
            f = self.clear()
            top = ttk.Frame(f)
            top.pack(fill="x")
            ttk.Label(top, text="Code Lab", font=F["h1"], foreground=HEAD).pack(side="left")
            ttk.Button(top, text="Home", command=self.show_home).pack(side="right")
            self.wlabel(f, EXAM["lab_hint"], fg=MUTED).pack(fill="x", pady=(2, 8))
            srow = ttk.Frame(f)
            srow.pack(fill="x")
            ttk.Label(srow, text="Filter:").pack(side="left")
            flt = tk.StringVar()
            ttk.Entry(srow, textvariable=flt, width=34, font=F["ui"]).pack(side="left", padx=6)
            tree = ttk.Treeview(f, columns=("id", "prompt", "data", "code"), show="headings")
            for col, w, txt in (("id", 70, "Question"), ("prompt", 380, "Prompt"), ("data", 110, "Dataset"), ("code", 360, "First line of code")):
                tree.heading(col, text=txt)
                tree.column(col, width=w)
            sb = ttk.Scrollbar(f, command=tree.yview)
            tree.configure(yscrollcommand=sb.set)
            sb.pack(side="right", fill="y", pady=8)
            tree.pack(fill="both", expand=True, pady=8)
            qs = [q for q in BANK if q["code"]]

            def fill(*_):
                tree.delete(*tree.get_children())
                needle = flt.get().lower()
                for i, q in enumerate(qs):
                    row = (q["id"], q["prompt"].split("\n")[0][:60], q["data"] or "-", q["code"].split("\n")[0][:60])
                    if needle in " ".join(row).lower() or needle in q["code"].lower():
                        tree.insert("", "end", iid=str(i), values=row)
            flt.trace_add("write", fill)
            fill()

            def go(_=None):
                sel = tree.selection()
                if sel:
                    q = qs[int(sel[0])]
                    self.open_lab(q["code"], q["data"], q["setup"], f"{q['id']}: {q['prompt'].splitlines()[0]}", q, q["id"])
            tree.bind("<Double-1>", go)
            tree.bind("<Return>", go)
            ttk.Button(f, text="Step through the selected code", style="Accent.TButton", command=go).pack(anchor="w")

        # --- playground ------------------------------------------------------------------------
        def show_playground(self):
            self.mode = "playground"
            f = self.clear()
            top = ttk.Frame(f)
            top.pack(fill="x")
            ttk.Label(top, text="Playground", font=F["h1"], foreground=HEAD).pack(side="left")
            ttk.Button(top, text="Home", command=self.show_home).pack(side="right")
            self.theme_button(top).pack(side="right", padx=8)
            self.wlabel(f, EXAM["play_hint"], fg=MUTED).pack(fill="x", pady=(2, 8))
            row = ttk.Frame(f)
            row.pack(fill="x", pady=(0, 6))
            ttk.Label(row, text="df =").pack(side="left")
            ds = ttk.Combobox(row, state="readonly", width=12, values=list(DATA))
            ds.set("megatelco")
            ds.pack(side="left", padx=6)
            ex = ttk.Combobox(row, state="readonly", width=36, values=[n for n, _, _ in LAB_EXAMPLES])
            ex.set("Load an example...")
            ex.pack(side="right")
            box = ttk.Frame(f)
            box.pack(fill="both", expand=True)
            ed = tk.Text(box, font=F["code"], bg=CARD, fg=TEXT, insertbackground=TEXT, relief="solid", bd=1, undo=True,
                         padx=8, pady=6, wrap="none", highlightthickness=0)
            sbar = ttk.Scrollbar(box, command=ed.yview)
            ed.configure(yscrollcommand=sbar.set)
            sbar.pack(side="right", fill="y")
            ed.pack(fill="both", expand=True)
            code_tags(ed)
            ed.insert("1.0", LAB_EXAMPLES[1][2])
            ds.set(LAB_EXAMPLES[1][1])
            pending = []

            def recolor_editor(_=None):
                pending.clear()
                highlight(ed, ed.get("1.0", "end-1c"), 0)

            def schedule(_=None):
                if not pending:
                    pending.append(ed.after(120, recolor_editor))

            def on_tab(_):
                ed.insert("insert", "    ")
                return "break"

            def on_return(_):
                line = ed.get("insert linestart", "insert")
                indent = line[:len(line) - len(line.lstrip())]
                if line.rstrip().endswith(":"):
                    indent += "    "
                ed.insert("insert", "\n" + indent)
                ed.see("insert")
                schedule()
                return "break"

            def load_example(_):
                for name, d, src in LAB_EXAMPLES:
                    if name == ex.get():
                        ed.delete("1.0", "end")
                        ed.insert("1.0", src)
                        ds.set(d)
                        recolor_editor()
            ed.bind("<KeyRelease>", schedule)
            ed.bind("<Tab>", on_tab)
            ed.bind("<Return>", on_return)
            ex.bind("<<ComboboxSelected>>", load_example)
            recolor_editor()

            def run():
                src = ed.get("1.0", "end-1c").strip("\n")
                if src.strip():
                    self.open_lab(src, ds.get(), None, "Playground", None, "playground")
            bar = ttk.Frame(f)
            bar.pack(fill="x", pady=10)
            ttk.Button(bar, text="Step through this code", style="Accent.TButton", command=run).pack(side="left")
            ttk.Label(bar, text="(use the |> button in the Code Lab to jump to the end)", foreground=MUTED).pack(side="left", padx=10)

        def run(self):
            self.root.mainloop()



# ===========================================================================
# Entry point
# ===========================================================================
def entry():
    if sys.version_info < (3, 8):
        print("This trainer needs Python 3.8 or newer. You have " + sys.version.split()[0] + ".")
        return
    if not HAVE_TK:
        print("tkinter isn't available in this Python, so the window can't open. "
              "Reinstall Python from python.org and keep 'tcl/tk and IDLE' ticked.")
        return
    try:
        App().run()
    except tk.TclError as e:
        print(f"The window could not open ({e}).")


if __name__ == "__main__":
    entry()
