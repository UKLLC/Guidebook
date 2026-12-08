import os
import requests
import json
import pandas as pd

API_KEY = os.environ['FASTAPI_KEY']

api_url = "https://mms-production-3b476d9d2c44.herokuapp.com/meta/api/"

# switched and tested
def get_source_linkage_rate(source = "none"):
    url = (api_url + f"source-linkage-rate/?source_name={source}")
    r = requests.get(url, headers={"access-token": API_KEY})

    if len(json.loads(r.text)) == 0:
        return pd.DataFrame(columns = 
                [
                    "linkage_provider",
                    "count",
                    "percentage"
                ]
                )

    else:
        return pd.json_normalize(json.loads(r.text))[
            [
                "linkage_provider",
                "count",
                "percentage"

            ]
        ]


# TBC - underlying table needs infilling
def get_geo_locations():
    url = ('https://metadata-api-4a09f2833a54.herokuapp.com/geo-locations/')
    r = requests.get(url, headers={'access_token': API_KEY})

    col_rename = {
        "east_of_england": "East of England",
        "south_east": "South East",
        "north_west": "North West",
        "east_midlands": "East Midlands",
        "west_midlands": "West Midlands",
        "south_west": "South West",
        "london": "London",
        "yorkshire_and_the_humber": "Yorkshire and The Humber",
        "north_east": "North East",
        "wales": "Wales",
        "scotland": "Scotland",
        "northern_ireland": "Northern Ireland"
        }
    
    return pd.json_normalize(json.loads(r.text)).rename(columns=col_rename)


# switched and tested
def get_place_dataset_info():
    url = (api_url + "place-dataset-info/")
    r = requests.get(url, headers={'access-token': API_KEY})
    return pd.json_normalize(json.loads(r.text))


# switched and tested
def get_place_var_info():
    url = (api_url + 'place-var-info/')
    r = requests.get(url, headers={'access-token': API_KEY})
    return pd.json_normalize(json.loads(r.text))


# switched and tested
def get_table_vars(source, table):
    url = (api_url + f'datasets/{source}/{table}')
    r = requests.get(url, headers={'access-token': API_KEY})
    return pd.json_normalize(json.loads(r.text))

# switched and tested (aux tables not infilled, however)
def get_nhse_cohort_counts(ds: str) -> pd.DataFrame:
    """Returns cohort counts per study for a given NHSE dataset

    Args:
        ds (str): NHSE dataset name e.g. "IAPT" or "HESCC"

    Returns:
        DF: dataframe of cohort participant counts
    """

    url = (api_url + "nhs-dataset-counts/"
           + "?table={}".format(ds))
    r = requests.get(url, headers={'access-token': API_KEY})
    data = r.text
    pj = json.loads(data)
    return pd.json_normalize(
        pj
        ).sort_values(
            by="dataset", ascending=False
            ).drop_duplicates(
                subset=[
                    "dataset_stem", 
                    "cohort"
                    ]
                    ).sort_values(
                        by="cohort"
                        )[
                            [
                                "cohort", 
                                "count"
                            ]
                        ]

# switched and tested
def get_nhs_gb_info(ds: str) -> pd.DataFrame:
    """Returns additional information for NHSE datasets not in "datasets"
    endpoint for GB pages
    NOTE: endpoint and table may be removed in the future

    Args:
        ds (str): dataset name e.g. IAPT or HESCC

    Returns:
        pd.DataFrame: additional info for dataset needed for GB
    """
    req = requests.get(
        api_url + "nhs-datasets-gb/" + 
        "?Name_of_dataset_in_TRE={}".format(ds),
        headers={'access-token': API_KEY})
    
    df = pd.json_normalize(json.loads(req.text))

    return df[
        ["Name_of_dataset_in_TRE",
         "Keywords",
         "Key_link",
         "Geographical_coverage",
         "Specific_restrictions_to_data_use",
         "Owner"]
               ].rename(columns={"Name_of_dataset_in_TRE": "table"})


# switched and tested
def get_md_api_ss() -> pd.DataFrame:
    """Returns all series metadata from MD API

    Returns:
        pd.DataFrame: DF of all series metadata
    """

    r_d = requests.get(
        api_url + "source",
        headers={'access-token': API_KEY})

    # return error message if API response != 200
    try:
        r_d.raise_for_status()

    except requests.exceptions.HTTPError as err:
        return "HTTP Error: " + str(err)

    return pd.DataFrame(json.loads(r_d.text))

