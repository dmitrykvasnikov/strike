import os

from openai import OpenAI

from agent import Agent, AgentError
from session import Session

def get_env(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise SystemExit(f"Missing settings: {name}")
    return value

def chat_loop(session: Session) -> None:
    try:
        while True:
            text = input("\nYou: ").strip()
            if text == "/quit":
                return
            if not text:
                continue
            try:
                reply = session.chat(text)
            except AgentError as error:
                print(f"Error: {error}")
                continue
            print(f"Strike: {reply}")
    except EOFError, KeyboardInterrupt:
        print()
            

def main() -> None:
    print("Welcome to Strike agent!")
    api_key = get_env("API_KEY")
    base_url = get_env("BASE_URL")
    model = get_env("MODEL")

    with OpenAI(
            api_key = api_key,
            base_url = base_url,
            max_retries = 0
    ) as client:
        agent = Agent(model, client)
        session = Session(agent)

        print("Type '/quit' to exit. Have fun!")
        chat_loop(session)
        
if __name__ == "__main__":
    main()
