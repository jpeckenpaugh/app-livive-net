FROM alpine:3.20

WORKDIR /app

COPY config/ ./config/
COPY README.md ./

EXPOSE 8080

CMD ["sh", "-c", "echo 'app-livive-net container ready'; tail -f /dev/null"]
