import pandas as pd
import numpy as np

# Let's assume the dataframe is loaded as 'df'
# If you need to load it from a file, uncomment the line below
# df = pd.read_csv('your_cancer_data.csv')

def prepare_for_tableau(df):
    """
    Prepare the cancer dataset for optimal use in Tableau
    
    Parameters:
    -----------
    df : pandas DataFrame
        The original cancer dataset
    
    Returns:
    --------
    pandas DataFrame
        The processed DataFrame ready for Tableau
    """
    # Create a copy to avoid modifying the original
    tableau_df = df.copy()
    
    # 1. Create a unified location name (standardize names if needed)
    # Some Tableau users might find '&' problematic in filters, so replace if needed
    tableau_df['location_clean'] = tableau_df['location'].str.replace('&', 'and')
    
    # 2. Create a region column for hierarchical analysis
    # This is an example - adjust regions based on your needs
    north_india = ['Jammu and Kashmir and Ladakh', 'Himachal Pradesh', 'Punjab', 
                  'Uttarakhand', 'Haryana', 'Delhi', 'Uttar Pradesh']
    south_india = ['Kerala', 'Tamil Nadu', 'Andhra Pradesh', 'Telangana', 'Karnataka']
    east_india = ['West Bengal', 'Odisha', 'Bihar', 'Jharkhand']
    west_india = ['Rajasthan', 'Gujarat', 'Maharashtra', 'Goa']
    central_india = ['Madhya Pradesh', 'Chhattisgarh']
    northeast_india = ['Arunachal Pradesh', 'Assam', 'Manipur', 'Meghalaya', 
                      'Mizoram', 'Nagaland', 'Sikkim', 'Tripura']
    
    def assign_region(location):
        location = location.replace('&', 'and')
        if location in north_india:
            return 'North India'
        elif location in south_india:
            return 'South India'
        elif location in east_india:
            return 'East India'
        elif location in west_india:
            return 'West India'
        elif location in central_india:
            return 'Central India'
        elif location in northeast_india:
            return 'Northeast India'
        else:
            return 'Other'
    
    tableau_df['region'] = tableau_df['location'].apply(assign_region)
    
    # 3. Create age group categories for better filtering
    age_categories = {
        '2-4 years': 'Children (0-14)',
        '5-9 years': 'Children (0-14)',
        '10-14 years': 'Children (0-14)',
        '15-19 years': 'Youth (15-24)',
        '20-24 years': 'Youth (15-24)',
        '25-29 years': 'Young Adults (25-39)',
        '30-34 years': 'Young Adults (25-39)',
        '35-39 years': 'Young Adults (25-39)',
        '40-44 years': 'Middle-aged (40-54)',
        '45-49 years': 'Middle-aged (40-54)',
        '50-54 years': 'Middle-aged (40-54)',
        '55-59 years': 'Older Adults (55+)',
        '60-64 years': 'Older Adults (55+)'
    }
    
    tableau_df['age_category'] = tableau_df['age'].map(age_categories)
    
    # 4. Create cancer type categories
    cancer_categories = {
        'Brain and central nervous system cancer': 'Neurological',
        'Breast cancer': 'Breast',
        'Colon and rectum cancer': 'Digestive System',
        'Esophageal cancer': 'Digestive System',
        'Eye cancer': 'Ocular',
        'Kidney cancer': 'Urinary System',
        'Lip and oral cavity cancer': 'Head and Neck',
        'Liver cancer': 'Digestive System',
        'Tracheal, bronchus, and lung cancer': 'Respiratory System',
        'Pancreatic cancer': 'Digestive System',
        'Stomach cancer': 'Digestive System'
    }
    
    tableau_df['cancer_category'] = tableau_df['cause'].map(cancer_categories)
    
    # 5. Create a numerical Year-Month field for time series analysis
    tableau_df['year_num'] = tableau_df['year']
    
    # 6. Calculate normalized rates per 100,000 population
    # This assumes you have population data; if not, this step can be skipped
    # tableau_df['rate_per_100k'] = tableau_df['val'] / population * 100000
    
    # 7. Create a confidence interval range for uncertainty visualization
    tableau_df['ci_range'] = tableau_df['upper'] - tableau_df['lower']
    
    # 8. Create a combined measure-metric field for easier pivot tables
    tableau_df['measure_metric'] = tableau_df['measure'] + ' (' + tableau_df['metric'] + ')'
    
    # 9. Sort the data for better performance in Tableau
    tableau_df = tableau_df.sort_values(['location', 'year', 'cause', 'sex', 'age'])
    
    # 10. Rename columns to more Tableau-friendly names (optional but recommended)
    column_mapping = {
        'val': 'value',
        'cause': 'cancer_type',
        'measure': 'measure_type',
        'location': 'state_ut'
    }
    tableau_df = tableau_df.rename(columns=column_mapping)
    
    return tableau_df

df = pd.read_csv("all_cancers_combined.csv")
# Process the data
tableau_ready_df = prepare_for_tableau(df)

# Save the processed data
tableau_ready_df.to_csv('cancer_data_for_tableau.csv', index=False)

# Display the first few rows of the processed data
print(tableau_ready_df.head())

# Display data info
print("\nDataset Information:")
print(f"Number of rows: {tableau_ready_df.shape[0]}")
print(f"Number of columns: {tableau_ready_df.shape[1]}")
print("\nColumns:")
for col in tableau_ready_df.columns:
    print(f"- {col}")