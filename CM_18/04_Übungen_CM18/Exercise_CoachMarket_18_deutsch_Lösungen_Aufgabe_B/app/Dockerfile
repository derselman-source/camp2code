# set base image (host OS)
FROM debian
ARG DEBIAN_FRONTEND=noninteractive

# set the working directory in the container
WORKDIR /root/

RUN apt update -y
RUN apt install apt-utils -y
RUN apt install python3-opencv -y
RUN apt install tesseract-ocr -y
RUN apt install tesseract-ocr-deu -y

# install dependencies
#RUN pip install --upgrade pip setuptools wheel
RUN apt update -y
RUN apt install -y python3-pip python-dev build-essential
RUN apt install -y libjpeg-dev zlib1g-dev

# copy the dependencies file to the working directory
COPY requirements.txt .

#RUN pip3 install --default-timeout=100 future
RUN pip3 install -r requirements.txt

# copy the content of the local files directory to the working directory
COPY files ./

# command to run on container start
CMD [ "python3", "app.py" ]

EXPOSE 5555
