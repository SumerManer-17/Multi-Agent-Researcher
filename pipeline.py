from agents import build_search_agent, build_reader_agent, writer_chain, critic_chain
import argparse


def run_research_pipeline(topic: str) -> dict:

    state={}

    #Search Agent
    print("\n"+"="*50)
    print("Step1 - Searching for information...")
    print("="*50+"\n")
    search_agent=build_search_agent()
    search_result=search_agent.invoke({
        "messages":[("user",f"Search for recent and reliable information on the topic: {topic}")]
    })

    state["search_result"]=search_result['messages'][-1].content

    print("\n search result ",state['search_result'])


    #Step2 - Reader Agent
    print("\n"+"="*50)
    print("Step2 - Reading and scraping URLs...")
    print("="*50+"\n")

    reader_agent=build_reader_agent()
    reader_result=reader_agent.invoke({
        "messages": [("user",
            f"Based on the following search results about '{topic}', "
            f"pick the most relevant URL and scrape it for deeper content.\n\n"
            f"Search Results:\n{state['search_result'][:800]}"
        )]
    })


    state["scraped_content"]= reader_result['messages'][-1].content

    print("\n scraped content ",state['scraped_content'])


    #Step3 - Writer Chain

    print("\n"+"="*50)
    print("Step3 - Writing the research report...")
    print("="*50+"\n")


    research_combined=(
        f"SEARCH RESULTS:\n{state['search_result']}\n\n"
        f"DETAILED CONTENT FROM SCRAPED URL:\n{state['scraped_content']}"
    )

    # Produce the research report and store under a consistent key `report`
    state["report"] = writer_chain.invoke({
        "topic": topic,
        "research": research_combined
    })

    print("\n Final report ", state["report"])

    #Critic Report

    print("\n"+"="*50)
    print("Step4 - Critiquing the research report...")  
    print("="*50+"\n")


    state["feedback"]=critic_chain.invoke({
        "report":state['report']
    })

    print("\n critic report \n ",state['feedback'])
    return state




if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the research pipeline")
    parser.add_argument("--topic", "-t", help="Research topic (optional)")
    args = parser.parse_args()

    topic = args.topic
    if not topic:
        try:
            topic = input("Enter the research topic: ")
        except EOFError:
            print("No topic provided and stdin not available. Use --topic to pass one.")
            raise SystemExit(1)

    run_research_pipeline(topic)