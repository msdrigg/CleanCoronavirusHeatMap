import pandas as pd
import numpy as np


def main():
    with open("SC_VIRUS_TOTAL.csv") as f:
        df_total = pd.read_csv(f)

    with open("SC_VIRUS_DEATHS.csv") as f:
        df_death = pd.read_csv(f)

    for column, values in df_total.iteritems():
        if column not in df_death:
            df_death[column] = np.zeros(len(values))

    df_death.to_csv("SC_VIRUS_DEATH_new.csv", index=False)


if __name__ == "__main__":
    main()