# #2 Step 1
# #1.Artificial Intelligence (AI) is a branch of computer science that enables machines to think, learn, solve problems and perform tasks like humans.
# #Example: Voice assistants
# #2.An AI agent is a system that observes its environment, collects information and takes actions to achieve a specific goal with minimal human intervention.
# #3. Chatbot 
# Mainly interacts with users through conversations.
# Responds to user questions. 
# #Agent AI
# Performs tasks to achieve specific goals.
#  Can plan and adapt to situations.
# #4.Autonomous decision-making is the ability of an AI system to make decisions and take actions independently without continuous human guidance.
# #5.Feature 1:Added a feature to suggest student project ideas using an elif condition when the user enters a project-related question. 
# #Feature 2:Interview Preparation
# Added a feature that provides interview preparation tips on Python, Java, SQL and HR questions using an elif condition.
# #6. Knowledge Check – Multiple-Choice Questions
# #1.Answer: B. Work toward a goal by observing, deciding and acting
# #2.Answer: A. Tool
# #3.Answer: B. Retain relevant previous information
# #4.Answer: C. Python
# #5.Answer: A. It can plan and take actions using tools
# #8.The program acts as a Student Assistant.
# #It accepts questions from the user.
# #It checks keywords using if-elif conditions.
# #It provides suitable answers.
# #It suggests projects and interview tips.
# #It stops when the user types "exit".
# #10.1.Identifying keywords and adding suitable conditions to the program.
# #2.I would add a reminder feature to help students remember deadlines and exams.
# #3.An AI agent can help students manage their studies, assignments and exam preparation.


def student_agent(question):
    question = question.lower()

    if "timing" in question:
        return "College timing is 9 AM to 4 PM."

    elif "assignment" in question:
        return "Please check your subject assignment deadline."

    elif "placement" in question:
        return "Start preparing aptitude, Python and communication skills."

    elif "exam" in question:
        return "Prepare unit-wise notes and practise previous questions."
    elif "project" in question:
            return "project ideas:Smart canteen system,AI job portal."
    elif "interview" in question:
            return "Prepare python,java SQL,OOP concepts."
    

    else:
        return "Sorry, I need more information."


print("AI STUDENT ASSISTANT")

while True:
    user_input = input("\nAsk your question: ")

    if user_input.lower() == "exit":
        print("Thank you!")
        break

    response = student_agent(user_input)
    print("Agent:", response)