# Processing and linkage to place-based datasets

> Last modified: 22 Dec 2026

<div style="background-color: rgba(0, 178, 169, 0.3); padding: 8px; border-radius: 5px;"><strong>UK LLC links residential locations to environmental, property and neighbourhood information through controlled processes that keep participant identities separate from geographic data.</strong></div>
<br>
UK LLC facilitates linkage to place-based datasets within its Trusted Research Environment (TRE), subject to study permissions and participant preferences. Two complementary routes are used: a routinely maintained residential spine for repeatable linkage, and a separate route for specialist environmental modelling by trusted partners.

**Note:** The UK LLC place-based linkage process was revised at the end of 2026. This page describes the new approach from 2027 onwards. For details of the previous process, including historical address processing and geocoding methods, see [Previous place-based linkage process](./processing_and_linkage_old.md).

## How place-based linkage works

<img src="../../images/placedata_flow_v2.jpg" width="700"/>

**Figure 1.** Overview of the two place-based data flows into the UK LLC TRE.

The organisations have distinct responsibilities:

- **Longitudinal Population Studies (LPS)** provide participant identifiers, residential information and linkage permissions.
- **Digital Health and Care Wales (DHCW)** acts as a trusted third party (TTP), applying permissions, processing addresses and preparing geographic linkage information.
- **UK LLC** coordinates the process, manages shared pseudonymisation arrangements and prepares approved geographic datasets.
- **Trusted geospatial partners**, where needed, generate specialist environmental exposure measures.
- **Swansea University (SeRP UK)** receives the approved outputs, applies a further pseudonymisation layer and loads them into the UK LLC TRE.

### Flow 1: Residential spine and geographic datasets

DHCW uses permitted address information to clean and match residential records to geographic identifiers, such as postcodes and Unique Property Reference Numbers (UPRNs). The resulting **residential spine** supports linkage across residential episodes and is intended to be refreshed annually.

UK LLC separately prepares geographic reference and place-based datasets, including neighbourhood classifications and publicly available property-level information. These are linked to the spine using the most appropriate available geography, which may be UPRN, postcode or a nation-specific area lookup. This avoids repeatedly processing participant addresses for each new dataset.

For UPRN and postcode-level linkage, authorised processors generate consistent pseudonyms using a shared key (**K1**). Swansea University applies a separate internal pseudonymisation layer (**K2**) when loading the information into the TRE. Neighbourhood geographic identifiers are handled separately and pseudonymised during TRE loading where required.

### Flow 2: Specialist environmental modelling

Some environmental measures require specialist models run by trusted academic or geospatial partners. For an approved project, DHCW prepares only the location information permitted and needed for the modelling. UK LLC supplies additional masking locations, which DHCW combines with the relevant locations before providing them to the partner.

The partner calculates environmental measures, such as air pollution, noise or access to green space, without receiving participant names or study membership identifiers. The returned dataset uses K1-pseudonymised geographic identifiers rather than identifiable addresses. Swansea University then applies K2 and loads the measures into the TRE.

This is a **separate, project-specific route**, rather than the routine annual residential spine process.

## Participant permissions

LPS control which linkages are permitted for their participants. File 1 submissions and updates communicate participant identifiers and permission flags to DHCW; objections and changes to permissions are applied before linkage.

<details>
<summary>Find out more about place-based permission flags</summary>

The four place-based flags supplied by studies are:

- **`Geocoding_Permission`**: whether location processing is permitted at full-address or postcode level.
- **`Small_Area_Permission`**: whether linkage to small-area and higher-level geographic information is permitted.
- **`Environment_Permission`**: whether environmental datasets may be linked.
- **`Property_Level_Permission`**: whether property-level datasets may be linked.

The permissions required depend on the dataset and its level of detail. For example, linking an Energy Performance Certificate to a specific property requires appropriate property-level permissions; neighbourhood deprivation measures can use small-area geography where permitted. Postcode-only permission does not authorise treating a representative property as a participant's actual home.

</details>

## Geographic precision and linkage quality

Not every participant can be linked at the same geographic resolution. Where full-address processing is permitted, DHCW may assign a property-level UPRN. Where only postcode-level processing is permitted, linkage is restricted accordingly. A postcode can contain multiple properties, so a representative location must not be interpreted as an exact residential property.

