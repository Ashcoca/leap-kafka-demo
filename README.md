Setup Steps:

`pip3 install confluent-kafka`

`python3 pip install confluent-kafka`

If you have an issue with pip3, set up a virtual env:

```
python3 -m venv .venv
source .venv/bin/activate
pip install confluent-kafka
python3 producer.py
```

Run the Producer: `python3 producer.py`

Run the Consumer: `python3 tracker.py`

See all logged orders inside running Docker container:

```
docker exec kafka kafka-console-consumer --bootstrap-server localhost:9092 --topic orders --from-beginning
```

## Exercise

Either go to Leap-Engineering and do Kafka - **Module 5 Lab - Hands-on: Standing Up Kafka & Producing/Consuming Messages**

OR...

1. **Change the order and rerun.** Edit `producer.py` — different user, different item, quantity 42 — and rerun producer and tracker. Trivial, but it proves the pipeline is yours now, not a demo's.

2. **Break flush, observe silence.** Comment out `producer.flush()`, run the producer a few times, then read the log with the console consumer from section 5. Some or all orders never arrived. You'll never forget what flush does again.

3. **Split the work.** Give the topic a second partition (delete the topic and let it auto-create with more partitions, or create it explicitly with `kafka-topics --create --partitions 2`), then run two trackers with the same `group.id` and produce several orders. Watch Kafka divide the partitions between the two consumers — parallelism, live.

> Remember, we're working **inside** a Docker container, so we need to use `docker exec` and then specify which container we want to run commands within and where it lives on our local network

A. Recreate the topic with two partitions (one terminal):

```
docker exec kafka kafka-topics --bootstrap-server localhost:9092 --delete --topic orders
```

Wait a few seconds, then:

```
docker exec kafka kafka-topics --bootstrap-server localhost:9092 --create --topic orders --partitions 2 --replication-factor 1
```

Note: you can't change an auto-created topic's partition count without this delete-and-recreate, and deleting drops the messages that were in it. 

B. Run two consumers in the same group (two separate terminal windows, so you can watch side by side):

```
docker exec kafka kafka-console-consumer --bootstrap-server localhost:9092 --topic orders --group shop-team --from-beginning
```

Run that exact same command in the second window too. The `--group shop-team` basically means two consumers sharing one group id is the consumer group and Kafka will hand partition 0 to one and partition 1 to the other. The `--from-beginning` only applies the first time each consumer joins; after that the group's committed offsets take over.

C. Produce (third terminal, or your existing python3 producer.py):

```
docker exec kafka kafka-console-producer --bootstrap-server localhost:9092 --topic orders
```

Produce a few orders. They'll alternate between the two consumer windows (the split is per message, round-robin since we didn't set up keys).
