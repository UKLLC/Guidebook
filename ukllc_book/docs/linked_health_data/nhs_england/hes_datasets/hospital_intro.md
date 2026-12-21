# NHS England hospital datasets
>Last modified: 16 Dec 2026
<div style="background-color: rgba(0, 178, 169, 0.3); padding: 5px; border-radius: 5px;"><strong>The hospital datasets cover all NHS funded hospital activity in England.</strong></div>
<br>

<aside class="admonition danger"><p class="admonition-title">Hospital datasets are based on data collected for the reimbursement of hospital activities rather than for research purposes</p></aside>  

## Benefits of using hospital data for research
* **National coverage** - all NHS-funded hospital care in England.
* **Longitudinal coverage** - unique patient IDs allow patients to be tracked, enabling e.g. care pathway analysis and re-admissions tracking.
* **Linkage with other hospital datasets** - e.g. [Mental Health Services Data Set](../mental_health_datasets/mhsds/mhsds.ipynb), enabling analysis across healthcare settings.
* **Detailed and standardised information** - datasets include date of admission, and standardised diagnoses and procedures based on [international clinical coding systems](../coding/coding_intro.md).  

## Summary
UK LLC holds six NHS England datasets based on **'Hospital Episode Statistics' (HES)**:  
* Outpatients ([HESOP](../hes_datasets/op/hesop.ipynb))
* Admitted Patient Care ([HESAPC](../hes_datasets/apc/hesapc.ipynb))
* Critical Care ([HESCC](../hes_datasets/cc/hescc.ipynb))<sup>1</sup>
* Emergency Care ([ECDS](../hes_datasets/ecds/))  
* Maternity Services ([MSDS](../hes_datasets/msds/msds.ipynb))<sup>2</sup>
* Accident & Emergency (retired) ([HESAE](../hes_datasets/ae/)).

The datasets in the UK LLC TRE span **1998 onwards**. They do not include all mental health hospital activity; most of this information is included in the [Mental Health Services Data Set (MHSDS)](../mental_health_datasets/mhsds/mhsds.ipynb).

## Overview of NHS England hospital datasets
Further information is available in the individual dataset guides via dataset links below.

**Table 1** Names and availability of hospital datasets in the UK LLC TRE

| Dataset | Dataset name| Availability in the TRE |
|---|:---|---:|
|[**HESOP**](../hes_datasets/op/hesop.ipynb)| HES Outpatients | 04/2003 - ongoing|
|[**HESAPC**](../hes_datasets/apc/hesapc.ipynb)|HES Admitted Patient Care | 04/1998 - ongoing|
|[**HESCC**](../hes_datasets/cc/hescc.ipynb)|HES Critical Care | 04/2008 - ongoing|
|[**ECDS**](../hes_datasets/ecds/ecds.ipynb)|Emergency Care Data Set | 10/2017 - ongoing|
| [**MSDS**](../hes_datasets/msds/msds.ipynb)| Maternity Services Dataset | 05/2015 - ongoing |
|[**HESAE**](../hes_datasets/ae/hesae.ipynb)| HES Accident & Emergency | 2007 - 2020 |
|[**HESAPC_ACP**](../hes_datasets/acp/hesapc_acp.ipynb)<sup>1</sup>| HES Augmented Care Periods | 1997 - 2006 |
|[**HESAPC_MAT**](../hes_datasets/mat/hesapc_mat.ipynb)<sup>2</sup> |HES APC Maternity| 2000 - 2024|
<br>
><small>**Notes**  
<sup>1</sup> HESCC replaced **HESAPC_ACP (HES Augmented Care Periods)** which was retired in 2006. The data from [HESAPC_ACP](../hes_datasets/acp/hesapc_acp.ipynb) has now been incorporated into the main HESAPC dataset. The older, standalone, version was provisioned to UK LLC projects prior to September 2026 and is still available in the TRE.  
><sup>2</sup> Some maternity records are included in HESAPC but, for UK LLC projects provisioned before September 2026, these were held in a separate [HESAPC_MAT](../hes_datasets/mat/hesapc_mat.ipynb) dataset. The data from HESAPC_MAT has now been incorporated into into the main HESAPC dataset.</small>   


