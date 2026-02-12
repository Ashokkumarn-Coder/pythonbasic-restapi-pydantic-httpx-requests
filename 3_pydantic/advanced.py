from pydantic import BaseModel, Field, field_validator, model_validator
import tiktoken
import re


class PromptTemplate(BaseModel):
    """A template with token counting."""

    template: str = Field(..., min_length=10)
    variables: list[str] = Field(default_factory=list)
    max_tokens: int = Field(default=4000)
    model: str = Field(default="gpt-4")

    @field_validator('template')
    @classmethod
    def validate_template(cls, v: str) -> str:
        placeholders = re.findall(r'\{(\w+)\}', v)
        if not placeholders:
            raise ValueError("Template must contain {variable} placeholders")
        return v

    @model_validator(mode='after')
    def validate_tokens(self) -> 'PromptTemplate':
        try:
            encoding = tiktoken.encoding_for_model(self.model)
        except KeyError:
            encoding = tiktoken.get_encoding("cl100k_base")

        token_count = len(encoding.encode(self.template))
        if token_count > self.max_tokens:
            raise ValueError(f"Template has {token_count} tokens, max is {self.max_tokens}")
        return self

    def format(self, **kwargs) -> str:
        return self.template.format(**kwargs)


# Usage
template = PromptTemplate(
    template="You are a {domain} expert. Question: {question}",
    max_tokens=4000
)
formatted = template.format(domain="ML", question="What is attention?")