This distinction matters particularly for **property-specific datasets**, such as Energy Performance Certificates (EPCs). It may be less consequential for measures covering broader areas, such as some temperature surfaces, although suitability still depends on the spatial resolution of the underlying data.

DHCW records information about address matching quality, including whether matching was deterministic or probabilistic and, where applicable, a matching score. Geographic reference coverage also differs across UK nations, so postcode or nation-specific lookup routes may be used where a UPRN-based route is unavailable.

### Address matching using Splink

DHCW uses the Splink UK Address Matcher to support the matching of participant residential addresses to standardised address reference data, including the assignment of Unique Property Reference Numbers (UPRNs).

Splink uses probabilistic record linkage to identify likely address matches, even where the original address information contains inconsistencies, missing elements or variations in formatting. This complements deterministic matching, where an address can be matched directly using an exact or standardised identifier.

For probabilistic matches, the software produces a match score indicating the strength of the evidence supporting a potential match. DHCW retains information about the matching method and, where applicable, the match score to support quality assessment and interpretation of linked data.

Address matching is undertaken only where the relevant participant permissions allow. Where permission is restricted to postcode-level processing, participants are not assigned a property-level UPRN for linkage.

<details>
<summary>Find out more about the residential spine</summary>

The residential spine is a structured record of residential episodes, including participant linkage identifiers, stable address-record identifiers, residence start and end dates, and pseudonymised postcode or UPRN information where permitted and available.

Study-supplied UPRNs can be retained separately from those derived through DHCW address matching. UK LLC supplies neighbourhood geography reference information separately, allowing geographic classifications to be refreshed without rebuilding residential histories. The relevant address reference data releases and linkage methods are documented to support reproducibility.

</details>

## Protecting identities and locations

UK LLC manages the shared K1 key and provides an approved pseudonymisation tool only to authorised organisations. The key file is encrypted, and its unlocking passphrase is supplied separately through a secure channel. K1 uses **HMAC-SHA256**, a one-way keyed method that lets authorised organisations produce matching identifiers for the same postcode or UPRN without exchanging the original value.

Swansea University applies **K2**, a further pseudonymisation layer used within the TRE and not shared with external data providers. Pseudonymisation is not anonymisation: geographic linkage data remain subject to information governance controls, secure transfer arrangements and access restrictions.

<details>
<summary>Find out more about security and governance controls</summary>

- DHCW processes participant addresses and permissions as the trusted third party.
- K1 is shared only with authorised geographic linkage processors; the encrypted key and passphrase are distributed separately.
- External partners receive only the location information needed for approved modelling, alongside masking locations where that route is used.
- Partners return derived measures and pseudonymised geographic identifiers, not participant names or study membership details.
- K2 separates identifiers used for cross-organisational linkage from those used internally in the TRE.
- All datasets undergo appropriate quality assurance and disclosure-risk review before researcher access.

</details>

## Public domain and neighbourhood datasets

UK LLC also prepares publicly available information about properties, neighbourhoods and local environments. Examples include EPC data, deprivation indices, urban/rural classifications and other area-level indicators.

UK LLC maintains a separate neighbourhood geography reference dataset, covering relevant geographies such as Output Areas, Lower and Middle Layer Super Output Areas and their equivalents across the UK nations, local authorities and regions. Geographic reference data can be linked to the residential spine through the appropriate available geographic identifier. AddressBase release alignment and national coverage are considered as part of this process.

Before researcher access, datasets are assessed for quality and disclosure risk. Identifiers below the level of English region or devolved nation are pseudonymised within the TRE where required. UK LLC makes available the nine English regions and Scotland, Wales and Northern Ireland as broad geographic categories.

<details>
<summary>Find out more about disclosure control and risk assessment</summary>

Place-based data can sometimes reveal a particular property or location even without a name or address. UK LLC considers risks including unusual building characteristics, rare types of premises, changes in property use, small populations and combinations of geographic attributes.

Where necessary, measures may be aggregated or otherwise transformed to reduce disclosure risk while preserving research utility. Assessments are reviewed when datasets are updated.

</details>
