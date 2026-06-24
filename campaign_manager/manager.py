from connectors.google_ads.google_client import GoogleAdsConnector

from connectors.meta_ads.meta_client import MetaAdsConnector

from connectors.bing_ads.bing_client import BingAdsConnector


class CampaignManager:

    def __init__(self):

        self.google = GoogleAdsConnector()

        self.meta = MetaAdsConnector()

        self.bing = BingAdsConnector()


    def get_all_campaigns(self):

        campaigns = []

        campaigns.extend(

            self.google.get_campaigns()

        )

        campaigns.extend(

            self.meta.get_campaigns()

        )

        campaigns.extend(

            self.bing.get_campaigns()

        )

        return campaigns