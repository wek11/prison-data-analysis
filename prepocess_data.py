'''
This file is intended to do the following types of work:
    * download data from APIs  
    * screenscrape data from websites  
    * reduce the size of large datasets to something more manageable  
    * clean data: reduce/rename columns, normalize strings, adjust values  
    * generate data through relatively complicated calculations   
'''
import pandas as pd
import pdfplumber as plum
import os
import logging 
# getting rid of annoying warning 
logging.getLogger("pdfminer").setLevel(logging.ERROR)


def reduce_pdfs():
    """
    Retrieves all desired tables from all 50 states pngs
    Returns one full csv with all the federal statistics
    """
    all_dfs = []
    for pdf in os.listdir("raw_data/State_pdf"):
        state_name = pdf[0:2]
        # open state pdfs and scan them properly
        with plum.open(f"raw_data/State_pdf/{pdf}") as pdf:
            # first desired table
            page1 = pdf.pages[4]  # page 5 (0-indexed)
            table1 = page1.extract_table(table_settings={"vertical_strategy": "text"})

            # second desired table
            page2 = pdf.pages[12]  # page 5 (0-indexed)
            table2 = page2.extract_table(table_settings={"text_x_tolerance": 2.2, "vertical_strategy": "text"})

        # create dataframes
        df1 = pd.DataFrame(table1[1:len(table1) - 1], columns=["TYPE OF CRIME", 
                                                            "National N",
                                                            "National %",
                                                            "State N",
                                                            "State %"])

        df2 = pd.DataFrame(table2[1:len(table2) - 1], columns=["TYPE OF CRIME", 
                                                            "National Mean Months", 
                                                            "National Median Months",
                                                            "National N",
                                                            "Mean Months",
                                                            "Median Months",
                                                            "State N"])

        # joining tables into one
        df1.drop(columns=["National N", "State N"])
        final = pd.merge(df1, df2, on="TYPE OF CRIME", how="left")
        # clean up tables
        final = final.drop(columns=["National N_y", "State N_y"])
        final.rename(columns={"National N_x": "National N", "State N_x": "State N"}, inplace=True)
        # add state colunm and values
        final["State"] = state_name
        final.to_csv(f"raw_data/Formatted_state_data/{state_name}.csv")
        all_dfs.append(final)
    # Create the combined csv with all the data 
    combined_data = pd.concat(all_dfs, ignore_index=True)
    combined_data.to_csv("data_organized/federal-stats.csv")


def add_state_geometry(df):
    """
    Takes a dataframe and adds all the state geometry
    Will do all 50 states not just desired states
    """
    

def reduce_msu():
    """
    Reduces the MSU state data
    """
    df = pd.read_csv('raw_data/msu-state-data.csv', low_memory=False)
    print(df.head())

    # desired columns = 'year', 'st', 'stateno', 'state', 'private.pop', 'sumcontributions', 'poptotal', 
    #                   'popdensity', 'popfemale', 'popmale', 'pctlatinx', 'pctwhite', 'pctblack', 'pctasian', 
    #                   'pctpacific', 'pctamericanindian', 'exp_police_protection', 'exp_public_welfare', 
    #                   'exp_salaries_wages', 'exp_education', 'democrat', 'republican', 'med_spend_total', 
    #                   'rviol', 'prison_blkrt',
    # All the possible columns we may be interested in using for our data visualizations
    df = df[['year', 'st', 'stateno', 'state', 'private.pop', 'sumcontributions', 'poptotal', 'popdensity',
             'popfemale', 'popmale', 'pctlatinx', 'pctwhite', 'pctblack', 'pctasian', 'pctpacific', 
             'pctamericanindian', 'exp_police_protection', 'exp_public_welfare', 'exp_salaries_wages', 
             'exp_education', 'democrat', 'republican', 'med_spend_total', 'rviol', 'prison_blkrt',
             ]]

    df.to_csv('./data_organized/msu-state-data.csv', sep=',', na_rep='NA')
