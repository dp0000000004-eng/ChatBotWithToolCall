from openai import OpenAI
from datetime import datetime

def llm_after_tool_call(prompt):
    try:
            
        client = OpenAI(
            base_url="https://integrate.api.nvidia.com/v1",
            api_key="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",
            timeout=60.0
        )

        completion = client.chat.completions.create(
            model="nvidia/nemotron-3-ultra-550b-a55b",
            messages=[
                {
                    "role": "system",
                    "content": """
                        you are call as output genrate according to prompt .
                        you have geven some data if data is time data :
                        you have to return output in a formated way to the user 
                    """
                },
                {
                    "role": "assistant",
                    "content": prompt
                }
            ],
            temperature=1,
            top_p=0.95,
            max_tokens=1384,
            extra_body={"chat_template_kwargs": {"enable_thinking": True}},
            stream=True
        )

        response = ""

        for chunk in completion:
            if not chunk.choices:
                continue
            reasoning = getattr(chunk.choices[0].delta, "reasoning_content", None)
            if reasoning:
                print(reasoning, end="")
            if chunk.choices[0].delta.content is not None:
                print(chunk.choices[0].delta.content + "")
    except Exception as e:
        print(type(e).__name__)

def get_current_time():
    """Returns the current time as a string."""

    return datetime.now().strftime("%H:%M:%S")



def llm_call(prompt):
    try:
            
        client = OpenAI(
            base_url="https://integrate.api.nvidia.com/v1",
            api_key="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",
            timeout=60.0
        )

        completion = client.chat.completions.create(
            model="nvidia/nemotron-3-ultra-550b-a55b",
            messages=[
                {
                    "role": "system",
                    "content": """
                        You are the personal ai assisstant you have to ans the question what user ask
                        you have the function tool access for time 
                        for call that you have to return exact like this:

                        FUNCTION:
                        get_current_time()
                        other wise don't use FUNCTION keyword
                    """
                },
                {
                    "role": "assistant",
                    "content": prompt
                }
            ],
            temperature=1,
            top_p=0.95,
            max_tokens=1384,
            extra_body={"chat_template_kwargs": {"enable_thinking": True}},
            stream=True
        )

        response = ""

        for chunk in completion:
            if not chunk.choices:
                continue
            reasoning = getattr(chunk.choices[0].delta, "reasoning_content", None)
            if reasoning:
                print(reasoning, end="")
            if chunk.choices[0].delta.content is not None:
                response += chunk.choices[0].delta.content + ""

        if "FUNCTION" in response:
            prompt_time = get_current_time()
            llm_after_tool_call(prompt_time)

        print(response)
        

    except Exception as e:
        print(type(e).__name__)


def main():
    prompt = input("Prompt: ")
    llm_call(prompt)


if __name__ == "__main__":
    main()
