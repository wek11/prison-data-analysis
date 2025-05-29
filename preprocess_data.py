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
import geopandas as gpd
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
            table2 = page2.extract_table(table_settings={"text_x_tolerance": 2.2, 
                                                         "vertical_strategy": 
                                                         "text"})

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

    # creating the same csv but taking away immigration so it will stop skewing the data    NAW
    # N mean months
    # N median
    # N total
    # state mean 
    # state median


def reduce_msu():
    '''
    Reads the msu data from the csv and reduces it to the columns we want and rows we want, 
    then saves it to a new csv file
    '''
    df = pd.read_csv('raw_data/msu-state-data.csv', low_memory=False)
    # pg 23
    df = df[['year', 'st', 'stateno', 'state', 'private.pop', 'sumcontributions', 'poptotal',  
             'democrat', 'republican', 'rviol', 'hincomemed', 'exp_correction', 'jprison_totalrt'
             ]]

    # df = df[df['year'] >= 2000]

    df.to_csv('./data_organized/msu-state-data.csv', sep=',', na_rep='NA')


def geo_msu():
    '''
    Adds geometries to the msu-state-data.csv file and saves it as a shapefile
    '''
    msu = pd.read_csv('data_organized/msu-state-data.csv')
    msu['med_spend_total'] = msu['med_spend_total'] / 1000
    msu['exp_public_welfare'] = msu['exp_public_welfare'] / 1000
    msu = add_geometries(msu)
    geomsu = gpd.GeoDataFrame(msu, geometry='geometry', crs="ESRI:102003")
    geomsu.to_file('./data_organized/msu-geo.shp')


def add_geometries(df, col='state', index=False):
    '''
    Adds geometries to a given dataframe corresponding to the state column
    '''
    us_plot = create_us_plot()
    us_plot = us_plot[['state', 'geometry']]
    if not index:
        df[col] = df[col].str.upper()
        df = pd.merge(df, us_plot, left_on=col, right_on='state', how='left')
    else:
        df = pd.merge(df, us_plot, left_on=df.index, right_on='state', how='left')

    return gpd.GeoDataFrame(df, geometry='geometry', crs="ESRI:102003")


def translate_geometries(df, x, y, scale, rotate):
    '''
    Translates, scales, and rotates the geometries in a GeoDataFrame; used to adjust the 
    maps of Alaska and Hawaii
    '''
    df.loc[:, "geometry"] = df.geometry.translate(yoff=y, xoff=x)
    center = df.dissolve().centroid.iloc[0]
    df.loc[:, "geometry"] = df.geometry.scale(xfact=scale, yfact=scale, origin=center)
    df.loc[:, "geometry"] = df.geometry.rotate(rotate, origin=center)
    return df


def adjust_maps(df):
    '''
    Method to adjust the geometries of the Alaska and Hawaii to fit the map projection
    '''
    df_main_land = df[~df.STATEFP.isin(["02", "15"])]
    df_alaska = df[df.STATEFP == "02"]
    df_hawaii = df[df.STATEFP == "15"]

    df_alaska = translate_geometries(df_alaska, 1300000, -4900000, 0.5, 32)
    df_hawaii = translate_geometries(df_hawaii, 5400000, -1500000, 1, 24)

    return pd.concat([df_main_land, df_alaska, df_hawaii])


def create_us_plot():
    '''
    Method to create the US plot with the geometries of the states
    Uses the US Census Bureau's shapefile for states and adjusts the geometries
    '''
    states = gpd.read_file("cb_2018_us_state_500k/")
    states = states[~states.STATEFP.isin(["72", "69", "60", "66", "78"])]
    states = states.to_crs("ESRI:102003")
    states = adjust_maps(states)
    states = states.rename(columns={'STUSPS': 'state'})
    return states