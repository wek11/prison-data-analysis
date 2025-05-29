'''
Create amazing plots in this file. You will read the data from `data_organized` 
(unless your raw data required no reduction, in which case you can read your data from `raw_data`). 
You will do plot-related work such as joins, column filtering, pivots, 
small calculations and other simple organizational work. 
'''
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import seaborn as sns
import preprocess_data as prep
from mpl_toolkits.axes_grid1 import make_axes_locatable


def prison_population():
    """
    Creates plots that convey basic information about the total prison population
    like race and gender and saves them as png files named 'male_vs_female.png' and 
    'prison_race_populations.png'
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
    Creates three plots meant to correlate a states avg sentece length with other factors
    like avg yearly income and federal prison spending and saves them as png files named
    'Average Sentence Length and Income by State.png',
    'Average Sentence Length and Prison Spending by State.png', and
    'Average Sentence Length and prison spending per capita by State.png'
    """
    # Main issue with AVG months that must be disccused
    # WE can use the total [state] mean months BUT this can be a bit of a confounding variable
    sentencing = pd.read_csv("data_organized/federal-stats.csv")
    # For some reason, no matter how much you filter this data set you will always get
    # more values than expected, so that is why so many things are averaged out
    msu = pd.read_csv('data_organized/msu-state-data.csv')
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
    # seting up DFs 
    # want latest year - closest to current median + get rid of DC
    mask = (msu["st"] != "DC") | (msu["year"] == "2019")
    housing_income_median = msu.loc[mask, ["hincomemed", "st"]].dropna()
    # housing_income_median_mean = himm
    himm = housing_income_median.groupby("st").mean()
    himm = himm.reset_index()

    mask = (msu["st"] != "DC") | (msu["year"] == "2016")
    state_spending = msu.loc[mask, ["exp_correction", "st"]].dropna()
    state_spending = state_spending.groupby("st").mean()
    state_spending = state_spending.reset_index()
    # state spending porpotionate to total prison population (per total inmates)
    (msu["st"] != "DC") & (msu["year"] == "2010")
    df = msu.loc[mask, ["jprison_totalrt", "poptotal", "st"]].dropna()
    # this is to make it actually equivilent to inmate population not "per 100,000 population

    inmates = df.groupby("st")["jprison_totalrt"].mean()
    total_pop = df.groupby("st")["poptotal"].mean()
    total_inmates = (inmates * total_pop) / 100000
    total_inmates = total_inmates.reset_index()
    total_inmates.columns = ["state", "total inmates"]
    # print(total_inmates)
    state_spending["spending capita"] = state_spending["exp_correction"] / total_inmates["total inmates"]

    sentencing = sentencing.loc[sentencing["TYPE OF CRIME"] == "TOTAL", ["Mean Months", "state"]]
    # raise to upper case for plotly
    sentencing['state'] = sentencing['state'].str.upper()
    sentencing["Mean Months"] = sentencing["Mean Months"].astype(int)

    # Create the figure
    fig = go.Figure()

    # Average Prison Sentence
    fig.add_trace(go.Scattergeo(
        locations=sentencing['state'],
        locationmode='USA-states',
        marker=dict(
            size=sentencing['Mean Months'],  # Adjust divisor to scale bubbles
            color='red',
            opacity=0.4,
            line=dict(width=0)
        ),
        text=sentencing['Mean Months'].astype(str) + " mo",
        name='Avg Sentence Length',
        mode='markers+text',  # SHOW text labels
        textposition='top center',  
        textfont=dict(
            size=15,
            color="black"
        ),
        hovertext=sentencing['state'] + ': ' + sentencing['Mean Months'].astype(str) + ' months',
        hoverinfo='text'
    ))

    # Average Income
    fig.add_trace(go.Scattergeo(
        locations=himm['st'],
        locationmode='USA-states',
        marker=dict(
            size=himm['hincomemed'] / 1000,  # Adjust divisor to scale bubbles
            color='blue',
            opacity=0.4,
            line=dict(width=0)
        ),
        text='$' + himm['hincomemed'].astype(int).astype(str),
        name='Avg Income',
        hovertext=himm['st'] + ': $' + himm['hincomemed'].astype(int).astype(str),
        hoverinfo='text'
    ))

    # Set layout and map options
    fig.update_layout(
        title=dict(text='Average Sentence Length and Income by State', font=dict(size=50)),
        geo=dict(
            scope='usa',
            projection=go.layout.geo.Projection(type='albers usa'),
            showland=True,
            landcolor='lightgray',
        ),
        legend=dict(
            font=dict(
                size=35,         # ✅ increase font size here
            ), 
            x=0.8, 
            y=0.9
        )
    )

    # fig.show() uncomment for "interactive" map
    # purple = overlap, scale would basically be $1000 = 1 month
    fig.write_image("plots/Average Sentence Length and Income by State.png", width=2400, height=1600)

    # Now this plot will factor in prison spending
    fig.data = fig.data[:1]  # Keeps only first trace
    fig.add_trace(go.Scattergeo(
        locations=state_spending['st'],
        locationmode='USA-states',
        marker=dict(
            size=state_spending['exp_correction'] / 10000,  # Adjust divisor to scale bubbles
            color='blue',
            opacity=0.4,
            line=dict(width=0)
        ),
        text='$' + state_spending['exp_correction'].astype(int).astype(str),
        name='State Spending',
        hovertext=state_spending['st'] + ': $' + state_spending['exp_correction'].astype(int).astype(str),
        hoverinfo='text'
    ))

    fig.update_layout(
        title=dict(text='Average Sentence Length and Prison Spending by State', font=dict(size=50)),
        geo=dict(
            scope='usa',
            projection=go.layout.geo.Projection(type='albers usa'),
            showland=True,
            landcolor='lightgray',
        ),
        legend=dict(x=0.8, y=0.9)
    )

    # fig.show()
    fig.write_image("plots/Average Sentence Length and Prison Spending by State.png", width=2400, height=1600)

    # Now this plot will factor in prison spending per capita
    fig.data = fig.data[:1]  # Keeps only first trace
    fig.add_trace(go.Scattergeo(
        locations=state_spending['st'],
        locationmode='USA-states',
        marker=dict(
            size=state_spending['spending capita'],  # Adjust divisor to scale bubbles
            color='blue',
            opacity=0.4,
            line=dict(width=0)
        ),
        text='$' + state_spending['spending capita'].astype(int).astype(str),
        name='State Spending per Capita',
        hovertext=state_spending['st'] + ': $' + state_spending['spending capita'].astype(int).astype(str),
        hoverinfo='text'
    ))

    fig.update_layout(
        title=dict(text='Average Sentence Length and Prison Spending per Capita by State', 
                   font=dict(size=50)),
        geo=dict(
            scope='usa',
            projection=go.layout.geo.Projection(type='albers usa'),
            showland=True,
            landcolor='lightgray',
        ),
        legend=dict(x=0.8, y=0.9)
    )
    fig.show()
    fig.write_image("plots/Average Sentence Length and prison spending per capita by State.png", 
                    width=2400, 
                    height=1600)


