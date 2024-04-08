import json
import scrapy


def make_start_urls_list():
    """Returns a list with the start urls."""
    with open('scrapy-project/ycombinator/start_urls.txt', 'r') as f:
        return eval(f.read())


class YCombinator(scrapy.Spider):
    """Crawls ycombinator.com/companies and extracts data about each company."""
    name = 'YCombinatorScraper'
    start_urls = make_start_urls_list() # print out each url in the list 
    print( "start_urls: " , start_urls)

    def parse(self, response):
        data = response.xpath('//div[contains(@id, "ShowPage-react-component")]/@data-page').get()
        print( "data: " , data)
        if data:
            # Load the JSON data
            company_info = json.loads(data)
            # Access the company details
            company = company_info.get("props", {}).get("company", {})
            yield {
                'company_id': company.get('id'),
                'company_name': company.get('name'),
                'short_description': company.get('one_liner'),
                'long_description': company.get('long_description'),
                'batch': company.get('batch_name'),
                'website': company.get('website'),
                'tags': company.get('tags'),
                'status': company.get('ycdc_status'),
                'logo_url': company.get('logo_url'),
                'year_founded': company.get('year_founded'),
                'team_size': company.get('team_size'),
                'location': company.get('location'),
                'city': company.get('city'),
                'country': company.get('country'),
                'linkedin_url': company.get('linkedin_url'),
                'twitter_url': company.get('twitter_url'),
                'facebook_url': company.get('fb_url'),
                'crunchbase_url': company.get('cb_url'),
                'github_url': company.get('github_url'),
                'founders': [{'full_name': founder.get('full_name'), 
                  'bio': founder.get('founder_bio'), 
                  'title': founder.get('title'),
                  'linkedin_url': founder.get('linkedin_url'), 
                  'twitter_url': founder.get('twitter_url')} 
                 for founder in company.get('founders', [])],
}

            # yield {
            #     'company_id': company.get('id'),
            #     'company_name': company.get('name'),
            #     'short_description': company.get('one_liner'),
            #     # Continue extracting other fields in a similar manner
            # }
        else:
            self.logger.error(f'No data found for {response.url}')

    # def parse(self, response):
    #     rc = response.css
    #     # get the JSON object inside the <script> tag
    #     cl = 'script.js-react-on-rails-component'
    #     st = rc(f'{cl}[data-component-name="CompaniesShowPage"]::text').get()

    #     # load the JSON object and set the variable for the 'Company' data
    #     # check if st is not None before loading it 
    #     if st:
    #         jo = json.loads(st)
    #         jc = jo['company']
    #     # jo = json.loads(st)
    #     # jc = jo['company']
    #         yield {
    #             'company_id': jc['id'],
    #             'company_name': jc['name'],
    #             'short_description': jc['one_liner'],
    #             'long_description': jc['long_description'],
    #             'batch': jc['batch_name'],
    #             'status': jc['ycdc_status'],
    #             'tags': jc['tags'],
    #             'location': jc['location'],
    #             'country': jc['country'],
    #             'year_founded': jc['year_founded'],
    #             'num_founders': len(jc['founders']),
    #             'founders_names': [f['full_name'] for f in jc['founders']],
    #             'team_size': jc['team_size'],
    #             'website': jc['website'],
    #             'cb_url': jc['cb_url'],
    #             'linkedin_url': jc['linkedin_url'],
    #         }
    #     else:
    #          # Handle case where 'st' is None, for example, log a warning or error
    #         self.logger.error(f'No data found for {response.url}')
