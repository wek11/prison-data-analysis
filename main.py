'''
Create amazing plots in this file. You will read the data from `data_organized` 
(unless your raw data required no reduction, in which case you can read your data from `raw_data`). 
You will do plot-related work such as joins, column filtering, pivots, 
small calculations and other simple organizational work. 
'''
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
import plotly.express as px
import seaborn as sns
import preprocess_data as prep
from mpl_toolkits.axes_grid1 import make_axes_locatable


def prison_population():
    """
    Creates plots that convey basic information about the total prison population
    like race and gender
    """
    male_female_race = pd.read_csv("data_organized/p-male-female-race.csv")
    # masks
    year = male_female_race["year"] == 2022

    # just need this value for %
    total = int(male_female_race[year].iloc[0, 2].replace(",", ""))

    # gender
    only_gender = male_female_race[year].loc[:, ["male", "female"]]
    only_gender["male"] = only_gender["male"].str.replace(",", "").astype(int)
    only_gender["female"] = only_gender["female"].str.replace(",", "").astype(int)

    # Add percentages to labels
    labels = list()
    male_percent = (only_gender.iloc[0, 0] / total) * 100
    female_percent = (only_gender.iloc[0, 1] / total) * 100
    labels.append(round(float(male_percent), 2))
    labels.append(round(float(female_percent), 2))
    labels = [f"{only_gender.columns[i]}: {labels[i]}%" for i in range(2)]
    # plot
    plt.pie(only_gender.iloc[0], labels=labels)
    plt.title("Prison Population by Gender")
    plt.savefig('plots/male_vs_female.png')
    plt.clf()

    # plots for race
    only_race = male_female_race[year].loc[:, ["white", "black", "hispanic", "american-indian", "asian"]]
    only_race = only_race.apply(lambda x: x.str.replace(",", "").astype(int))
    # add percentages to labels
    # for some reason the race total doesn't equal datasets total, so found equivilent total
    total = 1060600
    labels = [(only_race.iloc[0, i] / total) * 100 for i in range(5)]
    labels = [f"{only_race.columns[i]}: {round(float(labels[i]), 2)}%" for i in range(5)]
    # plot 
    plt.pie(only_race.iloc[0], labels=labels)
    plt.title("Prison Population by Race")
    plt.savefig('plots/prison_race_populations.png')
    plt.clf()


def us_sentence_length():
    """
    Creates a plot meant to correlate a states avg sentece length with other factors
    like avg yearly income and federal prison spending
    """
    # Main issue with AVG months that must be disccused
    # WE can use the total [state] mean months BUT this can be a bit of a confounding variable (actually maybe not idk)
    df = pd.read_csv("data_organized/federal-stats.csv")
    df = df.loc[df["TYPE OF CRIME"] == "TOTAL", ["Mean Months", "state"]]
    print(df)
    print(len(df))


def pol_map(fig, ax, party='democrat'):
    '''
    Create a map of the US showing the percentage of democrat identifiers in each state
    party: 'democrat' or 'republican'
    '''
    color = 'Blues' if party == 'democrat' else 'Reds'
    msu = gpd.read_file('data_organized/msu-geo.shp')
    msu = msu[msu['year'] == 2010]
    msu.plot(column=party, cmap=color, legend=False, ax=ax)

    # Add state borders
    msu.boundary.plot(ax=ax, linewidth=1, color='black')

    # Create colorbar with the same height as the plot
    divider = make_axes_locatable(ax)
    cax = divider.append_axes("right", size="7%", pad=.5)
    sm = plt.cm.ScalarMappable(cmap=color, norm=plt.Normalize(vmin=0, vmax=1))
    sm._A = []
    cbar = fig.colorbar(sm, cax=cax)

    # Titles and labels
    cbar.set_label('Democrat Percentage', loc='center', fontsize=12)
    ax.set_title('Democrat Percentage in 2010', loc='center', fontsize=20)
    ax.set_axis_off()


def sentence_map(fig, ax, color='Blues'):
    '''
    Create a map of the US showing the average sentence length in months
    '''
    federal = pd.read_csv('data_organized/federal-stats.csv')
    federal = federal[federal['TYPE OF CRIME'] == 'TOTAL']

    # Convert 'Mean Months' to numeric because pandas reads it as a string for some reason
    federal['Mean Months'] = pd.to_numeric(federal['Mean Months'], errors='coerce')

    federal = prep.add_geometries(federal)
    federal.plot(column='Mean Months', ax=ax, cmap=color, legend=False)

    # Add state borders
    federal.boundary.plot(ax=ax, linewidth=1, color='black')

    # Add colorbar for sentence length
    divider = make_axes_locatable(ax)
    cax = divider.append_axes("right", size="7%", pad=.5)
    sm = plt.cm.ScalarMappable(cmap=color, norm=plt.Normalize(
        vmin=federal['Mean Months'].min(), vmax=federal['Mean Months'].max()))
    sm._A = []
    cbar = fig.colorbar(sm, cax=cax)

    # Titles and labels
    cbar.set_label('Average Sentence Length (Months)', loc='center', fontsize=12)
    ax.set_title('Average Sentence Length by State', loc='center', fontsize=20)
    ax.set_axis_off()


def pol_beliefs_sentence(party='democrat', color='Greys'):
    '''
    Create a plot to correlate poltiical beliefs with sentence length
    democrat: percentage of identifiers in the state that are democrat
    '''
    fig, (ax1, ax2) = plt.subplots(2, figsize=(16, 16))
    pol_map(fig, ax1, party=party)
    sentence_map(fig, ax2, color=color)

    plt.savefig(f'plots/{party}_sentence.png')
    plt.close()


def main():
    # pol_beliefs_sentence()
    # prison_population()
    us_sentence_length()
    print("Finished")


if __name__ == '__main__':
    main()

    """
    # example code 
    data = {
        "state": ["CA", "TX", "NY", "FL", "IL"],
        "value": [400, 350, 300, 280, 260],
        "lat": [36.7783, 31.9686, 40.7128, 27.9944, 40.6331],
        "lon": [-119.4179, -99.9018, -74.0060, -81.7603, -89.3985]
    }

    df = pd.DataFrame(data)

    # Create bubble map
    fig = px.scatter_geo(df,
                        lat='lat',
                        lon='lon',
                        scope='usa',
                        size='value',
                        text='state',
                        projection='albers usa',
                        title='US State Bubble Map',
                        template='plotly_white')

    fig.show()
    """