from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()


class ProductReview(BaseModel):
    """Details about a product review"""
    product_name: str = Field(description="The name of the product")
    rating: int = Field(description="The rating of the product")
    review: str = Field(description="The review of the product")
    pros: list[str] = Field(description="List of positive aspects of the product")
    cons: list[str] = Field(description="List of negative aspects of the product")
    summarized_review: str = Field(description="A summary of the product review")


llm = ChatOpenAI(model="gpt-6-luna")
structured_llm = llm.with_structured_output(ProductReview)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant that extracts structured data from product reviews."),
    ("user", "Extract structured details from this review:\n{review_text}"),
])

chain = prompt | structured_llm

review_text = (
    "I love this product. It is very good. Its called laptop. I would buy it again."
    "Its 4 of 5 stars. Works great,fast, and has a good price.But very loud and noisy."
)

result = chain.invoke({
    "review_text": review_text,
})
print(result)
