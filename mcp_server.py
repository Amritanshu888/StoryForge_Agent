# Make ensure this library is installed: uv add "mcp[cli]"
from mcp.server.fastmcp import FastMCP
from app import get_realtime_info, generate_video_transcription

mcp = FastMCP("This is for Real Time News and Video Script Generation")

@mcp.tool()
async def fetch_new_mcp(query):
    return get_realtime_info(query=query)


@mcp.tool()
async def gen_vid_trans_mcp(query):
    news = get_realtime_info(query=query)
    return generate_video_transcription(news)


if __name__ == "__main__":
    mcp.run(transport = "stdio")

## Now if u want to export this as a tool for the claude so u can execute this command: mcp install mcp_server.py    

## Now if u want to test this server with the MCP inspector so what u can do is, open up ur terminal and execute this command: uv run mcp dev mcp_server.py
## It will automatically open the inspector for u, here u can test all of ur MCP tools in the MCP server.
# There u click on "Connect", once connected click on "Tools", then click on "List Tools", there u will have the tools(2 tools fetch_new_mcp, gen_vid_trans_mcp)
# Select the tool u want to test, there u give the query on the right hand side and test the tool.
# Once u use the tool "gen_vid_trans_mcp", u can take this script go to higgsfield.ai and generate the video.
# U can also use this with the claude desktop, there also u can run this tool, to export this tool into the claude desktop u can execute the command: mcp install mcp_server.py
# Once u do that the configuration of this tool will be automatically added in the json file. So from claude desktop chat interface u can select this tool and use this particular MCP tool for any kinds of generation.
# Either u can use Cursor IDE, or u can use Python MCP Client(Custom Client)