# switched and tested
def get_md_api_profiles() -> pd.DataFrame:
    """Returns all cohort profile papers for all LPS

    Returns:
        pd.DataFrame: DF of cohort profile papers
    """

    r_d = requests.get(
        api_url + "all-source-profiles",
        headers={'access-token': API_KEY})

    # return error message if API response != 200
    try:
        r_d.raise_for_status()

    except requests.exceptions.HTTPError as err:
        return "HTTP Error: " + str(err)

    return pd.DataFrame(json.loads(r_d.text))

# switched and tested
def get_md_api_avg_ages() -> pd.DataFrame:
    """Returns average participant ages for all LPS

    Returns:
        pd.DataFrame: DF of average ages for all LPS (0 for AIRWAVE & UKREACH)
    """

    r_d = requests.get(
        "https://metadata-api-4a09f2833a54.herokuapp.com/all-source-ages",
        headers={'access_token': API_KEY.strip()})

    # return error message if API response != 200
    try:
        r_d.raise_for_status()

    except requests.exceptions.HTTPError as err:
        return "HTTP Error: " + str(err)

    return pd.DataFrame(json.loads(r_d.text))

# switched and tested
def get_md_api_dss() -> pd.DataFrame:
    """Returns all metadata for all datasets in /all-datasets endpoing in API

    Returns:
        pd.DataFrame: DF of all dataset metadata
    """

    r_d = requests.get(
        api_url + "all-datasets",
        headers={'access-token': API_KEY.strip()})

    # return error message if API response != 200
    try:
        r_d.raise_for_status()

    except requests.exceptions.HTTPError as err:
        return "HTTP Error: " + str(err)

    dsall = pd.DataFrame(json.loads(r_d.text))
    return dsall[dsall["table"] != "Custom"]

# switched and tested
def get_md_api_dsvs() -> pd.DataFrame:
    """Returns all dataset versions from MD DB

    Returns:
        DF: dataframe of all dataset versions from MD DB
    """

    r_d = requests.get(
      api_url + "all-datasets-versions",
      headers={'access-token': API_KEY.strip()})

    # return error message if API response != 200
    try:
        r_d.raise_for_status()

    except requests.exceptions.HTTPError as err:
        return "HTTP Error: " + str(err)

    dsall = pd.DataFrame(json.loads(r_d.text))

    # return dsall[(dsall["source"] != "nhsd") & (dsall["source"] != "GEO")]
    return dsall

# tested
def prep_dsvs_for_gb_pages() -> pd.DataFrame:
    """Reads datasets and datasets-versions endpoints to create necessary info
    for GB pages.

    NOTE: ALSPAC custom_ datasets and GEO datasets in
    datasets_versions ommited for now.

    Returns:
        pd.DataFrame: prepped DF of datasets
    """

    # read datasets endpoint and make source_table to merge on
    dss1 = get_md_api_dss()
    dss1["source_table"] = dss1["source"] + "_" + dss1["table"]

    # read datasets-versions endpoint and make source_table to merge on
    dsvs1 = get_md_api_dsvs()

    # filter out "custom_" datasets
    dsvs1 = dsvs1[~dsvs1["table"].str.startswith("custom_")]
    dsvs1["source_table"] = dsvs1["source"] + "_" + dsvs1["table"]

    # merge
    dsvs2 = dsvs1.merge(dss1, how="inner", left_on="source_table",
                        right_on="source_table")

    # read sources endpoint then merge on source
    ss1 = get_md_api_ss()
    dsvs3 = dsvs2.merge(ss1, how='inner', left_on="source_x",
                        right_on="source")

    # switch versions from string (v000n) to int (n)
    dsvs3["version_num"] = dsvs3["version_num"].\
        apply(lambda x: int(x.replace("v", "")))
    dsvs_t1 = dsvs3[[
        "source",
        "source_table",
        "version_num",
        "table_x",
        "version_date",
        "table_name",
        "short_desc",
        "long_desc",
        "collection_start",
        "collection_end",
        "topic_tags",
        "source_name_x",
        "research_grouping",
        "participant_count_x",
        "num_rows",
        "num_columns",
        "Owner",
        "geographic_coverage_Nations",
        "geographic_coverage_Regions"
        ]]
    dsvs_t2 = dsvs_t1.\
        rename(columns={
            "table_x": "table", 
            "source_name_x": "source_name",
            "participant_count_x": "num_participants"})

    dsvs_t3 = dsvs_t2.sort_values('version_num').drop_duplicates(subset=['source','table'],
                                                                 keep='last')
    dsvs_t3["collection_start"] = dsvs_t3["collection_start"].fillna("Unknown")
    dsvs_t3["collection_end"] = dsvs_t3["collection_end"].fillna("Unknown")
    return dsvs_t3.fillna("")


