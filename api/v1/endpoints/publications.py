"""Read a published analysis run, including records stored before versioned publications."""

from urllib.parse import urlsplit, urlunsplit

from fastapi import APIRouter, HTTPException, Query

from src.config import get_config
from src.services.report_publications import latest_publications, link, read_report, recent_history

router = APIRouter()


@router.get("/workspaces")
def workspaces():
    """Return only the public navigation destinations configured for this installation."""
    config = get_config()
    portal = link(config.equinode_portal_url)
    terminal = link(config.terminal_chart_url)
    if not portal or not terminal:
        return {"links": {}}
    destinations = [urlsplit(item) for item in (portal, terminal)]
    if any(item.scheme != "https" or item.query for item in destinations):
        return {"links": {}}
    portfolio, pm = destinations
    return {"links": {"portal": portal, "analysis": "/", "terminal": terminal,
                      "monitor": urlunsplit((pm.scheme, pm.netloc, "/", "", "watch")),
                      "portfolio": urlunsplit((portfolio.scheme, portfolio.netloc, "/", "", ""))}}


@router.get("")
def recent(limit: int = Query(30, ge=1, le=100)):
    return {"items": latest_publications(limit), "history": recent_history(limit)}


@router.get("/{run_id}")
def report(run_id: str):
    config = get_config()
    data = read_report(run_id, config.terminal_chart_url, config.equinode_portal_url)
    if data is None:
        raise HTTPException(status_code=404, detail="Report not found.")
    return data
