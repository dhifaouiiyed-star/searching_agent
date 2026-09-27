from .agent import agent


result = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": "What is Retrieval Augmented Generation?"
        }
    ]
})


for message in result["messages"]:
    print("\n---")
    print(message)