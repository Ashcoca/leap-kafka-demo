Steps to Replicate:

`pip3 install confluent-kafka`

`python3 pip install confluent-kafka`

Run the Producer:
`python3 producer.py`


`docker exec kafka kafka-console-consumer --bootstrap-server localhost:9092 --topic orders --from-beginning`