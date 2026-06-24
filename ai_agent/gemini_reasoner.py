import google.generativeai as genai

from config import GEMINI_API_KEY


genai.configure(

    api_key=GEMINI_API_KEY

)


class GeminiReasoner:


    def __init__(self):

        self.model = genai.GenerativeModel(

            "gemini-2.5-flash"

        )


    def analyze_campaign(

            self,

            campaign,

            issues

    ):


        prompt = f"""

You are a Marketing AI Expert.


Campaign Details:

Platform : {campaign['platform']}

Campaign Name : {campaign['campaign_name']}

Spend : {campaign['spend']}

CTR : {campaign['ctr']}

CPC : {campaign['cpc']}

Impressions : {campaign['impressions']}

Clicks : {campaign['clicks']}

Conversions : {campaign['conversions']}

ROAS : {campaign['roas']}


Detected Issues:

{issues}


Analyze the campaign.

Explain:

1. Why it is performing poorly or well.

2. What should be improved.

3. Give actionable recommendations.

Keep answer short and professional.

"""


        try:

            response = self.model.generate_content(

                prompt

            )

            return response.text


        except Exception as e:

            print(

                f"Gemini Error : {e}"

            )


            # Fallback Analysis

            if len(issues) == 0:

                return (

                    "Campaign is healthy. "

                    "No immediate action required."

                )


            analysis = (

                f"Campaign "

                f"{campaign['campaign_name']} "

                "is underperforming.\n\n"

                "Detected Issues:\n"

            )


            for issue in issues:

                analysis += (

                    f"- {issue}\n"

                )


            analysis += (

                "\nSuggested Actions:\n"

                "- Improve creatives\n"

                "- Optimize audience targeting\n"

                "- Reduce wasted spend\n"

                "- Improve conversion funnel\n"

            )


            return analysis