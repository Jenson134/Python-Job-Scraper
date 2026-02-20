from bs4 import BeautifulSoup
import requests

class WebScraper():
    """
    Scrape and sort information for recent jobs off the official Python website
    """

    def __init__(self):
        self.website = 'https://www.python.org/jobs/'
        self.information_dict = {}

    def filter_data(self):
        self.information_dict = {}

        try:
            response = requests.get(self.website, timeout=5)
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            raise RuntimeError(f"Failed to fetch jobs from {self.website}: {e}")


        soup = BeautifulSoup(response.text, 'html.parser')

        # Extract Company names after br tags
        company_list = []
        for br in soup.find_all('br'):
            if br.next_sibling:
                company_list.append(br.next_sibling.strip())

        # Collect all relevant information in full html
        job_soup = soup.find_all(name='span', class_='listing-company-name')
        loc_soup = soup.find_all(name='span', class_='listing-location')
        date_soup = soup.find_all(name='span', class_='listing-posted')
        tag_soup = soup.find_all(name='span', class_='listing-job-type')

        # Strip to plain text and centralise to lists
        job_listings = [job.get_text(strip=True) for job in job_soup]
        loc_listings = [loc.get_text(strip=True) for loc in loc_soup]
        date_listings = [date.get_text(strip=True) for date in date_soup]
        tag_listings = [tag.get_text(strip=True) for tag in tag_soup]

        # Remove 'New' prefix and Company names from job title
        filtered_job_list = []
        for index, item in enumerate(job_listings):
            company_name = len(company_list[index])
            updated_item = item[:-company_name]

            if item[:3] == 'New':
                filtered_job_list.append(updated_item[3:])
            else:
                filtered_job_list.append(updated_item)
        
        # Remove 'Posted:' prefix
        filtered_date_list = []
        for item in date_listings:
            if item[:7] == 'Posted:':
                filtered_date_list.append(item[7:])
            else:
                filtered_date_list.append(item)

        if len(filtered_job_list) == len(company_list) == len(loc_listings) == len(filtered_date_list) == len(tag_listings):
            for i in range(len(filtered_job_list)):
                # Put All Information in one dict
                self.information_dict[i] = [
                    filtered_job_list[i],
                    company_list[i],
                    loc_listings[i],
                    filtered_date_list[i],
                    tag_listings[i]
                ]
            return self.information_dict
        else: 
           raise AssertionError('List lengths are not equal')