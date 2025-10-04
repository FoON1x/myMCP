from bilibili_api import search, sync
from mcp.server.fastmcp import FastMCP

mcp = FastMCP('Bilibili Mcp Server')


@mcp.tool()
def general_search(keyword: str) -> dict:
    """
    Search Bilibili API with the given keyword.

    Args:
        keyword: Search term to look for on Bilibili.
    
    Returns:
        A dict containing search results from Bilibili.
    """
    return sync(search.search(keyword))


if __name__ == '__main__':
    mcp.run(transport='stdio')
