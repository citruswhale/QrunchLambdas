FROM public.ecr.aws/lambda/python:3.9

# Install deps into /var/task (Lambda expects code here)
COPY requirements.txt  .
RUN pip install -r requirements.txt --target /python/deps

# Copy your lambda code
COPY lambda_function.py /python/deps

# CMD already defined in AWS base image → just "lambda_function.lambda_handler"
