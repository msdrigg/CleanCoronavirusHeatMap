import requests
import re
import time
import sys
import os
import pandas as pd
import numpy as np
import data_processing


def get_cases(url):
    data = requests.get(url).text
    data_table = re.search(r"(<ul>.*?(?:<li.*?>.+?</li>)+?.*?</ul>)", data, re.DOTALL).group(1)
    statements = re.findall(r"<li.*?>(.+?)</li>",data_table, re.DOTALL)
    new_dict = {}
    county_df = pd.read_csv("SC_VIRUS_TOTAL.csv")
    counties = county_df.keys()
    county_df.loc[len(county_df)] = 0
    for statement in statements:
        county_option = ""
        for county in counties:
            if county in statement:
                county_option = county
                break
        number = re.search("(\d+)", statement).group(0)
        if number is None or county_option not in counties:
            print(f"ERROR IN {statement}")
        elif county_df.iat[-1, county_df.columns.get_loc(county_option)] != 0:
            print(f"ERROR IN {statement}, County already in dict: {new_dict}")
        else:
            county_df.iat[-1, county_df.columns.get_loc(county_option)] = number
    
    return county_df
    
    


# ******************* Arguments Parsers ****************
if __name__ == "__main__":
    # Check for unknown arguments
    url = sys.argv[1]
    if len(sys.argv) >= 3:
        file = sys.argv[2]
    else:
        file = 'cases.csv'
    # single_process_main(KNOWN_CODES, start_number=s_number, stores=stores, number=number)
    # for code in randomize_code_gen(code_gen_v2(stores, seed_code)):
    #     print(code)
    county_df = get_cases(url)
    
    county_df.to_csv("new_total.csv", index=False)
    data_processing.main(virus_filename="new_total.csv")
