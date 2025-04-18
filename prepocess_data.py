'''
This file is intended to do the following types of work:
    * download data from APIs  
    * screenscrape data from websites  
    * reduce the size of large datasets to something more manageable  
    * clean data: reduce/rename columns, normalize strings, adjust values  
    * generate data through relatively complicated calculations   
'''
import pandas as pd
import tabula as tb

# turning desired tables from pdf into csv tables     max stuff
# tb.convert_into("test.pdf", "output.csv", output_format="csv", pages='all')


def reduce_msu():
    df = pd.read_csv('raw_data/msu-state-data.csv')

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