def map_with_colorbar(fig, ax, data, column, vmin=None, vmax=None, cmap='Greys', title='', cbar_label=''):
    '''
    Helper method to create a geospatial map with a colorbar.
    Parameters:
        fig: The figure object to plot on.
        ax: The axes object to plot on.
        data: A GeoDataFrame containing the data to plot.
        column: The column to use for coloring.
        vmin: Minimum value for the color scale (default is None, which uses the min of the column).
        vmax: Maximum value for the color scale (default is None, which uses the max of the column).
        cmap: Colormap to use for the map (default is 'Greys').
        title: Title of the plot (default is empty).
        cbar_label: Label for the colorbar (default is empty).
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


def pol_beliefs_sentence(party='democrat'):
    '''
    Create a scatter plot with the percentage of a certain partys identifiers in each state vs
    the average sentence length in months for crimes in that state and saves plot as a png file named as 
    '{party}_sentence_scatter.png'
    Parameters:
        party: either 'democrat' or 'republican'
    '''
    msu = gpd.read_file('data_organized/msu-geo.shp')
    msu = msu[msu['year'] == 2010]

    federal = pd.read_csv('data_organized/federal-stats.csv')
    federal = federal.loc[federal['TYPE OF CRIME'] == 'TOTAL', ['Mean Months', 'state']]
    federal['Mean Months'] = pd.to_numeric(federal['Mean Months'], errors='coerce')
    federal['state'] = federal['state'].str.upper()

    msu = msu.merge(federal, left_on='st', right_on='state')

    # Create the scatter plot
    scatter = sns.relplot(data=msu, x=party, y='Mean Months', kind='scatter',
                          height=10, aspect=1.5, color='blue', markers=True)

    ax = scatter.ax

    # Plot the regression line
    sns.regplot(data=msu, x=party, y='Mean Months', ax=ax, scatter=False, color='red')

    # Label each point
    for state in range(len(msu)):
        ax.text(msu[party].iloc[state], msu['Mean Months'].iloc[state],
                msu['st'].iloc[state], fontsize=9, ha='right', va='bottom')

    ax.set_title(f'Political Beliefs vs Sentence Length ({party.capitalize()})', fontsize=16)
    ax.set_xlabel(f'Percentage of {party.capitalize()} Identifiers (%)', fontsize=14)
    ax.set_ylabel('Average Sentence Length (Months)', fontsize=14)
    ax.grid(True)

    plt.tight_layout()
    plt.savefig(f'plots/{party}_sentence_scatter.png')
    plt.close()


def private_contributions():
    '''
    Creates a plot to show the highest recorded prison population since 1990 vs 
    the sum of contributions by private prison companies to state office campaigns since 1986
    and saves it as a png file named 'private_pop_con.png'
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
    plt.close()


