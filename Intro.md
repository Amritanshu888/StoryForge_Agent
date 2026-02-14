## StoryForge Agent(Powered by MCP)
StoryForge AI is an intelligent content creation agent built on the MCP(Multi-Context Processing) framework. It transforms raw ideas, keywords, or briefs into full-fledged video scripts ---> complete with tone, emotion, and structure optimized for storytelling.
By understanding audience intent, platform trends, and brand voices, StoryForge AI enables creators to craft professional-grade scripts for YouTube, marketing videos, films, and social reels in minutes.
With its adaptive learning system, it refines its outputs based on feedback, ensuring every story hits the mark ---> clear, concise, and captivating.

- We will be creating this project as an MCP tool so that u can use this project anywhere like MCP inspector, Claude Desktop or u can use in Cursor IDE and u can also create your own MCP custom client.

## Project Architecture
- Let's say we have a user who is a youtuber/content creator so first thing what u will do is that u will try to do the research on the trend topic, for this definitely we will be using the internet definitely google, to see the latest info abt that and based on that i will try to prepare the content and then u will try to prepare ur script.
- So here we will be creating a function so basically i m going to name this function as real_time_info, so basically this will give u the real time informations so basically here u are asking about some thing which will be ur query/topic.
- This topic/query will go inside ur particular function which is real_time_info and it will give u the real time informations.
- And to get the real time informations u need to connect with the internet source ---> Will give u real time info about particular query.
- After this what i will do is that i will give this particular response to another function which we are naming as generate_video_transcription, this function will take the particular summary(real time content summary) and it will try to prepare the script for u so basically it will return the video script. For this basically in generate_video_script we will be using a LLM. And to generate a summary also we will be using a LLM and this LLM will try to connect with the internet bcoz u will see that most of the LLM are offline that means they are not connected to the LLM, so we need to provide some kind of tool so that it can search real time and get the latest information and then generate the response. So here we will be using the real time search tool.
- In case i will be using the tavily tool so that it can get this real time informations.
- And after we get this info i will pass this info to another function generate_video_script i.e. it will generate the video script, so for this here we need to do the prompting so here we need to give some kinds of prompt. Also for generating the summary from the internet content we need to pass the prompt.
- After generating the video script also we will try to pass this to the platform called Higgsfield.ai so we will be using this particular platform so this particular platform we can use for generating the video from script.

## UV commands
- uv init . ----> Initialize the project.
- uv venv(It will automatically initialize the virtual environment for u) ----> After executing this u will also get the command to activate the virtual environment.
- source .venv/Scripts/activate ----> Command to activate the virtual environment.
- Install the requirements: uv add -r requirements.txt ----> It will automatically install all the necessary libraries.
- uv is superfast compared to pip package manager.

- Note: Tavily API Key will be created by default once u sign in into tavily using ur google account.