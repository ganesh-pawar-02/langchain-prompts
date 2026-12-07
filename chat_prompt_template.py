from langchain_core.prompts import ChatPromptTemplate

chat_template = ChatPromptTemplate([('system', "you are a helpful {domain} expert"),
                                    ('human',"explain me in detail {topic}")])

prompt = chat_template.invoke({'domain': "cricket",'topic': "dusra"})
print(prompt)