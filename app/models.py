from pydantic import BaseModel


class Forum(BaseModel):
    id: int
    name: str
    done: bool = False
    owner: str | None = None
