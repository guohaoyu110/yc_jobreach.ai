import json

# See https://github.com/peopledatalabs/peopledatalabs-python
from peopledatalabs import PDLPY

# Create a client, specifying your API key
CLIENT = PDLPY(
    api_key="cbcdd24ad6967a9963fde505d0b8006a0087bbd3da4e0302e749320d836ecc63",
)

# Create a parameters JSON object
PARAMS = {
    "profile": ["http://linkedin.com/in/seanthorne"],
  	"min_likelihood": 6
}

# Pass the parameters object to the Person Enrichment API
json_response = CLIENT.person.enrichment(**PARAMS).json()

# Check for successful response
if json_response["status"] == 200:
  record = json_response['data']

  # Print selected fields
  print(
    record['work_email'],
    record['full_name'],
    record['job_title'],
    record['job_company_name']
  )

  print(f"Successfully enriched profile with PDL data.")

  # Save enrichment data to JSON file
  with open("my_pdl_enrichment.jsonl", "w") as out:
    out.write(json.dumps(record) + "\n")
else:
  print("Enrichment unsuccessful. See error and try again.")
  print("error:", json_response)
# import json
# from peopledatalabs import PDLPY

# # Create a client, specifying your API key
# CLIENT = PDLPY(
#     api_key="cbcdd24ad6967a9963fde505d0b8006a0087bbd3da4e0302e749320d836ecc63",
# )

# # Batch size for the API requests
# BATCH_SIZE = 20

# # Iterate through the companies and their founders from the output.json file
# with open('output.json', 'r') as f:
#     try:
#         data = json.load(f)
#     except json.JSONDecodeError as e:
#         print(f"Error loading JSON data: {e}")
#         exit(1)

# for company in data:
#     print(f"Company: {company['company_name']}")
#     linkedin_urls = []
#     for founder in company['founders']:
#         if founder['linkedin_url']:
#             linkedin_urls.append(founder['linkedin_url'])
#             print(f"  Founder: {founder['full_name']}")
#             print(f"    LinkedIn: {founder['linkedin_url']}")
#             print(f"    Twitter: {founder['twitter_url']}")

#     # Process the LinkedIn URLs in batches
#     for i in range(0, len(linkedin_urls), BATCH_SIZE):
#         batch = linkedin_urls[i:i+BATCH_SIZE]
#         PARAMS = {"profile": batch}

#         try:
#             response = CLIENT.person.enrichment(**PARAMS)
#             if response.status_code == 200:
#                 json_response = response.json()
#             else:
#                 print(f"API request failed with status code: {response.status_code}")
#                 print(response.text)
#                 exit(1)
#         except Exception as e:
#             print(f"Error making API request: {e}")
#             exit(1)

#         # Print the details for each founder in the batch
#         for person in json_response['people']:
#             print(f"  Name: {person['name']}")
#             if 'email' in person:
#                 print(f"    Email: {person['email']}")
#             else:
#                 print("    Email: Not found")
#             if 'title' in person:
#                 print(f"    Title: {person['title']}")
#             if 'bio' in person:
#                 print(f"    Bio: {person['bio']}")
#             if 'location' in person:
#                 print(f"    Location: {person['location']}")
#             if 'linkedin_url' in person:
#                 print(f"    LinkedIn: {person['linkedin_url']}")
#             if 'twitter_url' in person:
#                 print(f"    Twitter: {person['twitter_url']}")
#             print()
