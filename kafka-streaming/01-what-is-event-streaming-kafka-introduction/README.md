# Kafka Chapter 1. Follow one order

Follow an order for two notebooks from checkout to Kafka's orders topic, then to the inventory and email consumers. The [student notes](lesson.md) explain producer, topic, consumer, partition, and offset in the order learners encounter them.

## Run the local model

```sh
python intro_lab.py
python -m unittest -v test_intro_lab
```

The example uses Python to model one ordered partition. You'll see how a producer appends records and how separate readers start from different offsets.

## Official references

- [Apache Kafka introduction](https://kafka.apache.org/intro/)