def sentence_violent_crimes():
    '''
    Creates two plots to show the average violent crime sentence length for each 
    state vs the rate of violent crimes per 100k people and saves them as png files named
    'violent_crimes.png' and 'sentence_rate.png'
    '''
    fig, ax = plt.subplots(figsize=(10, 8))

    # Create the first plot for violent crime rates
    msu = pd.read_csv('data_organized/msu-state-data.csv')
    msu = msu.groupby('st')['rviol'].mean()
    msu = prep.add_geometries(msu, index=True)
    map_with_colorbar(fig, ax, msu, 'rviol', title='Violent Crime Rate by State',
                      cbar_label='Violent Crime Rate (per 100k people)', cmap='BuPu')

    plt.savefig('plots/violent_crimes.png')
    plt.close()

    fig, ax = plt.subplots(figsize=(10, 8))

    # Create the second plot for average sentence length
    # don't just do avg months, do avg of violent crimes 
    # Assualt, Kidnapping, Manslaughter, Murder, Robbery, Sexual Abuse, Stalking/Harassing
    federal = pd.read_csv('data_organized/federal-stats.csv')
    # all the masks
    assualt = federal['TYPE OF CRIME'] == 'Assault'
    kidnapping = federal['TYPE OF CRIME'] == 'Kidnapping'
    manslaughter = federal['TYPE OF CRIME'] == 'Manslaughter'
    murder = federal['TYPE OF CRIME'] == 'Murder'
    robbery = federal['TYPE OF CRIME'] == 'Robbery'
    abuse = (federal['TYPE OF CRIME'] == 'Obscenity/Other Sex Offenses') | \
            (federal['TYPE OF CRIME'] == 'Sexual Abuse')
    stalk = federal['TYPE OF CRIME'] == 'Stalking/Harassing'
    federal = federal[assualt | kidnapping | manslaughter | murder | robbery | abuse | stalk]

    # calculate new totals / mean 
    federal["State N"] = federal["State N"].str.replace(",", "").astype(int)
    federal["Mean Months"] = federal["Mean Months"].str.replace("--", "0").astype(int)
    df = pd.DataFrame()
    df["total"] = federal.groupby("state")["State N"].sum()
    # add weight to setences by number of people
    federal["weighted months"] = federal["State N"] * federal["Mean Months"]

    df["total months"] = federal.groupby("state")["weighted months"].sum()
    df["Mean Months"] = df["total months"] / df["total"]
    df = df.reset_index()

    # df['Mean Months'] = pd.to_numeric(df['Mean Months'], errors='coerce')
    df = prep.add_geometries(df)
    map_with_colorbar(fig, ax, df, 'Mean Months', title='Average Violent Crime Sentence Length by State',
                      cbar_label='Average Sentence Length (Months)', cmap='OrRd')

    plt.savefig('plots/sentence_rate.png')
    plt.close()


def run_preprocess():
    '''
    Runs the preprocess_data.py file to ensure all data is ready for plotting
    '''
    prep.reduce_msu()
    prep.geo_msu()
    prep.reduce_pdfs()
    print("Preprocessing complete.")


def main():
    # Run the preprocessing step to ensure all data is ready for plotting (optional if no changes made)
    run_preprocess()

    # Create the plots
    pol_beliefs_sentence(party='republican')  # Party can be 'democrat' or 'republican'
    pol_beliefs_sentence(party='democrat')
    prison_population()
    us_sentence_length()
    private_contributions()
    sentence_violent_crimes()

    print("Finished")


if __name__ == '__main__':
    main()