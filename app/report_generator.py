from openai import OpenAI

client = OpenAI(api_key="YOUR_OPENAI_API_KEY")


def generate_report(memory):

    context = "\n".join(memory)

    prompt = f"""
    Create a structured report about the CEO.

    Context:
    {context}

    Format:

    Name
    Early Life
    Career
    Achievements
    Leadership Style
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content