This will contain data that is small enough for consumption and ready to be plotted. If the raw data from the data sources is dirty or too big for quick and repeated consumption, you need to reduce, normalize and organize the data first. Store the raw data in the raw_data folder. After you've cleaned and organized it, save the processed data into this folder. However, if the raw data is clean and small enough, and it does not need any preprocesssing, you can store the raw data here.  

---

`msu-state-data.csv` is a dataset that contains various statistics for each state over the past couple of decades. This organized version contains the columns: 'year', 'st', 'stateno', 'state', 'private.pop', 'sumcontributions', 'poptotal', 'democrat', 'republican', 'rviol', 'hincomemed', 'exp_correction', 'jprison_totalrt'. Some of these columns are self-explanatory, but here are the ones that may need explaining.

`private.pop` - the number of people in private prisons <br>
`sumcontributions` - the total amount of money donated by private prison companies to state campaigns <br>
`democrat` and `republican` - the percentage of democratic/republican identifiers in the state <br>
`rviol` - the rate of violent crimes in a state / 100k people <br>
`hincomemed` - the median household income in a state every year <br>
`exp_correction` - the total expenditures by a state on corrections every year <br>
`jprison_totalrt` - the total number of inmates per 100k people in the state <br>

---

`p-male-female.csv` is a dataset for the total number of sentenced people for each state in 2021 and 2022, and differentiates between gender

`p-male-female-race.csv` is a dataset for the total number of sentenced people from 2012-2022 and differentiates based on gender AND race

---

`federal-stats.csv` is a dataset we created from 50 pdfs and 100 different individual csvs into one, and contains data about federal sentencing statistics and the lengths of the sentences. The most important columns in this csv are `Mean Months` which gives the average months a person convicted under a certain crime gets, and `TYPE OF CRIME` which helps categorize the different types of crimes