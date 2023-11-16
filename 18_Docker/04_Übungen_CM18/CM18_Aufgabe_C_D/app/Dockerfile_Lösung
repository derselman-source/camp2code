# set base image (host OS)
FROM debian:latest
ARG DEBIAN_FRONTEND=noninteractive

# set the working directory in the container
WORKDIR /root/

RUN apt update -y
RUN apt-get install python3.9 -y
RUN apt install -y python3-pip

# copy and install the dependencies file to the working directory
COPY requirements.txt .
RUN pip3 install -r requirements.txt

# copy the content of the local files directory to the working directory
COPY files ./

# command to run on container start
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:4444", "app_CM17_solution_exercises_flask:app"]

EXPOSE 8000
