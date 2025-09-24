import os
from openai import OpenAI
import streamlit as st
import tempfile

#1. 패키지 설치 및 api 호출
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

#2. 음성 녹음
st.title("<OpenAI API를 활용한 음성 번역기>")

st.subheader("1. 아래 녹음 버튼을 눌러 번역하고 싶은 문장을 말해주세요")
audio = st.audio_input("Record your voice:")

#3. 녹음된 음성을 텍스트 스크립트로 변환
if audio and st.button("번역 시작"):
    # 녹음된 RAW 데이터를 .wav파일로 변환하기 위해 임시 파일로 저장
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_file:
        tmp_file.write(audio.read())
        tmp_file_path = tmp_file.name

    # Whisper API 호출
    with open(tmp_file_path, "rb") as f:
        transcript = client.audio.transcriptions.create(
            model="whisper-1",
            file=f
        )

    st.subheader("\n2. 인식된 문장을 확인해 주세요")
    st.write(transcript.text)

#4. gpt 모델로 일본어 번역
    translation = client.responses.create(
        model="gpt-4o",
        input=f"Translate the following sentence into natural Japanese:\n\n{transcript.text}"
    )
    ja_text = translation.output[0].content[0].text

    st.subheader("\n3. 번역된 문장을 확인해 주세요")
    st.write(ja_text)

#5. 번역된 일본어 텍스트를 음성으로 변환
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as speech_file:
        response = client.audio.speech.create(
            model="tts-1",
            voice="nova",
            input=ja_text
        )
        response.stream_to_file(speech_file.name)
        speech_path = speech_file.name

# 6. 결과 오디오 출력
    st.subheader("\n4. 일본어 음성 출력")
    st.audio(speech_path, format="audio/mp3")




