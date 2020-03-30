import pandas as pd
import numpy as np
import sys


def main(virus_filename = "SC_VIRUS_TOTAL.csv"):
    with open(virus_filename) as f:
        df_total = pd.read_csv(f)

    with open("SC_VIRUS_DEATH.csv") as f:
        df_death = pd.read_csv(f)
        
    new_df_total = pd.DataFrame()
    new_df_death = pd.DataFrame()

    for county, values in df_total.iteritems():
        new_values = np.zeros(len(values))
        new_values[0] = values[0]
        for i in range(1, len(values)):
            new_values[i] = new_values[i-1] + values[i]
        new_df_total[county] = new_values

    for county, values in df_death.iteritems():
        new_values = np.zeros(len(values))
        new_values[0] = values[0]
        for i in range(1, len(values)):
            new_values[i] = new_values[i-1] + values[i]
        new_df_death[county] = new_values

    new_df_death.to_csv("SC_VIRUS_DEATH_CUMULATIVE.csv", index=False)
    new_df_total.to_csv("SC_VIRUS_TOTAL_CUMULATIVE.csv", index=False)


if __name__ == "__main__":
    if len(sys.argv) >= 2:
        main(virus_filename=sys.argv[1])
    else:
        main()