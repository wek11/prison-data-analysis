This will contain data that is small enough for consumption and ready to be plotted. If the raw data from the data sources is dirty or too big for quick and repeated consumption, you need to reduce, normalize and organize the data first. Store the raw data in the raw_data folder. After you've cleaned and organized it, save the processed data into this folder. However, if the raw data is clean and small enough, and it does not need any preprocesssing, you can store the raw data here.  

`msu-state-data.csv` is a dataset that contains various statistics for each state over the past couple of decades. This organized version contains the columns: 'year', 'st', 'stateno', 'state', 'state_fips', 'state_icpsr', 'poptotal', 'popdensity', 'popfemale', 'popmale', 'pctlatinx', 'pctwhite', 'pctblack', 'pctasian', 'pctpacific', 'pctamericanindian', 'exp_police_protection', 'exp_public_welfare', 'exp_salaries_wages, 'exp_education', 'democrat', 'republican', 'med_spend_total', 'rviol', 'prison_blkrt',

`p-male-female.csv` is a dataset for the total number of sentenced people for each state in 2021 and 2022, and differentiates between gender

`p-male-female-race.csv` is a dataset for the total number of sentenced people from 2012-2022 and differentiates based on gender AND race

`federal-stats.csv` is a dataset we created from 50 pdfs and 100 different individual csvs into one, and is going to contain data about federal sentencing statistics and the lengths of the sentences.