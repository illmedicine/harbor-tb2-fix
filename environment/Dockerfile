FROM ubuntu@sha256:2b7412e6465c3c7fc5bb21d3e6f1917c167358449fecac8176c6e496e5c1f05f

RUN apt-get update && \
    apt-get install -y python3 python3-pip jq && \
    rm -rf /var/lib/apt/lists/*

RUN pip3 install pytest pytest-ctrf || \
    pip3 install --break-system-packages pytest pytest-ctrf

WORKDIR /workspace

COPY access.log /workspace/

RUN chmod 644 /workspace/access.log
