# syntax=docker/dockerfile:1.5.2

FROM	python:3.11.3-alpine AS runner


RUN	apk add --no-cache socat


COPY	requirements.txt /opt/
RUN	<<-EOF
	pip install -Ur /opt/requirements.txt
	rm /opt/requirements.txt
EOF


COPY	secret.py service.py /app/


WORKDIR	/app/
CMD	socat tcp-listen:2000,fork,reuseaddr exec:'python3 ./service.py',stderr
