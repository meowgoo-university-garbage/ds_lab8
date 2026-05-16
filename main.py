import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.read_excel("sample_data.xlsx", parse_dates=["birth_date"])
titles = data.columns


data_description = pd.read_excel("data_description.xlsx")


data_description_client = \
    data_description[(data_description.Place_of_definition == "Вказує позичальник") \
    | (data_description.Place_of_definition == "параметри, повязані з виданим продуктом")]

data_description_client.index = range(0, len(data_description_client))


b = data_description_client["Field_in_data"]

n_columns = data_description_client["Field_in_data"].size

includedColumns = 0
for i in range (0, n_columns):
    a = data_description_client['Field_in_data'][i]
    if set([a]).issubset(data.columns):
        includedColumns += 1

includedColumnsMask = np.zeros(includedColumns)

includedColumns = 0
for i in range (0, n_columns):
    a = data_description_client["Field_in_data"][i]
    if set([a]).issubset(data.columns):
        includedColumnsMask[includedColumns] = i
        includedColumns += 1


data_description_client = data_description_client.iloc[includedColumnsMask]
data_description_client.index = range(0, len(data_description_client))


data_client = data[data_description_client["Field_in_data"]]



data_cleaning = data_client.drop(columns=["fact_addr_start_date", "position_id", "employment_date", "has_prior_employment", "prior_employment_start_date", "prior_employment_end_date","income_frequency_other"])
data_cleaning.index = range(0, len(data_cleaning))
data_cleaning.to_excel("data_cleaning.xlsx")




data_description_minimax = pd.read_excel("d_segment_data_description_cleaning_minimax.xlsx")

data_description_minimax = data_description_minimax.loc[(data_description_minimax["Minimax"] == "min") | (data_description_minimax["Minimax"] == "max")]
data_description_minimax.index = range(0, len(data_description_minimax))
data_description_minimax.to_excel("data_description_minimax.xlsx")


minimaxColumns = data_description_minimax["Field_in_data"].values.tolist()
data_minimax = data_cleaning[minimaxColumns]
data_minimax.to_excel("d_segment_sample_minimax.xlsx")


data_minimax_max = data_minimax[minimaxColumns].max()


m = data_minimax["loan_amount"].size
n = data_description_minimax["Field_in_data"].size
data_minimax_normal = np.zeros((m, n))

delta_d = 0.3
for j in range (0, len(data_description_minimax)):
    columns_d = data_description_minimax["Minimax"][j]
    if columns_d == "min":
        columns_m = data_description_minimax["Field_in_data"][j]
        for i in range(0, len(data_minimax)):
            max_max = data_minimax_max[j] + (2 * delta_d)
            data_minimax_normal[i, j] = (delta_d + data_minimax[columns_m][i]) / (max_max)
    else:
        for i in range(0, len(data_minimax)):
            min_min = data_minimax_max[j] + (2 * delta_d)
            data_minimax_normal[i, j] = (1 / (delta_d + data_minimax[columns_m][i]))/ (min_min)

print(data_minimax_normal)
np.savetxt("data_minimax_Normal.txt", data_minimax_normal)


AMOUNT = 150

def Voronin(data_minimax_normal, n):
    Integro = np.zeros(AMOUNT)
    Scor = np.zeros(AMOUNT)
    for i in range(AMOUNT):
         Sum_Voronin=0
         for j in range(0, n):
             Sum_Voronin = Sum_Voronin + ((1 - data_minimax_normal[i, j]) ** (-1))
         Integro[i] = Sum_Voronin
         Scor[i] = 1000
    np.savetxt("Integro_Scor.txt", Integro)
    plt.title("Integro_Scor")
    plt.plot(Integro)
    plt.plot(Scor)
    plt.show()
    return Integro


def main():
    Voronin(data_minimax_normal, n)

main()

