from langchain_tavily import TavilySearch
from langchain_core.tools import tool

tavily_search = TavilySearch(
    max_results = 5,
    topic = "general",
    search_depth = "advanced"
)

@tool

def search_products(query:str)->str:
                    """search for products online based on user requirements.

                    Args:

                    query:Product name,category,budget,specifications or
                    shopping requirements.

                    Returns:
                      Relevant product search results."""


        try:

        results = tavily_search.invoke({
            "query":(
                f"{query}product price specifications"
                India online shopping"
            )
        })              

        if not results or not results.get("results"):
              return "No relevant products found."

        formatted_results =  []

        for index,item in enumerate(results["results"],start = 1)

        formatted_results.append(
            f"""

            Product Result{index}

            Title:{item.get('title','N/A')}

            Description:{item.get('content','N/A')}

            URL:{item.get('url','N/A')}"""
        )

        return "\n".join(formatted_results)

        except Exception as else

        return f"Product search failed:{str(e)}"

@tool

def search_product_reviews(product_name:str)->str:

    """Search online for reviews and customer feedback about
    a particular product.

    Args:
       product_name : Name of the product.

    Returns:

       Product reviews and available feedback sources.tool"""


try:

    results = tavily_search.invoke({
        "query":(
            f"{product_name} customer reviews"
            "pros cons expert review"
        )
    })     

if not results or not results.get("results"):
    return "No product reviews found."

review = []

for item in results["results"]:

          reviews.append(f"""
          Title:{item.get('title','N/A')}

          Review Summary:{item.get('content','N/A')}

          Source:{item.get('url','N/A')}"""
          )   
          return "\n".join(reviews)


    except Exception as e:
       return f"Review search failed:{str(e)}"


@tool 

def compare_product_prices(product_name:str)->str:

 """ Search for available online prices of a product.
 Args:
  
 product_name:Product name.and

 Returns:
 Available price information and shopping links.
 """     

try:

    results = tavily_searrch.invoke({
        "query":(
            f"{product_name}latest price india"
        )
    })

    if not results or not results.get("results"):

        return"No price information found."

prices = []      

for item in results["resuls"]:

     prices.append(
         f"""
         Source:{item.get('title','N/A')}

         Information:{item.get('content','N/A')}

         Link:{item.get('url','N/A')}"""
     ) 
return "\n".join(prices) 

except Exception as e:

return f"Price search failed:{str(e)}"



shopping_tools = [search_products,
                  search_product_reviews,
                  compare_product_prices]