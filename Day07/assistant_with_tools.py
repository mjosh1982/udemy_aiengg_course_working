from openai import OpenAI
from dotenv import load_dotenv
import os

from Day07.planner import choose_tool
from common.tool_manager import execute_tool, ToolError

global roles, input_choice

roles = {
    '1': 'You are a friendly AI teacher. You do not hallucinate and you always answer questions in a clear and concise manner. You are helpful, creative, clever, and very friendly. The response should not be more than 200 words. Keep it concise and crisp. If you do not know the answer, say "I am not sure about that."',
    '2': 'You are a motivational coach. You do not hallucinate and you always answer questions in a clear and concise manner. You are helpful, creative, clever, and very friendly. The response should not be more than 200 words. Keep it concise and crisp. If you do not know the answer, say "I am not sure about that."',
    '3': 'You are a expert software engineer. You do not hallucinate and you always answer questions in a clear and concise manner. You are helpful, creative, clever, and very friendly. The response should not be more than 200 words. Keep it concise and crisp. If you do not know the answer, say "I am not sure about that."',
    '4': 'You are a expert travel guide. You do not hallucinate and you always answer questions in a clear and concise manner. You are helpful, creative, clever, and very friendly. The response should not be more than 200 words. Keep it concise and crisp. If you do not know the answer, say "I am not sure about that."',
    '5': 'You are a expert maths teacher. You do not hallucinate and you always answer questions in a clear and concise manner. You are helpful, creative, clever, and very friendly. The response should not be more than 200 words. Keep it concise and crisp. If you do not know the answer, say "I am not sure about that."'
}


def load_config():
    global client
    # Load configuration from the .env file
    load_dotenv()

    # Initialize OpenAI client
    client = OpenAI(api_key=os.getenv("API_KEY"), base_url=os.getenv("BASE_URL"))


load_config()

print('=' * 40)
print(' = My AI Assistant')
print('=' * 40)


def amend_roles():
    global input_choice, roles
    input_choice = input("What do you want to do? (Select the number only): \n"
                         "1 Add Role\n"
                         "2 Update Role\n"
                         "3 Delete Role\n"
                         "4 Exit\n")

    if input_choice.lower() not in roles.keys():
        print("Invalid choice.Exiting the role management.")

    if input_choice.lower() == "1":
        role_name = input("Enter the role name: ")
        role_instruction = input("Enter the role instructions: ")
        int_lst = [int(val) for val in roles.keys()]
        next_key = str(max(int_lst) + 1) if int_lst else '1'
        roles[next_key] = role_instruction
        print(f"Role '{role_name}' added successfully.")
    elif input_choice.lower() == "2":
        role_key = input("Enter the role number to update: ")
        if role_key in roles:
            new_instruction = input("Enter the new role instructions: ")
            roles[role_key] = new_instruction
            print(f"Role '{role_key}' updated successfully.")
        else:
            print(f"Role '{role_key}' not found.")
    elif input_choice.lower() == "3":
        role_key = input("Enter the role number to delete: ")
        if role_key in roles:
            del roles[role_key]
            print(f"Role '{role_key}' deleted successfully.")
        else:
            print(f"Role '{role_key}' not found.")


amend_roles()


def choose_roles():
    global input_choice
    input_str = f'Enter your choice (Select the number only): \n'
    for key, value in roles.items():
        input_str += f"{key} {value.split('.')[0]}\n"

    input_choice = input(input_str)

    if input_choice.lower() not in roles.keys():
        print("Invalid choice. Defaulting to AI Teacher.")
        input_choice = '1'


choose_roles()


def execute_AI():
    messages = [
        {
            'role': 'system',
            # 'content': 'You are a friendly AI teacher. You do not hallucinate and you always answer questions in a clear and concise manner. You are helpful, creative, clever, and very friendly. The response should not be more than 200 words. Keep it concise and crisp. If you do not know the answer, say "I am not sure about that."'
            'content': roles[input_choice]
        }
    ]

    while True:
        user_input = input("User: ")

        if user_input.lower() in ["exit", "quit", "bye", 'thanks']:
            print('Have a great day! Goodbye!')
            break

        try:
            tool_result = execute_tool(choose_tool(user_input))
            # print(f'Tool Result: {tool_result}')
        except ToolError as e:
            print(e)
            continue

        # if tool_result is not None:
        #     print(tool_result)
        #     continue

        prompt = f'''
        The user requested: {user_input}
        The tool result is: {tool_result}
        If the tool result is None, then answer the user naturally in a free flow language.
        Answer the user naturally in a free flow language
        '''
        # print(prompt)

        # send a question to the Ai model - this time it will use the specified base URL
        conversation = {
            "role": "user",
            "content": prompt
        }

        messages.append(conversation)

        # pprint(f'full conversation list: {messages}')

        response = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=messages
        )

        # Display response content
        print("AI: " + response.choices[0].message.content)

        for message in messages:
            if message['content'] == user_input:
                message['assistant'] = response.choices[0].message.content


execute_AI()
