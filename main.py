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
    # WE can use the total [state] mean months BUT this can be a bit of a confounding variable
    sentencing = pd.read_csv("data_organized/federal-stats.csv")
    msu = pd.read_csv('data_organized/msu-geo.shp')
    """
    # take out immigration so the data is less skewed
    immigration = df.loc[df["TYPE OF CRIME"] == "Immigration", :]
    df = df.loc[(df["TYPE OF CRIME"] != "Immigration") & (df["TYPE OF CRIME"] != "TOTAL"), :]

    df["State N"] = df["State N"].fillna(0)
    df["State N"] = df["State N"].astype(str).str.replace(",", "")
    df["State N"] = pd.to_numeric(df['State N'])

    # state totals
    new_state_totals = df.groupby("state")["State N"].sum()
    print(new_state_totals)
    # mean total 
    mean_total = 
    """

    sentencing = sentencing.loc[df["TYPE OF CRIME"] == "TOTAL", ["Mean Months", "state"]]
    # raise to upper case for plotly
    sentencing['state'] = sentencing['state'].str.upper()
    sentencing["Mean Months"] = sentencing["Mean Months"].astype(int)

    fig = px.scatter_geo(sentencing,
                         locations='state',                # State abbreviations (e.g., 'IA', 'TX', etc.)
                         locationmode='USA-states',        # Tells Plotly we're using US state codes
                         scope='usa',                      # Limits map to USA
                         size='Mean Months',               # Bubble size
                         hover_name='state',               # What shows up on hover
                         projection='albers usa',          # Best for USA maps
                         title='Average Prison Sentence Length (Months) by State',
                         size_max=80,
                         text='Mean Months'
                         )

    fig.show()
    

def map_with_colorbar(fig, ax, data, column, vmin=None, vmax=None, cmap='Greys', title='', cbar_label=''):
    '''
    
    '''
    if vmin is None:
        vmin = data[column].min()
        vmax = data[column].max()

    data.plot(column=column, cmap=cmap, legend=False, ax=ax)

    # Add state borders
    data.boundary.plot(ax=ax, linewidth=1, color='black')

    # Create colorbar with the same height as the plot
    divider = make_axes_locatable(ax)
    cax = divider.append_axes("right", size="7%", pad=.5)
    sm = plt.cm.ScalarMappable(cmap=cmap, norm=plt.Normalize(vmin=vmin, vmax=vmax))
    sm._A = []
    cbar = fig.colorbar(sm, cax=cax)

    # Titles and labels
    cbar.set_label(cbar_label, loc='center', fontsize=12)
    ax.set_title(title, loc='center', fontsize=20)
    ax.set_axis_off()


def pol_map(fig, ax, party='democrat'):
    '''
    Create a map of the US showing the percentage of democrat identifiers in each state
    party: 'democrat' or 'republican'
    '''
    cmap = 'Blues' if party == 'democrat' else 'Reds'
    msu = gpd.read_file('data_organized/msu-geo.shp')
    msu = msu[msu['year'] == 2010]
    map_with_colorbar(fig, ax, msu, party, cmap=cmap, vmin=0, vmax=1,
                      title=f'Percentage of {party.capitalize()} Identifiers by State',
                      cbar_label=f'Percentage of {party.capitalize()} Identifiers (%)')


def sentence_map(fig, ax, color='Greys'):
    '''
    Create a map of the US showing the average sentence length in months
    '''
    federal = pd.read_csv('data_organized/federal-stats.csv')
    federal = federal[federal['TYPE OF CRIME'] == 'TOTAL']

    # Convert 'Mean Months' to numeric because pandas reads it as a string for some reason
    federal['Mean Months'] = pd.to_numeric(federal['Mean Months'], errors='coerce')

    federal = prep.add_geometries(federal)
    map_with_colorbar(fig, ax, federal, 'Mean Months', cmap=color,
                      title='Average Sentence Length by State',
                      cbar_label='Average Sentence Length (Months)')


