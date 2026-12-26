@'
import argparse
import csv
import datetime as dt
import json
import os
import signal
import ssl
import time
import paho.mqtt.client as mqtt

FIELDNAMES = [
    "run_id",
    "profile",
    "qos",
    "repeat",
    "sensor_id",
    "seq",
    "sent_at",
    "received_at",
    "value",
    "topic",
]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-id", default="manual-60s")
    parser.add_argument("--profile", default="P0")
    parser.add_argument("--qos", type=int, default=1, choices=[0, 1])
    parser.add_argument("--repeat", type=int, default=1)
    parser.add_argument("--out", default="evidence/mqtt/collector.csv")
    args = parser.parse_args()

    group_id = os.getenv("GROUP_ID", "gXX")
    prefix = os.getenv("MQTT_TOPIC_PREFIX", f"campus/{group_id}")
    host = os.getenv("MQTT_BROKER_HOST", "broker")
    port = int(os.getenv("MQTT_BROKER_PORT", "8883"))
    ca_cert = os.getenv("MQTT_CA_CERT", "/mosquitto/certs/ca.crt")
    username = os.getenv("MQTT_COLLECTOR_USER", "collector_user")
    password = os.getenv("MQTT_COLLECTOR_PASS", "")

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    file_exists = os.path.exists(args.out) and os.path.getsize(args.out) > 0
    f = open(args.out, "a", newline="", encoding="utf-8")
    writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
    if not file_exists:
        writer.writeheader()
        f.flush()

    stop = False

    def handle_sig(_signum, _frame):
        nonlocal stop
        stop = True

    signal.signal(signal.SIGINT, handle_sig)
    if hasattr(signal, "SIGTERM"):
        signal.signal(signal.SIGTERM, handle_sig)

    sub_topic = f"{prefix}/+/temperature"

    def on_connect(client, _userdata, _flags, reason_code, _properties):
        if reason_code == 0:
            client.subscribe(sub_topic, qos=args.qos)

    def on_message(_client, _userdata, msg):
        received_at = dt.datetime.now(dt.timezone.utc).isoformat()
        try:
            data = json.loads(msg.payload.decode("utf-8"))
        except Exception:
            return
        writer.writerow(
            {
                "run_id": args.run_id,
                "profile": args.profile,
                "qos": args.qos,
                "repeat": args.repeat,
                "sensor_id": data.get("sensor_id", ""),
                "seq": data.get("seq", ""),
                "sent_at": data.get("sent_at", ""),
                "received_at": received_at,
                "value": data.get("value", ""),
                "topic": msg.topic,
            }
        )
        f.flush()

    client = mqtt.Client(
        callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
        client_id=f"collector-{group_id}",
        protocol=mqtt.MQTTv5,
    )
    client.username_pw_set(username, password)
    client.tls_set(
        ca_certs=ca_cert,
        cert_reqs=ssl.CERT_REQUIRED,
        tls_version=ssl.PROTOCOL_TLS_CLIENT,
    )
    client.tls_insecure_set(False)
    client.on_connect = on_connect
    client.on_message = on_message

    client.connect(host, port, keepalive=60)
    client.loop_start()
    try:
        while not stop:
            time.sleep(1)
    finally:
        client.loop_stop()
        client.disconnect()
        f.close()


if __name__ == "__main__":
    main()
'@ | Set-Content -Encoding UTF8 src\iot\collector.py