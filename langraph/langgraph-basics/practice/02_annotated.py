from typing import Annotated

text=Annotated[str,"This is a text"]
greatest=Annotated[int,lambda x:x>0]