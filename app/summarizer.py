from openai import OpenAI

client = OpenAI(api_key="YOUR_OPENAI_API_KEY")


def summarize(text):

    prompt = f"""
    Extract key facts about the CEO from the text below.

    Text:
    {text}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content