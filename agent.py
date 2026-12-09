from typing import TypedDict, List, Dict, Any
from langchain_core.prompts import ChatPromptTemplate
from langchain_tavily import TavilySearch
from langgraph.graph import StateGraph,START,END
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

llm=ChatGroq(model="openai/gpt-oss-120b",temperature = 0)

tavily = TavilySearch(max_results = 5, topic = "general",search_depth = "basic")

class ShoppingState(TypedDict):
    user_query:str
    search_query:str
    search_results:List[Dict[str,Any]]
    final_answer:str

def analyze_query(state:ShoppingState):
    prompt = ChatPromptTemplate.from_messages([(
        "system",
        """you are an intelligent shopping assisstan.
        Convert the user's shopping request into a specific
        web search queey
        include:
        -product category
        -budget
        -important features
        country, if specified
        Do not invent missing preferences.
        Return only the search query
        """
    ),("human","{query}")])

    chain = prompt |  llm 

    response = chain.invoke({"query" : state["user_query"]})

    return {"search_query":  response.content }

def search_products(state:ShoppingState):
    results = tavily.invoke({
        "query":(state["search_query"]
                 +"product price specifications"
                 +"official product pages and reviews india")
                 })
    return{
        "search_results": results.get("results",[])}

def recommend_product(state:ShoppingState):
    prompt = ChatPromptTemplate.from_messages([
        (
        "system", """you are an expert AI shopping advisor
    suitable products.

   for each product provide:
   1.Product name
   2.Available price
   3.Important specifications
   4.Advantages
   5.Disadvantages
   6..Source URL

    Rules:
   -Never invent prices or specifications.
   -clearly mark unavailable informatio.
   -Respect the user's budget.
   -compare products objectively.
   -mention when prices may changer.
   -Do not claim a product is the best without evidence.
   -use only information supported by search results.

    Finish with a recommendation explaining
     which product best matches the user's requirements."""),
("human", """ User requirements:
 {query} Search results:
 {results}""")])

    chain = prompt | llm
    response = chain.invoke({
    "query": state["user_query"],
    "results":state["search_results"]})
    return {"final_answer" : response.content}

workflow = StateGraph(ShoppingState)
workflow.add_node("analyze",analyze_query)
workflow.add_node("search",search_products)
workflow.add_node("recommend",recommend_product)
workflow.add_edge(START,"analyze")
workflow.add_edge("analyze","search")
workflow.add_edge("search","recommend")
workflow.add_edge("recommend",END)

shopping_graph = workflow.compile()

def shopping_assistant(user_query:str):

    result = shopping_graph.invoke({
        "user_query":user_query,
        "search_query":"",
        "search_results":[],
        "final_answer":""
    })

    return result
 