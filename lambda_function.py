import awswrangler as wr
import pandas as pd
import urllib.parse
import os

# Load environment variables at the top
os_input_s3_cleansed_layer = os.environ.get('s3_cleansed_layer')
os_input_glue_catalog_db_name = os.environ.get('glue_catalog_db_name')
os_input_glue_catalog_table_name = os.environ.get('glue_catalog_table_name')
os_input_write_data_operation = os.environ.get('write_data_operation')


def lambda_handler(event, context):
    # Get bucket and key from the event
    bucket = event['Records'][0]['s3']['bucket']['name']
    key = urllib.parse.unquote_plus(event['Records'][0]['s3']['object']['key'], encoding='utf-8')

    try:
        print(f"Reading JSON file from s3://{bucket}/{key}")

        # Create DataFrame from JSON file
        df_raw = wr.s3.read_json(f's3://{bucket}/{key}')

        print("Normalizing JSON data...")
        # Extract required columns by flattening 'items'
        df_step_1 = pd.json_normalize(df_raw['items'])

        print("Writing data to S3 as Parquet and cataloging in Glue...")
        # Write DataFrame to S3 as Parquet and register with Glue
        wr_response = wr.s3.to_parquet(
            df=df_step_1,
            path=os_input_s3_cleansed_layer,
            dataset=True,
            database=os_input_glue_catalog_db_name,
            table=os_input_glue_catalog_table_name,
            mode=os_input_write_data_operation
        )

        print("Write successful!")
        return {
            "statusCode": 200,
            "body": "Data written successfully.",
            "response": wr_response
        }

    except Exception as e:
        print("Exception occurred:", str(e))
        print(f"Error processing object {key} from bucket {bucket}. Ensure the file exists and the permissions are correct.")
        raise e
