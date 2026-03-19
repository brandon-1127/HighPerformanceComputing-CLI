#1. create tiny box, pre built computer
From python:3.9-slim

#2. inside the box, create a folder
WORKDIR /app

#3. copy our script inside
COPY workload/process_script.py /app/process_script.py

#4. install boto3
RUN pip install boto3

#5. tell the computer what to do when aws turns it on
ENTRYPOINT ["python3", "/app/process_script.py"]
