import pandas as pd
import glob
import os
import re

def validate_email(email):
    if pd.isna(email) or not isinstance(email, str):
        return False
    return bool(re.match(r'^[^@]+@[^@]+\.[^@]+$', email))

# Define file paths
local_dir = r'C:\Users\Omar\source\sc-gemini-cli-files\starter_files\techstack-conference\data-analysis\lead-scan'
sheets_dir = r'C:\Users\Omar\source\sc-gemini-cli-files\materials\Google_Sheets'

local_files = glob.glob(os.path.join(local_dir, '*.csv'))
sheets_files = glob.glob(os.path.join(sheets_dir, '*.csv'))
all_files = local_files + sheets_files

print(f"Found {len(local_files)} local files and {len(sheets_files)} Google Sheets files.")

# Read and combine all data
dfs = []
total_raw_records = 0
for f in all_files:
    try:
        df = pd.read_csv(f)
        total_raw_records += len(df)
        dfs.append(df)
    except Exception as e:
        print(f"Error reading {f}: {e}")

if not dfs:
    print("No data found!")
    exit()

combined_df = pd.concat(dfs, ignore_index=True)

# Validation: Filter invalid emails
valid_mask = combined_df['Email'].apply(validate_email)
invalid_records_count = len(combined_df) - valid_mask.sum()
combined_df = combined_df[valid_mask].copy()

# Ensure Timestamp is datetime
combined_df['Timestamp'] = pd.to_datetime(combined_df['Timestamp'])

# Sort by Timestamp to handle "most recent" correctly
combined_df = combined_df.sort_values('Timestamp', ascending=False)

# Group by Email
# For Name, Company, Phone: use the first entry (which is the most recent due to sort)
# For Session ID: aggregate unique values
# For Notes: append all
# For Lead Score: max

def aggregate_sessions(sessions):
    return ';'.join(sorted(list(set(str(s) for s in sessions if pd.notna(s)))))

def aggregate_notes(notes):
    return ' | '.join(str(n) for n in notes if pd.notna(n) and str(n).strip() != '')

# Define how to aggregate columns
agg_funcs = {
    'First Name': 'first',
    'Last Name': 'first',
    'Title': 'first',
    'Company': 'first',
    'Phone': 'first',
    'Address': 'first',
    'City': 'first',
    'State': 'first',
    'Postal Code': 'first',
    'Country': 'first',
    'Lead Score': 'max',
    'Session ID': aggregate_sessions,
    'Notes': aggregate_notes,
    'Timestamp': 'first' # Keeping the most recent timestamp
}

final_df = combined_df.groupby('Email').agg(agg_funcs).reset_index()

# Scoring & Segmentation
def segment_lead(score):
    if score > 75:
        return 'Hot'
    elif score >= 40:
        return 'Warm'
    else:
        return 'Cold'

final_df['Priority_Segment'] = final_df['Lead Score'].apply(segment_lead)

# Save to CSV
output_path = 'crm_import_ready.csv'
final_df.to_csv(output_path, index=False)

# Output summary stats
unique_leads = len(final_df)
hot = (final_df['Priority_Segment'] == 'Hot').sum()
warm = (final_df['Priority_Segment'] == 'Warm').sum()
cold = (final_df['Priority_Segment'] == 'Cold').sum()

print("\n--- Summary ---")
print(f"Total Raw Records: {total_raw_records}")
print(f"Invalid Records Dropped: {invalid_records_count}")
print(f"Unique Leads: {unique_leads}")
print(f"Segments:")
print(f"  - Hot: {hot}")
print(f"  - Warm: {warm}")
print(f"  - Cold: {cold}")
print(f"Cleaned data saved to {output_path}")
