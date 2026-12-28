from query_router import route_question

questions = [

    "What is sick leave policy?",

    "What is the policy regarding sick leave and carrying forward unused leave?",

    "What does the company policy say about time off due to illness?",

    "What is error code AUTH-401?"
]

for question in questions:
    strategy = route_question(question)
    print("Question", question)
    print('Strategy', strategy)