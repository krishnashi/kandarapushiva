FROM python:3.14

WORKDIR /main

COPY . .

RUN pip install -r requirements.txt

CMD ["python", "main.py"]