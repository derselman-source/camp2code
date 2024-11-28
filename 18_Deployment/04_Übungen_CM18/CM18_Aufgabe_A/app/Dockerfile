# set base image (host OS)
FROM python:3.9

# set the working directory in the container
WORKDIR /root/

# copy the dependencies file to the working directory
COPY requirements.txt .

# install dependencies
RUN pip3 install -r requirements.txt

# copy the content of the local files directory to the working directory
COPY app.py app.py

# Container Port 5000 exposen
EXPOSE 5000

# command to run on container start
CMD [ "python3", "app.py" ]

