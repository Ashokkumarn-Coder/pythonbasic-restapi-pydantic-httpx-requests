import csv
from datetime import datetime, timedelta
import random
import os

# Constants
partner_ids = [
    'GC4413423543T114', 'GC4413423543T115'
]

document_types = ['850', '810', '855', '856']
statuses = ['DELIVERED', 'ACKNOWLEDGED', 'RECEIVED', 'FA RECEIVED', 'READY FOR PICKUP']
solution_ids = ['CCDPSOLUTION1']

# Helper function to create random datetime within a date range
def random_datetime(start_date, end_date):
    return start_date + timedelta(
        seconds=random.randint(0, int((end_date - start_date).total_seconds()))
    )

# Date range
start_date = datetime(2025, 9, 3)
end_date = datetime(2025, 9, 3)

# Generate rows
rows = []
for i in range(1, 50):
    exchange_key = f"exch{i}"
    partner_buid = random.choice(partner_ids)
    solution_id = random.choice(solution_ids)
    document_type = random.choice(document_types)

    document_datetime = random_datetime(start_date, end_date)
    exchange_datetime = document_datetime + timedelta(minutes=random.randint(10, 120))
    status = 'DELIVERED' if random.random() < 0.4 else random.choice(statuses)
    delivery_time = exchange_datetime + timedelta(minutes=random.randint(10, 60))
    replicate_count = 1

    rows.append([
        exchange_key,
        partner_buid,
        solution_id,
        document_type,
        exchange_datetime.strftime('%Y-%m-%d %H:%M:%S'),
        document_datetime.strftime('%Y-%m-%d %H:%M:%S'),
        status,
        delivery_time.strftime('%Y-%m-%d %H:%M:%S'),
        replicate_count
    ])

# Output directory
output_dir = r'C:\CC_IM_New'

# Auto-generated filename with timestamp
timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
csv_file_path = os.path.join(output_dir, f'document_{timestamp}.csv')

# Write CSV
try:
    with open(csv_file_path, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([
            'EXCHANGE_KEY_NK', 'PARTNER_BUID_NK', 'SOLUTION_ID_NAME',
            'DOCUMENT_TYPE_CODE', 'EXCHANGE_DATETIME_DD',
            'DOCUMENT_DATETIME_DD', 'STATUS_STATE',
            'DOCUMENT_DELIVERY_TIME', 'REPLICATE_COUNT'
        ])
        writer.writerows(rows)

    print(f"✅ CSV file created: {csv_file_path}")

except Exception as e:
    print(f"❌ Error occurred: {e}")
