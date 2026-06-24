import os

folders = [

    "database",

    "connectors/google_ads",

    "connectors/meta_ads",

    "connectors/bing_ads",

    "campaign_manager",

    "ai_agent",

    "services",

    "utils",

    "prompts",

    "data",

    "tests"

]

files = [

    "main.py",

    "config.py",

    "requirements.txt",

    ".env",

    "database/__init__.py",

    "database/connection.py",

    "database/models.py",

    "database/queries.py",

    "connectors/__init__.py",

    "connectors/google_ads/__init__.py",

    "connectors/google_ads/google_client.py",

    "connectors/meta_ads/__init__.py",

    "connectors/meta_ads/meta_client.py",

    "connectors/bing_ads/__init__.py",

    "connectors/bing_ads/bing_client.py",

    "campaign_manager/__init__.py",

    "campaign_manager/manager.py",

    "ai_agent/__init__.py",

    "ai_agent/agent.py",

    "ai_agent/analyzer.py",

    "ai_agent/recommender.py",

    "ai_agent/report_generator.py",

    "services/__init__.py",

    "services/sync_service.py",

    "services/performance_service.py",

    "services/automation_service.py",

    "utils/__init__.py",

    "utils/logger.py",

    "utils/helper.py",

    "utils/constants.py",

    "prompts/analysis_prompt.txt",

    "prompts/recommendation_prompt.txt",

    "data/sample_campaigns.json",

    "tests/test_google.py",

    "tests/test_meta.py",

    "tests/test_bing.py",

    "tests/test_agent.py"

]

for folder in folders:

    os.makedirs(folder, exist_ok=True)

for file in files:

    with open(file, "a"):

        pass

print("✅ Marketing AI project structure created successfully!")