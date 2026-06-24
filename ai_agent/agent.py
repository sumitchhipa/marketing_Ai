from ai_agent.analyzer import Analyzer

from ai_agent.recommender import Recommender

from ai_agent.decision_engine import DecisionEngine


class MarketingAIAgent:


    def __init__(self):

        self.analyzer = Analyzer()

        self.recommender = Recommender()

        self.decision_engine = DecisionEngine()


    def process_campaign(

            self,

            campaign

    ):


        # Rule Based Analysis

        issues = self.analyzer.analyze(

            campaign

        )


        # Recommendations

        recommendation_result = (

            self.recommender.recommend(

                issues

            )

        )


        recommendations = (

            recommendation_result[

                "recommendations"

            ]

        )


        priority = (

            recommendation_result[

                "priority"

            ]

        )


        # Local AI Analysis (No API Calls)

        if len(issues) == 0:

            ai_analysis = (

                "Campaign is healthy. "

                "No immediate action required."

            )

        else:

            ai_analysis = (

                f"Campaign {campaign['campaign_name']} is underperforming.\n\n"

                "Detected Issues:\n"

            )

            for issue in issues:

                ai_analysis += (

                    f"- {issue}\n"

                )

            ai_analysis += (

                "\nSuggested Actions:\n"

                "- Improve creatives\n"

                "- Optimize audience targeting\n"

                "- Reduce wasted spend\n"

                "- Improve conversion funnel\n"

            )


        # Decision Engine

        actions = (

            self.decision_engine.decide(

                campaign,

                issues

            )

        )


        return {

            "campaign_name":

            campaign["campaign_name"],


            "platform":

            campaign["platform"],


            "issues":

            issues,


            "recommendations":

            recommendations,


            "priority":

            priority,


            "ai_analysis":

            ai_analysis,


            "actions":

            actions

        }
