from database.models import create_tables

from services.sync_service import sync_campaign

from database.queries import (

    insert_performance,

    insert_recommendation,

    insert_action

)

from services.action_service import ActionService

from ai_agent.report_generator import ReportGenerator

from campaign_manager.manager import CampaignManager

from ai_agent.agent import MarketingAIAgent

from utils.logger import log_event


def main():

    print("=" * 50)

    print("MARKETING AI")

    print("=" * 50)

    create_tables()

    manager = CampaignManager()

    agent = MarketingAIAgent()

    action_service = ActionService()

    report_generator = ReportGenerator()

    campaigns = manager.get_all_campaigns()

    for campaign in campaigns:

        # Campaign Sync

        campaign_id = sync_campaign(

            campaign

        )

        log_event(

            f"{campaign['campaign_name']} synced"

        )

        # Performance Save

        insert_performance(

            campaign_id=campaign_id,

            spend=campaign["spend"],

            ctr=campaign["ctr"],

            cpc=campaign["cpc"],

            impressions=campaign["impressions"],

            clicks=campaign["clicks"],

            conversions=campaign["conversions"],

            roas=campaign["roas"]

        )

        # AI Agent

        result = agent.process_campaign(

            campaign

        )

        # Recommendations Save

        for rec in result["recommendations"]:

            insert_recommendation(

                campaign_id=campaign_id,

                recommendation=rec,

                priority=result["priority"]

            )

        # Generate Report

        report = (

            report_generator.generate_report(

                campaign,

                result

            )

        )

        # Execute Actions

        action_service.execute(

            result["actions"],

            campaign

        )

        # Save Actions

        for action in result["actions"]:

            insert_action(

                campaign_id=campaign_id,

                action=action["action"],

                reason=action["reason"],

                status="SUCCESS"

            )

        print("\n")

        print(report)

        print("\n")

        # Save Report

        path = (

            report_generator.save_report(

                campaign["campaign_name"],

                report

            )

        )

        log_event(

            f"Report saved : {path}"

        )


if __name__ == "__main__":

    main()

