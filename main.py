'''
Create amazing plots in this file. You will read the data from `data_organized` 
(unless your raw data required no reduction, in which case you can read your data from `raw_data`). 
You will do plot-related work such as joins, column filtering, pivots, 
small calculations and other simple organizational work. 
'''
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
import seaborn as sns
import preprocess_data as prep
from mpl_toolkits.axes_grid1 import make_axes_locatable


def prison_poputlation():
    """
    Creates plots that convey basic information about the total prison population
    like race and gender
    """
    male_female_race = pd.read_csv("data_organized/p-male-female-race.csv")
    # masks
    year = male_female_race["year"] == 2022

    # plot for gender
    only_gender = male_female_race[year].loc[:, ["male", "female"]]
    only_gender["male"] = only_gender["male"].str.replace(",", "").astype(int)
    only_gender["female"] = only_gender["female"].str.replace(",", "").astype(int)
    plt.pie(only_gender.iloc[0], labels=only_gender.columns)
    plt.title("Prison Gender Population")
    plt.savefig('plots/male_vs_female.png')


def us_sentence_length():
    """
    Creates a plot meant to correlate a states avg sentece length with other factors
    like avg yearly income and federal prison spending
    """
    pass


def pol_beliefs_sentence():
    '''
    Create a plot to correlate poltiical beliefs with sentence length
    democrat: percentage of identifiers in the state that are democrat
    '''
    msu = gpd.read_file('data_organized/msu-geo.shp')
    fig, ax = plt.subplots(1, figsize=(12, 12))
    federal = pd.read_csv('data_organized/federal-stats.csv')
    federal = federal[federal['TYPE OF CRIME'] == 'TOTAL']

    divider = make_axes_locatable(ax)
    cax = divider.append_axes("right", size="10%", pad=0.1)

    msu[msu['year'] == 2010].plot(column='democrat', cmap='Blues', legend=True, ax=ax, cax=cax)
    plt.title('Democrat Percentage in 2010')
    '''
    plt.tick_params(axis='both',         
                    which='both',    
                    bottom=False,     
                    top=False,
                    left=False,
                    right=False,
                    labelleft=False,      
                    labelbottom=False) 
    msu.boundary.plot(ax=ax, linewidth=1)
    '''


    plt.savefig('plots/democrat_map.png')
    plt.close()


def main():
    # pol_beliefs_sentence()
    prison_poputlation()
    print("Finished")


if __name__ == '__main__':
    main()

