from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
prompt="generate a letter to{person} regarding{reason}in{type}"
template=PromptTemplate(template=prompt,varibles=["person","reason","type"])

llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash")
chain=template|llm

respose=chain.invoke({"person":"boss",
                      "reason":"leave",
                      "type":"formal"})
print(respose.content)
