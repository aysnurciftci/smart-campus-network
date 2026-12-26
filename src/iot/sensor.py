@'
import argparse
import datetime as dt
import json
import os
import random
import ssl
import time
import paho.mqtt.client as mqtt


def make_value(sensor_id: str, seq: int) -> float:
    if sensor_id == "sensor1":
        base = 24.5 + 1.2 * ((seq % 60) / 60.0)
        return round(base + random.uniform(-0.3, 0.3), 2)
    base = 21.8 + 0.5 * ((seq % 60) / 60.0)
    return round(base + random.uniform(-0.2, 0.2), 2)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--sensor-id", required=True, choices=["sensor1", "sensor2"])
    parser.add_argument("--count", type=int, default=int(os.getenv("MQTT_MSG_PER_SENSOR", "120")))
    parser.add_argument("--interval", type=float, default=1.0)
    parser.add_argument("--qos", type=int, default=1, choices=[0, 1])
    args = parser.parse_args()

    group_id = os.getenv("GROUP_ID", "gXX")
    prefix = os.getenv("MQTT_TOPIC_PREFIX", f"campus/{group_id}")
    host = os.getenv("MQTT_BROKER_HOST", "broker")
    port = int(os.getenv("MQTT_BROKER_PORT", "8883"))
    ca_cert = os.getenv("MQTT_CA_CERT", "/mosquitto/certs/ca.crt")

    env_user_key = "MQTT_SENSOR1_USER" if args.sensor_id == "sensor1" else "MQTT_SENSOR2_USER"
    env_pass_key = "MQTT_SENSOR1_PASS" if args.sensor_id == "sensor1" else "MQTT_SENSOR2_PASS"
    username = os.getenv(env_user_key, f"{args.sensor_id}_user")
    password = os.getenv(env_pass_key, "")

    topic = f"{prefix}/{args.sensor_id}/temperature"

    client = mqtt.Client(
        callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
        client_id=f"{args.sensor_id}-{group_id}",
        protocol=mqtt.MQTTv5,
    )
    client.username_pw_set(username, password)
    client.tls_set(
        ca_certs=ca_cert,
        cert_reqs=ssl.CERT_REQUIRED,
        tls_version=ssl.PROTOCOL_TLS_CLIENT,
    )
    client.tls_insecure_set(False)

    client.connect(host, port, keepalive=60)
    client.loop_start()

    try:
        for seq in range(1, args.count + 1):
            payload = {
                "sensor_id": args.sensor_id,
                "seq": seq,
                "sent_at": dt.datetime.now(dt.timezone.utc).isoformat(),
                "value": make_value(args.sensor_id, seq),
            }
            info = client.publish(topic, json.dumps(payload), qos=args.qos, retain=False)
            info.wait_for_publish(timeout=5)
            if args.interval > 0 and seq < args.count:
                time.sleep(args.interval)
    finally:
        client.loop_stop()
        client.disconnect()


if __name__ == "__main__":
    main()
'@ | Set-Content -Encoding UTF8 src\iot\sensor.py