## Purpose of data collection
The datasets were set up for the **management and planning** of hospital services and for the **financial reimbursement** to hospitals for the care they have provided to patients. Secondary uses of the hospital datasets, including **research**, are accommodated within the data collection system as described in the next section.

## Processing cycle and frequency of data collection

<img src="../../../images/Hospital_processing_Figure2.jpg" width="600"/>

**Figure 1** The compilation of the hospital datasets via NHS England’s Secondary Uses Service (SUS)

### Stage 1: Collection of the Commissioning Data Sets (CDS)
The NHS Standard Contract requires all providers of NHS hospital care in England to collect clinical and administrative information as part of the <strong><a href="https://digital.nhs.uk/services/data-services-for-commissioners/commissioning-datasets" target="_blank" rel="noopener noreferrer">Commissioning Data Sets (CDS)</a></strong>. These data are used by regional commissioners of healthcare for NHS patients – Integrated Care Boards (ICBs)  – for payment and monitoring purposes.

### Stage 2: Submission of the CDS to the Secondary Uses Service (SUS)
NHS secondary care providers electronically submit their CDS to the Secondary Uses Service (SUS), a national data warehouse located within NHS England. Data from the SUS are made available to the ICBs who use the data to pay hospitals for the care they delivered. These same data can also be processed and used for non-clinical purposes, such as research. Data for these purposes are stored in the SUS Secure Data Warehouse.

### Stage 3: Extraction of hospital datasets from the SUS Secure Data Warehouse
On a monthly basis, NHS England takes a provisional extract from the SUS Secure Data Warehouse and carries out basic data checks and cleaning, adds geographical fields and attaches pseudonymised patient identifiers (Person_ID) to each episode of care. Each extract is cumulative and contains data submitted for the financial year so far, i.e. month 6 will contain data from April to September. At the end of each financial year, providers have the opportunity to revise and update their submissions for the year via the 'Annual Refresh'. The finalised hospital datasets are published and made available for research purposes and to NHS England statisticians around September each year.  

Further information on HES data collection and processing is available from NHS England:  
* <a href="https://digital.nhs.uk/data-and-information/data-tools-and-services/data-services/hospital-episode-statistics/hes-processing-cycle-and-data-quality-checks/automated-data-cleaning-process-from-sus-into-hes" target="_blank" rel="noopener noreferrer">Automated data cleaning process from SUS into HES</a>.
* <a href="https://digital.nhs.uk/data-and-information/data-tools-and-services/data-services/hospital-episode-statistics#hes-publications" target="_blank" rel="noopener noreferrer">NHS England monthly provisional and annual reports</a>  
* <a href="https://digital.nhs.uk/data-and-information/data-tools-and-services/data-services/hospital-episode-statistics/hes-processing-cycle-and-data-quality-checks" target="_blank" rel="noopener noreferrer">HES processing cycle and data quality checks</a>


## Equivalent data held across the UK
Equivalent information about hospital activity across the UK is recorded in the following datasets:
* **Wales**: Outpatients Database for Wales (OPDW), Patient Episode Dataset for Wales (PEDW), Critical Care Dataset (CCDS), Emergency Department Dataset (EDDS) and Intensive Care National Audit and Research Centre (ICNC).
*	**Scotland**: Outpatient Appointment (SMR00), Inpatient/daycase activity (SMR01), Maternity interaction/stay (SMR02), Mental health stay (SMR04) and Unscheduled care - A&E.
* **Northern Ireland**: Hospital Inpatient Activity dataset, Hospital Outpatient Activity Dataset, Day case Activity Dataset and A&E Dataset.
