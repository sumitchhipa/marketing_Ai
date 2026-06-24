class Recommender:


    def recommend(

            self,

            issues

    ):

        recommendations = []

        priority = "LOW"


        if "Low CTR" in issues:

            recommendations.append(

                "Create new creatives"

            )

            priority = "MEDIUM"


        if (

            "High Spend" in issues

            and

            "Poor ROAS" in issues

        ):

            recommendations.append(

                "Pause Campaign"

            )

            priority = "HIGH"


        if "Low Conversions" in issues:

            recommendations.append(

                "Improve audience targeting"

            )


        return {

            "recommendations": recommendations,

            "priority": priority

        }