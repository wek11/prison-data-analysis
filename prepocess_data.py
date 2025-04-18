'''
This file is intended to do the following types of work:
    * download data from APIs  
    * screenscrape data from websites  
    * reduce the size of large datasets to something more manageable  
    * clean data: reduce/rename columns, normalize strings, adjust values  
    * generate data through relatively complicated calculations   
'''
import pandas as pd
# needs java
import pdfplumber as plum
import os
import logging 
# turning desired tables from pdf into csv tables     max stuff
# pdf = "raw_data/State_pdf/ak23.pdf"

# getting rid of annoying warning 
logging.getLogger("pdfminer").setLevel(logging.ERROR)
count = 1
for pdf in os.listdir("raw_data/State_pdf"):
    state_name = pdf[0:2]
    
    with plum.open(f"raw_data/State_pdf/{pdf}") as pdf:
        page = pdf.pages[4]  # page 5 (0-indexed)
        table = page.extract_table(table_settings={"vertical_strategy": "text"})

    df = pd.DataFrame(table[1:len(table) - 1], columns=["TYPE OF CRIME",
                                                        "National N",
                                                        "National %",
                                                        "State N",
                                                        "State %"])
    df.to_csv(f"raw_data/Formated_state_data/{state_name}.csv")









df = pd.read_csv('raw_data/msu-state-data.csv')
print(df.head())

# desired columns = year, st, stateno, state, state_fips, state_icpsr, poptotal, popdensity, 
# popfemale, popmale, pctlatinx, pctwhite, pctblack, pctasian, pctpacific, pctamericanindian, 
# exp_police_protection, exp_public_welfare, exp_salaries_wages, democrat, republican, exp_education, 
# med_spend_total
# All the possible columns we may be interested in using for our data visualizations
df = df[['year', 'st', 'stateno', 'state', 'state_fips', 'state_icpsr', 'poptotal', 'popdensity',
            'popfemale', 'popmale', 'pctlatinx', 'pctwhite', 'pctblack', 'pctasian', 'pctpacific', 
            'pctamericanindian', 'exp_police_protection', 'exp_public_welfare', 'exp_salaries_wages', 
            'exp_education', 'democrat', 'republican', 'med_spend_total']]

df.to_csv('./data_organized/msu-state-data.csv', sep=',', na_rep='NA')


def combine_pmf():
    mfr = pd.read_csv('raw_data/p-male-female-race.csv')
    mf = pd.read_csv('raw_data/p-male-female.csv')
    print(mfr.head())
    print(mf)