def make_hlink(url: str, text: str) -> str:
    """Makes HTML hyperlink

    Args:
        url (str): url to link to (e.g. "https://guidebook.ukllc.ac.uk/")
        text (str): text (e.g. "Click Here for Guidebook")

    Returns:
        str: hyperlink in HTML format
    """

    return ' <a href="{}" rel="noopener noreferrer" target="_blank">{}</a>'.\
        format(url, text)


def make_hlink_same_tab(url: str, text: str) -> str:
    """Makes HTML hyperlink

    Args:
        url (str): url to link to (e.g. "https://guidebook.ukllc.ac.uk/")
        text (str): text (e.g. "Click Here for Guidebook")

    Returns:
        str: hyperlink in HTML format
    """

    return ' <a href="{}">{}</a>'.\
        format(url, text)

# switched and tested
def get_num_vars(source: str, dataset: str) -> int:
    """Reads dataset metadata endpoint to get number of variables

    Args:
        source (str): source e.g. "ALSPAC" or "nhsd"
        table_name (str): table name e.g. "serology1m" or "MORTALITY"

    Returns:
        int: number of variables
    """

    response = requests.get(
        api_url + f'datasets/{source}/{dataset}',
        headers={'access-token': API_KEY.strip()})

    if len(json.loads(response.text)) == 0:
        return 0

    else:
        return len(pd.DataFrame(json.loads(response.text))
            ["variable_name"].unique())


# switched and tested
def get_md_api_frz_link_nhse() -> pd.DataFrame:
    """Returns dataframe of all freeze linkage rates (NHSE only for now)

    Returns:
        pd.DataFrame: dataframe of all freeze linkage metrics
    """
    r_d = requests.get(
            api_url + 
            "freeze-linkage-nhse/",
            headers={'access-token': API_KEY.strip()})

    try:
        r_d.raise_for_status()

    except requests.exceptions.HTTPError as err:
        return "HTTP Error: " + str(err)

    return pd.DataFrame(json.loads(r_d.text))

# switched and tested
def get_freeze_profile():
    """Returns dataframe of freeze profile metrics (sex, age, ethnicity)

    Returns:
        pd.DataFrame: dataframe of freeze profile metrics
    """
    r_d = requests.get(
            api_url +
            "freeze-profile/",
            headers={'access-token': API_KEY.strip()})

    try:
        r_d.raise_for_status()

    except requests.exceptions.HTTPError as err:
        return "HTTP Error: " + str(err)

    return pd.DataFrame(json.loads(r_d.text))


def get_document_metadata_dataset():
    r_d = requests.get(
        api_url + "document-metadata",
        headers={'access-token': API_KEY.strip()})

    # return error message if API response != 200
    try:
        r_d.raise_for_status()

    except requests.exceptions.HTTPError as err:
        return "HTTP Error: " + str(err)

    df_doc = pd.DataFrame(json.loads(r_d.text))

    dss = get_md_api_dss()[
        [
            "dataset_id",
            "table"
        ]
    ]

    return df_doc.merge(dss, 
                        how='inner',
                        on="dataset_id")


def get_document_metadata_source():
    r_d = requests.get(
        api_url + "document-metadata",
        headers={'access-token': API_KEY.strip()})

    # return error message if API response != 200
    try:
        r_d.raise_for_status()

    except requests.exceptions.HTTPError as err:
        return "HTTP Error: " + str(err)

    df_doc = pd.DataFrame(json.loads(r_d.text))

    ss = get_md_api_ss()[
        [
            "data_source_id",
            "source"
        ]
    ]

    return df_doc.merge(ss, 
                        how='inner',
                        on="data_source_id")