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


def us_sentence_length():
    pass


def pol_beliefs_sentence():
    '''
    Create a plot to correlate poltiical beliefs with sentence length
    democrat: percentage of identifiers in the state that are democrat
    '''
    msu = gpd.read_file('data_organized/msu-geo.shp')
    fig, ax = plt.subplots(figsize=(10, 8))
    federal = pd.read_csv('data_organized/federal-stats.csv')
    federal = federal[federal['TYPE OF CRIME'] == 'TOTAL']

    divider = make_axes_locatable(ax)
    cax = divider.append_axes("top", size="5%", pad=0.1)

    msu[msu['year'] == 2010].plot(column='democrat', cmap='Blues', legend=True, axes=None, ax=ax, cax=cax)
    plt.title('Democrat Percentage in 2010')
    plt.tick_params(axis='both',         
                    which='both',    
                    bottom=False,     
                    top=False,
                    left=False,
                    right=False,
                    labelleft=False,      
                    labelbottom=False) 
    msu.boundary.plot(ax=ax, linewidth=1)


    plt.savefig('plots/democrat_map.png')
    plt.close()


def main():
    pol_beliefs_sentence()


if __name__ == '__main__':
    main()

