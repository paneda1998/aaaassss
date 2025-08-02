from fastapi import FastAPI
from pydantic import BaseModel

from aioCharts.confluence_chart import ConfluenceChart
from aioCharts.jira_chart import JiraChart
from aioCharts.n8n import N8n
from aioCharts.oneclick import OneClickChart
from values_maker.jira_values_maker import generate_values as jira_values
from values_maker.confluence_values_maker import generate_values as confluence_values
from values_maker.n8n_values_maker import generate_values as n8n_values

app = FastAPI()


class ChartRequest(BaseModel):
    values_dict: dict
    release_name: str
    creation_method: str



@app.post("/generate-chart-v2/")
async def generate_chart_v2(request: ChartRequest):
    from cdk8s import App

    values_dict = request.values_dict
    name = request.release_name
    creation_method = request.creation_method
    app_template = App()
    if creation_method == "jira":
        JiraChart(app_template, name, jira_values(values_dict)).deploy_resources()
    elif creation_method == "confluence":
        ConfluenceChart(
            app_template, name, confluence_values(values_dict)
        ).deploy_resources()
    elif creation_method == "n8n":
        N8n(app_template, name, n8n_values(values_dict)).deploy_resources()
    elif creation_method == "oneclick":
        OneClickChart(app_template, name, values_dict).deploy_resources()

    manifests = app_template.synth_yaml()
    lines = manifests.split("\n")
    filtered_lines = [line for line in lines if "cdk8s.io/metadata.addr" not in line]
    manifests = "\n".join(filtered_lines)
    return manifests
