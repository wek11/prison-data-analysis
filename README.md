[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/teJOLcnO)

# IDP Final Project

 We sort through data on prisons in this project and create plots that showcase some of the correlations we discovered that are meaningful in the real world. 

 ## Data Organization

 `data_organized/` contains all of our organized data, along with a [README.md](data_organized/README.md) describing the data and how we organized them

 `plots/` contains all of our plots and plot sketches, along with a [README.md](plots/README.md) describing the different plots, why we chose to make them, and how they help answer our research questions

 `raw_data/` contains all of our raw data before preprocessing it in [preprocess_data.py](prepocess_data.py) as well as a [README.md](raw_data/README.md) describing the specific data we plan to use from the raw data

---

 ## Final Code

 `preprocess_data.py` - This file holds our data preprocessing, which we needed in order to manipulate the datasets and extract what information we needed for the project. A lot of processing went in here to merge the 50 state pdfs into `federal-stats.csv` 
 
 `main.py` - This file is where all of our plotting takes place. Each method creates different plots, and has a docstring to describe its purpose. Call different methods in this file to produce the graphs/the csvs for the graphs.

 In order to run the program to produce the graphs, simply uncomment all the method calls in `main.py` and click run. The order of the method calls first calls the methods needed from `preprocess_data.py`, which grabs data from the csv's in `raw_data/`, processes them into csv's in `data_organized/`, which are then used in `main.py` when creating the plots.

---

## Challenge Tasks 
**New Library**

For this project, we used multiple new libraries that were vital to organizing our data and plotting some of this data. The library used to scrape all the pdfs from the federal sentencing statistics website was `pdfplumber`. It was incredibly useful in reading the pdf data tables, but it took a long time to set the perfect parameters, as it read two different looking tables for each state. The variation in spacing in the two tables forced a lot of trial and error when trying certain parameters. 

The other library used was `plotly.express`, specifically `plotly.graph_objects`. This library was useful in creating interactive bubble maps without having to worry about merging geometry for geopandas dataframes. It also allowed for extensive control of the output of the graphs and made it much easier to convey trends in the graphs. The plotly graphs can be made interactive if the code fig.show is uncommented.

**Multiple Datasets**

 In order to organize `federal-stats.csv`, we had to download and extract over 50 pdfs, where each of the 50 states had a pdf for its sentencing data for 2023. We then had to use `pdfplumber` to convert the tables in these pdf files into dataframes, so we could manipulate them. After doing this, we had to merge every dataframe with one another into a singular large dataframe containing the sentencing data from each of the 50 states. This end result was federal-stats.csv. When making the plots, we also had to figure out how to add geometries for states to msu-state-data.csv and federal-stats.csv while merging them.


