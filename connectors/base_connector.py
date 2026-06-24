class BaseConnector:

    def get_campaigns(self):
        raise NotImplementedError

    def pause_campaign(self, campaign_id):
        raise NotImplementedError

    def increase_budget(
            self,
            campaign_id,
            amount
    ):
        raise NotImplementedError