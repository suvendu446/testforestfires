FROM python:3.12

WORKDIR /application

COPY . .

RUN pip install -r requriments.txt

EXPOSE 5000

CMD ["python", "application.py"]