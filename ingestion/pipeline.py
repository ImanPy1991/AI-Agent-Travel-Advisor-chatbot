from ingestion.loader import load_all_texts
from ingestion.chunker import chunk_text
from ingestion.embedder import embed_and_store

from transformers import pipeline

chatbot= pipeline('conversational' , model='microsoft/DialoGPT-medium')

def empathy_response(user_input):
    global message_count
    message_count += 1
    empathy_feedback = f'میفهمم اینی که میگی رو و خیلی خوبه که راجع بهش داری با یکی حرف میزنی و قدرت بیان ش رو داری{user_input}'
    if message_count >3:
        motivational_feedback = f'{empathy_feedback} تو داری قدم های خوبی برمیداری..ادامه بده و عالی پیش برو '
    else:
        return empathy_feedback

while True:
    user_input = input('تو میگی که : ')
    if user_input.lower() == ['e' , 'ex' , 'exit' , 'خروج', 'خ']:
        break
    bot_response = empathy_response()
    print(f'بات : {bot_response}')

def run_pipeline(folder: str):
    docs = load_all_texts(folder)
    for doc in docs:
        chunks = chunk_text(doc["text"])
        embed_and_store(chunks, doc["source"])