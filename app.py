import streamlit as st

from dotenv import load_dotenv

load_dotenv()

from agent import shopping_assistant
st.set_page_config(
    page_title = "AI Shopping Assistant",
    layout = "wide"
)

st.title("AI Shopping Assistant")

st.write("find, compare and discover products"
         "using AI-powered web search.")

st.divider()

user_query = st.text_area("What are you looking for?",
                          placeholder=(
                          "Example:Suggest the best laptops"
                          "under Rs.60,000 for programming"),
                          height = 100)
if st.button("Search Products",type = "primary"):

    if not user_query.strip():

        st.warning("Please enter your shopping requirements")

    else:
          with st.spinner(
            "Searching and comparing products..."
        ):
                 try:

                         result = shopping_assistant(user_query)

                         st.subheader("Shopping Recommendations")

                         st.markdown(
                         result["final_answer"])
                         with st.expander("View search results"):
                              for item in result["search_results"]:
                                   st.markdown(
                        f"**{item.get('title','Product')}**")
                                   st.write(item.get("content",""))  
                                   if item.get("url"):
                                        st.markdown( f"[Visit source]({item['url']})")
                                        st.divider() 
                 except Exception as e:
                    st.error(f"Something went wrong:{str(e)}")