def pol_beliefs_sentence(party='democrat'):
    '''
    Create a plot to correlate poltiical beliefs with sentence length
    democrat: percentage of identifiers in the state that are democrat
    '''
    msu = gpd.read_file('data_organized/msu-geo.shp')
    msu = msu[msu['year'] == 2010]

    federal = pd.read_csv('data_organized/federal-stats.csv')
    federal = federal.loc[federal['TYPE OF CRIME'] == 'TOTAL', ['Mean Months', 'state']]
    federal['Mean Months'] = pd.to_numeric(federal['Mean Months'], errors='coerce')
    federal['state'] = federal['state'].str.upper()
    
    msu = msu.merge(federal, left_on='st', right_on='state')

    scatter = sns.relplot(data=msu, x='democrat', y='Mean Months', kind='scatter',
                          height=10, aspect=1.5, color='blue', markers=True)
    
    ax = scatter.ax
    # Label each point
    for state in range(len(msu)):
        ax.text(msu['democrat'].iloc[state], msu['Mean Months'].iloc[state],
                msu['st'].iloc[state], fontsize=9, ha='right', va='bottom')
    
    ax.set_title(f'Political Beliefs vs Sentence Length ({party.capitalize()})', fontsize=16)
    ax.set_xlabel('Percentage of Democrat Identifiers (%)', fontsize=14)
    ax.set_ylabel('Average Sentence Length (Months)', fontsize=14)
    ax.grid(True)

    plt.tight_layout()
    plt.savefig(f'plots/{party}_sentence_scatter.png')


def private_contributions():
    '''
    Private prison population vs contributions by private prison companies to the state
    '''
    msu = pd.read_csv('data_organized/msu-state-data.csv')
    msu = msu[msu['st'] != 'DC']
    msu = msu.groupby('st').agg({'private.pop': 'max', 'sumcontributions': 'sum'})
    msu = msu.loc[msu.nlargest(20, 'sumcontributions').index]
    msu['sumcontributions'] = msu['sumcontributions'] / 1000

    sns.set_theme(style="whitegrid")
    fig, (ax1, ax2) = plt.subplots(ncols=2, figsize=(14, 7), sharey=True, gridspec_kw={'wspace': 0})

    sns.barplot(data=msu, y=msu.index, x='sumcontributions', ax=ax2, orient='horizontal')
    ax2.yaxis.set_label_position('right')
    ax2.tick_params(axis='y', labelright=True, right=True)
    ax2.set_title('Sum of Contributions by Private Prisons to Campaigns (since 1986)', loc='left')
    ax2.set_xlabel('Total Contributions (in thousands of dollars)')
    
    sns.barplot(data=msu, y=msu.index, x='private.pop', ax=ax1, orient='horizontal')
    ax1.invert_xaxis()
    ax1.tick_params(labelleft=False, left=False)
    ax1.set_ylabel('')
    ax1.set_title('Highest Recorded Private Prison Population (since 1990) vs. ', loc='right')
    ax1.set_xlabel('Private Prison Population')

    plt.tight_layout()
    plt.savefig('plots/private_pop_con.png')


def sentence_violent_crimes():
    '''
    Create a plot to show the average sentence length for each 
    state vs the rate of violent crimes per 100k people
    '''
    fig, (ax1, ax2) = plt.subplots(ncols=2, figsize=(20, 8))

    # Create the first plot for violent crime rates
    msu = pd.read_csv('data_organized/msu-state-data.csv')
    msu = msu.groupby('st')['rviol'].mean()
    msu = prep.add_geometries(msu, index=True)
    map_with_colorbar(fig, ax1, msu, 'rviol', title='Violent Crime Rate by State',
                      cbar_label='Violent Crime Rate (per 100k people)', cmap='BuPu')
    
    # Create the second plot for average sentence length
    federal = pd.read_csv('data_organized/federal-stats.csv')
    federal = federal[federal['TYPE OF CRIME'] == 'TOTAL']
    federal['Mean Months'] = pd.to_numeric(federal['Mean Months'], errors='coerce')
    federal = prep.add_geometries(federal)
    map_with_colorbar(fig, ax2, federal, 'Mean Months', title='Average Sentence Length by State',
                      cbar_label='Average Sentence Length (Months)', cmap='OrRd')
    
    plt.savefig('plots/sentence_violent_crimes.png')


def main():
    # pol_beliefs_sentence()
    # prison_population()
    # us_sentence_length()
    # private_contributions()
    sentence_violent_crimes()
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